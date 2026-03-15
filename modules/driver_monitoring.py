import cv2
import numpy as np
from scipy.spatial import distance
import mediapipe as mp
import time
import threading
from modules.drowsiness_alert import DrowsinessAlertSystem

class DriverMonitor:
    def __init__(self):
        # Initialize MediaPipe Face Mesh with real-time optimized settings
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=3,  # Detect multiple faces to filter driver
            refine_landmarks=False,  # Disable for speed
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
        # Initialize MediaPipe Hands for phone detection
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Driver position tracking (center of frame)
        self.DRIVER_ZONE_X_MIN = 0.25  # Left boundary (25% from left)
        self.DRIVER_ZONE_X_MAX = 0.75  # Right boundary (75% from left)
        self.DRIVER_ZONE_Y_MIN = 0.15  # Top boundary (15% from top)
        self.DRIVER_ZONE_Y_MAX = 0.85  # Bottom boundary (85% from top)
        
        # Initialize drowsiness alert system
        self.alert_system = DrowsinessAlertSystem()
        
        self.last_alert_time = 0
        
        # Eye landmarks indices for MediaPipe
        self.LEFT_EYE = [362, 385, 387, 263, 373, 380]
        self.RIGHT_EYE = [33, 160, 158, 133, 153, 144]
        
        # Mouth landmarks indices
        self.MOUTH = [61, 291, 0, 17, 269, 405]
        
        self.eye_closed_frames = 0
        self.yawn_frames = 0
        self.phone_detected_frames = 0
        self.head_turned_frames = 0
        self.blink_counter = 0
        self.last_blink_time = time.time()
        self.blink_frequency = 0
        self.blink_start_time = time.time()

        # ── Head sway / intoxication detection ──────────────────────────
        self.sway_window      = 90          # frames (~3s at 30fps) to analyse
        self.yaw_history      = []          # rolling yaw offsets
        self.pitch_history    = []          # rolling pitch offsets
        self.sway_score       = 0.0         # 0-100
        self.intox_level      = 0           # 0=none 1=possible 2=likely 3=high
        self.intox_label      = 'None'
        self.sway_reversals   = 0           # direction-change count in window
        self.last_yaw_sign    = 0
        # ────────────────────────────────────────────────────────────────

        # Enhanced tracking for accuracy
        self.ear_values = []
        self.mar_values = []
        self.last_ear = 0.3
        self.last_mar = 0.3
        self.was_eye_closed = False
        self.face_detected_frames = 0
        self.no_face_frames = 0
        
        # Camera blocked detection
        self.NO_FACE_THRESHOLD = 30  # 30 frames (~1 second) without face = blocked
        self.camera_blocked = False
        self.last_camera_status = 'active'
        
        # Blink detection
        self.eye_closure_start_frame = 0
        self.is_blinking = False
        self.BLINK_DURATION_THRESHOLD = 10  # Max frames for a blink (0.33s at 30fps)
        
        # Phone detection
        self.phone_detected_frames = 0
        self.PHONE_DETECTION_THRESHOLD = 5  # Frames to confirm phone usage
        self.last_hand_near_face = False
        
        # Thresholds - Optimized for accuracy
        self.EYE_CLOSED_THRESHOLD = 2
        self.YAWN_THRESHOLD = 3
        self.HEAD_TURN_THRESHOLD = 3
        self.EAR_THRESHOLD = 0.260  # Match alert system
        self.MOUTH_AR_THRESHOLD = 0.60
        self.HEAD_YAW_THRESHOLD = 0.20
        self.HEAD_PITCH_THRESHOLD = 0.15
        self.BLINK_THRESHOLD = 25
        
        # Smoothing window sizes - Balanced for accuracy
        self.EAR_WINDOW = 3  # Minimal smoothing for responsiveness
        self.MAR_WINDOW = 5
        
    def check_camera_blocked(self, frame):
        """Check if camera is blocked or obstructed"""
        if frame is None:
            return True
        
        try:
            # Check if frame is too dark (blocked)
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            mean_brightness = np.mean(gray)
            
            # If brightness is very low, camera might be blocked
            if mean_brightness < 10:
                return True
            
            # Check if frame has very low variance (uniform/blocked)
            variance = np.var(gray)
            if variance < 50:
                return True
            
            return False
        except:
            return False
    
    def is_driver_face(self, face_landmarks):
        """Check if detected face is the driver (center of frame)"""
        if face_landmarks is None:
            return False
        
        try:
            # Get nose tip position (center of face)
            nose_tip = face_landmarks.landmark[1]
            face_x = nose_tip.x
            face_y = nose_tip.y
            
            # Check if face is in driver zone (center of frame)
            in_x_zone = self.DRIVER_ZONE_X_MIN <= face_x <= self.DRIVER_ZONE_X_MAX
            in_y_zone = self.DRIVER_ZONE_Y_MIN <= face_y <= self.DRIVER_ZONE_Y_MAX
            
            return in_x_zone and in_y_zone
        except:
            return False
    
    def get_driver_face(self, multi_face_landmarks):
        """Get the driver's face from multiple detected faces"""
        if not multi_face_landmarks:
            return None
        
        # If only one face, check if it's in driver zone
        if len(multi_face_landmarks) == 1:
            face = multi_face_landmarks[0]
            return face if self.is_driver_face(face) else None
        
        # Multiple faces - find the one closest to center
        driver_face = None
        min_distance_from_center = float('inf')
        
        for face_landmarks in multi_face_landmarks:
            if not self.is_driver_face(face_landmarks):
                continue
            
            # Calculate distance from frame center (0.5, 0.5)
            nose_tip = face_landmarks.landmark[1]
            distance = np.sqrt((nose_tip.x - 0.5)**2 + (nose_tip.y - 0.5)**2)
            
            if distance < min_distance_from_center:
                min_distance_from_center = distance
                driver_face = face_landmarks
        
        return driver_face
    
    def calculate_ear(self, eye_landmarks):
        """Calculate Eye Aspect Ratio"""
        try:
            A = distance.euclidean(eye_landmarks[1], eye_landmarks[5])
            B = distance.euclidean(eye_landmarks[2], eye_landmarks[4])
            C = distance.euclidean(eye_landmarks[0], eye_landmarks[3])
            
            if C < 0.01:
                return 0.3
            
            ear = (A + B) / (2.0 * C)
            return max(0.0, min(0.5, ear))
        except:
            return 0.3
    
    def detect_blink(self, ear):
        """Detect blink and calculate frequency - distinguishes blinks from drowsiness"""
        current_time = time.time()
        
        if ear < self.EAR_THRESHOLD:
            if not self.was_eye_closed:
                # Eye just closed - start tracking
                self.eye_closure_start_frame = 0
                self.blink_counter += 1
                self.was_eye_closed = True
            else:
                # Eye still closed - increment duration
                self.eye_closure_start_frame += 1
        else:
            # Eye opened
            if self.was_eye_closed:
                # Check if it was a blink (short closure) or drowsiness (long closure)
                if self.eye_closure_start_frame <= self.BLINK_DURATION_THRESHOLD:
                    self.is_blinking = True
                else:
                    self.is_blinking = False
            
            self.was_eye_closed = False
            self.eye_closure_start_frame = 0
        
        # Calculate blink frequency
        time_elapsed = current_time - self.blink_start_time
        if time_elapsed >= 60:
            self.blink_frequency = self.blink_counter
            self.blink_counter = 0
            self.blink_start_time = current_time
        else:
            if time_elapsed > 0:
                self.blink_frequency = (self.blink_counter / time_elapsed) * 60
        
        return self.blink_frequency, self.is_blinking
    
    def detect_phone_usage(self, frame, face_landmarks):
        """Detect phone usage by checking hand near face"""
        if frame is None or face_landmarks is None:
            return False
        
        try:
            # Convert to RGB for MediaPipe Hands
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            hand_results = self.hands.process(frame_rgb)
            
            if not hand_results.multi_hand_landmarks:
                return False
            
            h, w, _ = frame.shape
            
            # Get face center position
            nose_tip = face_landmarks.landmark[1]
            face_center_x = nose_tip.x * w
            face_center_y = nose_tip.y * h
            
            # Check if any hand is near face
            for hand_landmarks in hand_results.multi_hand_landmarks:
                # Get wrist position (base of hand)
                wrist = hand_landmarks.landmark[0]
                hand_x = wrist.x * w
                hand_y = wrist.y * h
                
                # Calculate distance from hand to face
                distance = np.sqrt((hand_x - face_center_x)**2 + (hand_y - face_center_y)**2)
                
                # Check if hand is near face (within 150 pixels)
                # and hand is in upper portion of frame (likely holding phone)
                if distance < 150 and hand_y < h * 0.7:
                    # Check hand orientation - phone holding typically has specific finger positions
                    thumb_tip = hand_landmarks.landmark[4]
                    index_tip = hand_landmarks.landmark[8]
                    pinky_tip = hand_landmarks.landmark[20]
                    
                    # Calculate hand span
                    thumb_x, thumb_y = thumb_tip.x * w, thumb_tip.y * h
                    pinky_x, pinky_y = pinky_tip.x * w, pinky_tip.y * h
                    hand_span = np.sqrt((thumb_x - pinky_x)**2 + (thumb_y - pinky_y)**2)
                    
                    # Phone holding typically has moderate hand span (not fully open/closed)
                    if 80 < hand_span < 200:
                        return True
            
            return False
            
        except Exception as e:
            return False
    
    def analyse_head_sway(self, yaw: float, pitch: float) -> dict:
        """
        Detect intoxication-style head sway.
        Looks for repeated direction reversals (oscillation) in the yaw/pitch
        signal over a rolling window.  A drunk driver's head tends to drift
        left-right (or nod) repeatedly with moderate amplitude.
        """
        self.yaw_history.append(yaw)
        self.pitch_history.append(pitch)

        # Keep only the last N frames
        if len(self.yaw_history) > self.sway_window:
            self.yaw_history.pop(0)
            self.pitch_history.pop(0)

        n = len(self.yaw_history)
        if n < 20:                          # not enough data yet
            return self._sway_result()

        # ── Amplitude: std-dev of yaw over the window ──────────────────────
        yaw_arr   = np.array(self.yaw_history)
        pitch_arr = np.array(self.pitch_history)
        yaw_std   = float(np.std(yaw_arr))
        pitch_std = float(np.std(pitch_arr))
        amplitude = max(yaw_std, pitch_std)   # dominant axis

        # ── Reversal count: how many times sign of yaw changes ─────────────
        reversals = 0
        for i in range(1, n):
            prev, curr = yaw_arr[i - 1], yaw_arr[i]
            if abs(curr) > 0.03:            # ignore tiny jitter
                sign = 1 if curr > 0 else -1
                if sign != self.last_yaw_sign and self.last_yaw_sign != 0:
                    reversals += 1
                self.last_yaw_sign = sign
        self.sway_reversals = reversals

        # ── Frequency: reversals per second (window = sway_window/30 s) ───
        window_secs  = n / 30.0
        reversal_hz  = reversals / window_secs if window_secs > 0 else 0

        # ── Score formula ──────────────────────────────────────────────────
        # Drunk sway: amplitude 0.05-0.25, frequency 0.3-1.5 Hz
        amp_score  = min(100, (amplitude / 0.15) * 60)   # peaks at ~0.15 std
        freq_score = min(100, (reversal_hz / 1.0) * 60)  # peaks at ~1 Hz
        self.sway_score = round(min(100.0, (amp_score + freq_score) / 2), 1)

        # ── Classify ───────────────────────────────────────────────────────
        if self.sway_score >= 70:
            self.intox_level = 3
            self.intox_label = 'High — Possible Intoxication'
        elif self.sway_score >= 45:
            self.intox_level = 2
            self.intox_label = 'Likely Impaired'
        elif self.sway_score >= 25:
            self.intox_level = 1
            self.intox_label = 'Possible Intoxication'
        else:
            self.intox_level = 0
            self.intox_label = 'None'

        return self._sway_result()

    def _sway_result(self) -> dict:
        return {
            'sway_score':   self.sway_score,
            'intox_level':  self.intox_level,
            'intox_label':  self.intox_label,
            'sway_reversals': self.sway_reversals,
        }

    def detect_head_direction(self, face_landmarks):
        """Detect head direction"""
        if face_landmarks is None:
            return 'forward', 0, 0
        
        try:
            nose_tip = face_landmarks.landmark[1]
            nose_bridge = face_landmarks.landmark[6]
            left_eye_outer = face_landmarks.landmark[33]
            right_eye_outer = face_landmarks.landmark[263]
            chin = face_landmarks.landmark[152]
            
            face_width = abs(right_eye_outer.x - left_eye_outer.x)
            eye_center_x = (left_eye_outer.x + right_eye_outer.x) / 2
            eye_center_y = (left_eye_outer.y + right_eye_outer.y) / 2
            
            yaw_offset = (nose_tip.x - eye_center_x) / face_width if face_width > 0 else 0
            
            face_height = abs(chin.y - nose_bridge.y)
            pitch_offset = (nose_tip.y - eye_center_y) / face_height if face_height > 0 else 0
            
            direction = 'forward'
            
            if yaw_offset > self.HEAD_YAW_THRESHOLD:
                direction = 'right'
            elif yaw_offset < -self.HEAD_YAW_THRESHOLD:
                direction = 'left'
            elif pitch_offset > self.HEAD_PITCH_THRESHOLD:
                direction = 'down'
            elif pitch_offset < -self.HEAD_PITCH_THRESHOLD:
                direction = 'up'
            
            return direction, yaw_offset, pitch_offset
        except:
            return 'forward', 0, 0
    
    def calculate_mouth_ar(self, mouth_landmarks):
        """Calculate Mouth Aspect Ratio"""
        try:
            A = distance.euclidean(mouth_landmarks[1], mouth_landmarks[5])
            B = distance.euclidean(mouth_landmarks[2], mouth_landmarks[4])
            C = distance.euclidean(mouth_landmarks[0], mouth_landmarks[3])
            
            if C < 0.01:
                return 0.3
            
            mar = (A + B) / (2.0 * C)
            return max(0.0, min(1.5, mar))
        except:
            return 0.3
    
    def detect_fatigue(self, frame):
        """Detect driver fatigue from webcam frame"""
        if frame is None:
            return self._simulate_fatigue()
        
        try:
            # Convert to RGB for MediaPipe
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = self.face_mesh.process(frame_rgb)
            
            # Check if camera is blocked
            camera_blocked = self.check_camera_blocked(frame)
            
            fatigue_detected = False
            yawn_detected = False
            eyes_closed = False
            phone_detected = False
            head_direction = 'forward'
            blink_freq = self.blink_frequency
            
            # initialise sway_data so it's always defined
            sway_data = self._sway_result()

            if results.multi_face_landmarks:
                self.face_detected_frames += 1
                self.no_face_frames = 0
                
                # Get only the driver's face (ignore passengers)
                driver_face = self.get_driver_face(results.multi_face_landmarks)
                
                if driver_face is None:
                    # No driver face detected in center zone
                    self.no_face_frames += 1
                    self.face_detected_frames = max(0, self.face_detected_frames - 1)
                else:
                    face_landmarks = driver_face
                    # Face mesh drawing removed - clean video feed
                    
                    h, w, _ = frame.shape
                    
                    # Extract eye landmarks
                    left_eye = [(face_landmarks.landmark[i].x * w, face_landmarks.landmark[i].y * h) for i in self.LEFT_EYE]
                    right_eye = [(face_landmarks.landmark[i].x * w, face_landmarks.landmark[i].y * h) for i in self.RIGHT_EYE]
                    
                    # Calculate EAR with improved accuracy
                    left_ear = self.calculate_ear(left_eye)
                    right_ear = self.calculate_ear(right_eye)
                    avg_ear = (left_ear + right_ear) / 2.0
                    
                    # Minimal smoothing for real-time accuracy
                    self.ear_values.append(avg_ear)
                    if len(self.ear_values) > self.EAR_WINDOW:
                        self.ear_values.pop(0)
                    
                    # Use minimal smoothing (last 3 frames)
                    if len(self.ear_values) >= 3:
                        smoothed_ear = sum(self.ear_values[-3:]) / 3
                    else:
                        smoothed_ear = avg_ear
                    
                    self.last_ear = smoothed_ear
                    
                    # Detect blinks and distinguish from drowsiness
                    blink_freq, is_blinking = self.detect_blink(avg_ear)
                    
                    # Eye closure detection - Accurate (ignore blinks)
                    if smoothed_ear < self.EAR_THRESHOLD:
                        # Only count as drowsiness if closure duration exceeds blink threshold
                        if self.eye_closure_start_frame > self.BLINK_DURATION_THRESHOLD:
                            self.eye_closed_frames += 1
                        else:
                            # It's just a blink, don't count as drowsiness
                            self.eye_closed_frames = 0
                    else:
                        self.eye_closed_frames = 0  # Reset immediately for accuracy
                    
                    eyes_closed = self.eye_closed_frames >= self.EYE_CLOSED_THRESHOLD
                    
                    if eyes_closed:
                        fatigue_detected = True
                    
                    # Extract mouth landmarks
                    mouth = [(face_landmarks.landmark[i].x * w, face_landmarks.landmark[i].y * h) for i in self.MOUTH]
                    mouth_ar = self.calculate_mouth_ar(mouth)
                    
                    # Smooth MAR
                    self.mar_values.append(mouth_ar)
                    if len(self.mar_values) > self.MAR_WINDOW:
                        self.mar_values.pop(0)
                    
                    if len(self.mar_values) >= 5:
                        smoothed_mar = sum(self.mar_values[-5:]) / 5
                    else:
                        smoothed_mar = mouth_ar
                    
                    self.last_mar = smoothed_mar
                    
                    # Yawn detection - Accurate
                    if smoothed_mar > self.MOUTH_AR_THRESHOLD:
                        self.yawn_frames += 1
                    else:
                        self.yawn_frames = 0  # Reset immediately
                    
                    yawn_detected = self.yawn_frames >= self.YAWN_THRESHOLD
                    
                    if yawn_detected:
                        fatigue_detected = True
                    
                    # Head direction
                    head_direction, yaw, pitch = self.detect_head_direction(face_landmarks)
                    head_turned = head_direction != 'forward'

                    # Head sway / intoxication analysis
                    sway_data = self.analyse_head_sway(yaw, pitch)
                    
                    if head_turned:
                        self.head_turned_frames += 1
                    else:
                        self.head_turned_frames = 0  # Reset immediately
                    
                    # Phone detection
                    phone_detected = self.detect_phone_usage(frame, face_landmarks)
                    
                    if phone_detected:
                        self.phone_detected_frames += 1
                        fatigue_detected = True  # Phone usage is a distraction
                    else:
                        self.phone_detected_frames = 0
            else:
                # No driver face detected in center zone
                self.no_face_frames += 1
                self.face_detected_frames = max(0, self.face_detected_frames - 1)
            
            # Check if camera is blocked (no face for extended period)
            if self.no_face_frames >= self.NO_FACE_THRESHOLD or camera_blocked:
                self.camera_blocked = True
                self.last_camera_status = 'blocked'
                print(f">>> CAMERA BLOCKED: no_face_frames={self.no_face_frames}, camera_blocked={camera_blocked}")
            else:
                self.camera_blocked = False
                self.last_camera_status = 'active'
            
            # Prepare result
            fatigue_result = {
                'fatigue_detected': fatigue_detected,
                'eyes_closed': eyes_closed,
                'yawn_detected': yawn_detected,
                'phone_detected': self.phone_detected_frames >= self.PHONE_DETECTION_THRESHOLD,
                'head_turned': self.head_turned_frames > self.HEAD_TURN_THRESHOLD,
                'head_direction': head_direction,
                'alertness_score': self._calculate_alertness(self.phone_detected_frames >= self.PHONE_DETECTION_THRESHOLD, self.head_turned_frames > self.HEAD_TURN_THRESHOLD),
                'ear': self.last_ear,
                'mar': self.last_mar,
                'blink_frequency': blink_freq,
                'camera_blocked': self.camera_blocked,
                'camera_status': self.last_camera_status,
                'no_face_frames': self.no_face_frames,
                # sway / intoxication
                'sway_score':   sway_data.get('sway_score', 0),
                'intox_level':  sway_data.get('intox_level', 0),
                'intox_label':  sway_data.get('intox_label', 'None'),
                'sway_reversals': sway_data.get('sway_reversals', 0),
            }
            
            # Check alerts
            alert_info = self.alert_system.check_and_alert(fatigue_result)
            fatigue_result['alert_info'] = alert_info
            
            return fatigue_result
            
        except Exception as e:
            print(f"Detection error: {e}")
            return self._simulate_fatigue()
    
    def _calculate_alertness(self, phone_detected=False, head_turned=False):
        """Calculate accurate alertness score based on EAR"""
        # Primary factor: EAR value
        ear_score = min(100, (self.last_ear / 0.30) * 100)  # 0.30 = fully alert
        
        # Penalties
        eye_penalty = min(self.eye_closed_frames * 5, 50)
        yawn_penalty = min(self.yawn_frames * 3, 30)
        head_penalty = 15 if head_turned else 0
        phone_penalty = 40 if phone_detected else 0  # Heavy penalty for phone usage
        
        # Calculate final score
        alertness = max(0, min(100, ear_score - eye_penalty - yawn_penalty - head_penalty - phone_penalty))
        return int(alertness)
    
    def _simulate_fatigue(self):
        """Simulate when no camera"""
        import random
        return {
            'fatigue_detected': False,
            'eyes_closed': False,
            'yawn_detected': False,
            'phone_detected': False,
            'head_turned': False,
            'head_direction': 'forward',
            'alertness_score': 90,
            'ear': 0.3,
            'mar': 0.4,
            'blink_frequency': 15,
            'camera_blocked': False,
            'camera_status': 'simulated',
            'no_face_frames': 0,
            'sway_score':   0,
            'intox_level':  0,
            'intox_label':  'None',
            'sway_reversals': 0,
            'alert_info': {'level': 0, 'alert_triggered': False, 'siren_triggered': False, 'consecutive_frames': 0, 'avg_drowsiness': 0}
        }
    
    def get_frame(self, cap):
        """Capture frame from webcam"""
        if cap is None or not cap.isOpened():
            return None
        ret, frame = cap.read()
        return frame if ret else None
