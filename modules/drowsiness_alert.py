import pyttsx3
import threading
import time
import numpy as np
import cv2
import queue
from database import save_drowsiness_alert

class DrowsinessAlertSystem:
    def __init__(self):
        # Voice engine
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 180)
            self.engine.setProperty('volume', 1.0)
            self.voice_enabled = True
        except:
            self.voice_enabled = False
        
        # Alert state
        self.last_voice_alert = 0
        self.last_siren_alert = 0
        self.voice_cooldown = 5
        self.siren_cooldown = 3
        
        # EAR-based incremental alert system
        self.current_alert_level = 0
        self.consecutive_low_ear_frames = 0
        self.EAR_THRESHOLD = 0.260
        
        # Blink filtering
        self.ear_low_duration = 0
        self.BLINK_DURATION_THRESHOLD = 10  # Ignore closures < 10 frames (blinks)
        
    def calculate_drowsiness_level_from_ear(self, ear_value):
        """Calculate drowsiness level based on EAR - Incremental System (ignores blinks)"""
        # If EAR < 0.260, track duration
        if ear_value < self.EAR_THRESHOLD:
            self.ear_low_duration += 1
            
            # Only count as drowsiness if duration exceeds blink threshold
            if self.ear_low_duration > self.BLINK_DURATION_THRESHOLD:
                self.consecutive_low_ear_frames += 1
                # Start at level 1, increment every frame up to level 10
                self.current_alert_level = min(10, self.consecutive_low_ear_frames)
            else:
                # Still within blink duration - don't alert
                self.current_alert_level = 0
        else:
            # EAR above threshold - reset
            self.ear_low_duration = 0
            
            # Decay slowly
            if self.consecutive_low_ear_frames > 0:
                self.consecutive_low_ear_frames = max(0, self.consecutive_low_ear_frames - 2)
                self.current_alert_level = min(10, self.consecutive_low_ear_frames)
        
        return self.current_alert_level
    
    def get_alert_severity(self, level):
        """Map alert level to severity"""
        if level == 0:
            return 'ALERT', 0
        elif level <= 3:
            return 'MILD', 1
        elif level <= 6:
            return 'MODERATE', 2
        else:
            return 'SEVERE', 3
    
    def check_and_alert(self, fatigue_data):
        """Check drowsiness based on EAR and trigger alerts"""
        current_time = time.time()
        ear = fatigue_data.get('ear', 0.3)
        
        # Calculate alert level (1-10) based on EAR < 0.260
        alert_level = self.calculate_drowsiness_level_from_ear(ear)
        severity_text, severity_level = self.get_alert_severity(alert_level)
        
        action_taken = 'none'
        siren_fired  = False

        # Trigger alerts based on severity
        if severity_level == 1 and alert_level >= 1:
            if current_time - self.last_voice_alert > self.voice_cooldown:
                self._trigger_voice_alert("mild")
                self.last_voice_alert = current_time
                action_taken = 'voice'
        elif severity_level == 2 and alert_level >= 4:
            if current_time - self.last_voice_alert > self.voice_cooldown:
                self._trigger_voice_alert("moderate")
                self.last_voice_alert = current_time
                action_taken = 'voice'
        elif severity_level == 3 and alert_level >= 7:
            if current_time - self.last_siren_alert > self.siren_cooldown:
                self._trigger_siren_alert()
                self.last_siren_alert = current_time
                action_taken = 'siren'
                siren_fired  = True

        # Persist every alert event (level > 0) to the database
        if alert_level > 0:
            try:
                save_drowsiness_alert({
                    'session_id':         fatigue_data.get('session_id'),
                    'alert_level':        alert_level,
                    'severity':           severity_text,
                    'ear_value':          ear,
                    'mar_value':          fatigue_data.get('mar'),
                    'alertness_score':    fatigue_data.get('alertness_score'),
                    'consecutive_frames': self.consecutive_low_ear_frames,
                    'siren_triggered':    siren_fired,
                    'location':           fatigue_data.get('location'),
                    'action_taken':       action_taken,
                })
            except Exception as db_err:
                print(f'[DB] drowsiness save error: {db_err}')

        return {
            'level': severity_level,
            'alert_level': alert_level,
            'severity': severity_text,
            'alert_triggered': alert_level > 0,
            'siren_triggered': siren_fired,
            'consecutive_frames': self.consecutive_low_ear_frames,
            'ear_threshold': self.EAR_THRESHOLD,
            'current_ear': ear,
            'siren_level': alert_level,
            'action_taken': action_taken,
        }
    
    def _trigger_voice_alert(self, severity):
        """Trigger voice alert in background thread"""
        if not self.voice_enabled:
            return
        
        def speak():
            try:
                if severity == "mild":
                    self.engine.say("Warning! You appear drowsy. Please stay alert and drive safely.")
                elif severity == "moderate":
                    self.engine.say("Attention! Drowsiness detected. Consider taking a break soon.")
                self.engine.runAndWait()
            except:
                pass
        
        thread = threading.Thread(target=speak, daemon=True)
        thread.start()
    
    def _trigger_siren_alert(self):
        """Trigger loud siren alert"""
        if not self.voice_enabled:
            return
        
        def siren():
            try:
                self.engine.say("DANGER! SEVERE DROWSINESS! PULL OVER IMMEDIATELY!")
                self.engine.runAndWait()
                # Repeat for emphasis
                time.sleep(0.5)
                self.engine.say("PULL OVER NOW!")
                self.engine.runAndWait()
            except:
                pass
        
        thread = threading.Thread(target=siren, daemon=True)
        thread.start()
    

    

