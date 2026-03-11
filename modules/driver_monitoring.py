import cv2
import numpy as np
from scipy.spatial import distance
import mediapipe as mp
import pyttsx3
import time
import threading

class DriverMonitor:
    def __init__(self):
        # Initialize MediaPipe Face Mesh
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles
        
        # Initialize voice alert system
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 180)
            self.voice_enabled = True
        except:
            self.voice_enabled = False
            print("Voice engine not available")
        
        self.last_alert_time = 0
        
        # Eye landmarks indices for MediaPipe
        self.LEFT_EYE = [362, 385, 387, 263, 373, 380]
        self.RIGHT_EYE = [33, 160, 158, 133, 153, 144]
        
        # Mouth landmarks indices
        self.MOUTH = [61, 291, 0, 17, 269, 405]
        
        self.eye_closed_frames = 0
        self.yawn_frames = 0
        self.EYE_CLOSED_THRESHOLD = 7
        self.YAWN_THRESHOLD = 15
        self.EAR_THRESHOLD = 0.25
        self.MOUTH_AR_THRESHOLD = 0.6
        
    def calculate_ear(self, eye_landmarks):
        """Calculate Eye Aspect Ratio"""
        A = distance.euclidean(eye_landmarks[1], eye_landmarks[5])
        B = distance.euclidean(eye_landmarks[2], eye_landmarks[4])
        C = distance.euclidean(eye_landmarks[0], eye_landmarks[3])
        ear = (A + B) / (2.0 * C)
        return ear
    
    def calculate_mouth_ar(self, mouth_landmarks):
        """Calculate Mouth Aspect Ratio"""
        A = distance.euclidean(mouth_landmarks[1], mouth_landmarks[5])
        B = distance.euclidean(mouth_landmarks[2], mouth_landmarks[4])
        C = distance.euclidean(mouth_landmarks[0], mouth_landmarks[3])
        mar = (A + B) / (2.0 * C)
        return mar
    
    def detect_fatigue(self, frame):
        """Detect driver fatigue from webcam frame using MediaPipe"""
        if frame is None:
            return self._simulate_fatigue()
        
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(frame_rgb)
        
        fatigue_detected = False
        yawn_detected = False
        eyes_closed = False
        
        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                # Draw face mesh
                self.mp_drawing.draw_landmarks(
                    image=frame,
                    landmark_list=face_landmarks,
                    connections=self.mp_face_mesh.FACEMESH_CONTOURS,
                    landmark_drawing_spec=None,
                    connection_drawing_spec=self.mp_drawing_styles.get_default_face_mesh_contours_style()
                )
                
                # Get frame dimensions
                h, w, _ = frame.shape
                
                # Extract eye landmarks
                left_eye = [(face_landmarks.landmark[i].x * w, face_landmarks.landmark[i].y * h) for i in self.LEFT_EYE]
                right_eye = [(face_landmarks.landmark[i].x * w, face_landmarks.landmark[i].y * h) for i in self.RIGHT_EYE]
                
                # Calculate EAR for both eyes
                left_ear = self.calculate_ear(left_eye)
                right_ear = self.calculate_ear(right_eye)
                avg_ear = (left_ear + right_ear) / 2.0
                
                # Eye closure detection
                if avg_ear < self.EAR_THRESHOLD:
                    self.eye_closed_frames += 1
                else:
                    self.eye_closed_frames = 0
                
                if self.eye_closed_frames > self.EYE_CLOSED_THRESHOLD:
                    eyes_closed = True
                    fatigue_detected = True
                    cv2.putText(frame, "EYES CLOSED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                
                # Extract mouth landmarks
                mouth = [(face_landmarks.landmark[i].x * w, face_landmarks.landmark[i].y * h) for i in self.MOUTH]
                
                # Calculate Mouth Aspect Ratio
                mouth_ar = self.calculate_mouth_ar(mouth)
                
                # Yawn detection
                if mouth_ar > self.MOUTH_AR_THRESHOLD:
                    self.yawn_frames += 1
                else:
                    self.yawn_frames = max(0, self.yawn_frames - 1)
                
                if self.yawn_frames > self.YAWN_THRESHOLD:
                    yawn_detected = True
                    fatigue_detected = True
                    cv2.putText(frame, "YAWNING!", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                
                # Display drowsiness warning and trigger voice alert
                if fatigue_detected:
                    cv2.putText(frame, "DRIVER DROWSY!", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                    
                    # Voice alert with cooldown
                    if self.voice_enabled and time.time() - self.last_alert_time > 5:
                        threading.Thread(target=self._voice_alert, daemon=True).start()
                        self.last_alert_time = time.time()
                
                # Display EAR and MAR for debugging
                cv2.putText(frame, f"EAR: {avg_ear:.2f}", (400, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                cv2.putText(frame, f"MAR: {mouth_ar:.2f}", (400, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        return {
            'fatigue_detected': fatigue_detected,
            'eyes_closed': eyes_closed,
            'yawn_detected': yawn_detected,
            'alertness_score': self._calculate_alertness()
        }
    
    def _calculate_alertness(self):
        """Calculate alertness score (0-100)"""
        eye_penalty = min(self.eye_closed_frames * 2, 50)
        yawn_penalty = min(self.yawn_frames * 1.5, 50)
        return max(0, 100 - eye_penalty - yawn_penalty)
    
    def _voice_alert(self):
        """Trigger voice alert in separate thread"""
        try:
            self.engine.say("Warning! Driver drowsiness detected. Please stay alert.")
            self.engine.runAndWait()
        except:
            pass
    
    def _simulate_fatigue(self):
        """Simulate fatigue detection when no camera available"""
        import random
        fatigue = random.random() < 0.15
        return {
            'fatigue_detected': fatigue,
            'eyes_closed': fatigue and random.random() < 0.6,
            'yawn_detected': fatigue and random.random() < 0.4,
            'alertness_score': random.uniform(60, 100) if not fatigue else random.uniform(20, 60)
        }
    
    def get_frame(self, cap):
        """Capture frame from webcam"""
        if cap is None or not cap.isOpened():
            return None
        ret, frame = cap.read()
        return frame if ret else None
