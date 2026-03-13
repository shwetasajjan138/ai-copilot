"""
Voice Assistant Module for AI Co-Pilot
Processes voice commands and provides intelligent responses based on real-time data
"""

import pyttsx3
import speech_recognition as sr
import threading
import time


class VoiceAssistant:
    """Voice Assistant for AI Co-Pilot with real-time data integration"""
    
    def __init__(self):
        """Initialize voice assistant with text-to-speech engine"""
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 150)  # Speed of speech
        self.engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)
        
        # Set voice (optional - use female voice if available)
        voices = self.engine.getProperty('voices')
        if len(voices) > 1:
            self.engine.setProperty('voice', voices[1].id)  # Female voice
        
        self.recognizer = sr.Recognizer()
        self.is_listening = False
        
    def speak(self, text):
        """Convert text to speech"""
        print(f"[Voice Assistant]: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen for voice commands using microphone"""
        with sr.Microphone() as source:
            print("[Voice Assistant]: Listening...")
            self.speak("Listening")
            
            # Adjust for ambient noise
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                command = self.recognizer.recognize_google(audio)
                print(f"[Voice Command]: {command}")
                return command.lower()
            except sr.WaitTimeoutError:
                print("[Voice Assistant]: No speech detected")
                return None
            except sr.UnknownValueError:
                print("[Voice Assistant]: Could not understand audio")
                self.speak("Sorry, I didn't understand that. Please try again.")
                return None
            except sr.RequestError as e:
                print(f"[Voice Assistant]: Error - {e}")
                self.speak("Sorry, there was an error processing your request.")
                return None
    
    def process_command(self, command, risk_analysis=None, driving_data=None, fatigue_data=None):
        """
        Process voice command and return appropriate response
        
        Args:
            command (str): Voice command from user
            risk_analysis (dict): Risk analysis data with 'risk_score', 'risk_level', 'risk_factors'
            driving_data (dict): Driving data with 'speed', 'weather', 'traffic_density', 'temperature'
            fatigue_data (dict): Fatigue data with 'alertness_score', 'fatigue_detected'
        
        Returns:
            str: Response text to be spoken
        """
        if not command:
            return "No command received."
        
        cmd = command.lower().strip()
        
        # Start/Stop monitoring
        if 'start monitoring' in cmd or 'start monitor' in cmd:
            return "Monitoring started. Drive safely."
        
        if 'stop monitoring' in cmd or 'stop monitor' in cmd:
            return "Monitoring stopped."
        
        # Check if data is available
        if not risk_analysis or not driving_data or not fatigue_data:
            return "Unable to fetch data. Please ensure the system is running."
        
        # Risk score queries
        if 'risk score' in cmd or 'risk level' in cmd or ('what' in cmd and 'risk' in cmd):
            risk_score = round(risk_analysis.get('risk_score', 0), 1)
            risk_level = risk_analysis.get('risk_level', 'Unknown')
            
            # Determine condition
            if risk_score < 40:
                condition = "safe"
            elif risk_score < 70:
                condition = "moderate"
            else:
                condition = "dangerous"
            
            return f"The current risk score is {risk_score}. Risk level is {risk_level}. Driving conditions are {condition}."
        
        # Speed queries
        if 'speed' in cmd or 'how fast' in cmd or 'velocity' in cmd:
            speed = round(driving_data.get('speed', 0), 1)
            
            # Speed status
            if speed > 100:
                speed_status = "You are driving very fast. Please slow down."
            elif speed > 80:
                speed_status = "You are driving fast. Be cautious."
            else:
                speed_status = "Speed is normal."
            
            return f"The vehicle speed is {speed} kilometers per hour. {speed_status}"
        
        # Traffic queries
        if 'traffic' in cmd:
            traffic_density = round(driving_data.get('traffic_density', 0), 1)
            
            # Determine traffic level
            if traffic_density > 70:
                traffic_level = "High"
                advice = "Heavy traffic ahead. Drive carefully."
            elif traffic_density > 40:
                traffic_level = "Medium"
                advice = "Moderate traffic conditions."
            else:
                traffic_level = "Low"
                advice = "Traffic is clear."
            
            return f"The current traffic density is {traffic_density} percent. Traffic level is {traffic_level}. {advice}"
        
        # Weather queries
        if 'weather' in cmd or 'temperature' in cmd:
            weather = driving_data.get('weather', 'Unknown')
            temperature = round(driving_data.get('temperature', 0), 1)
            
            # Weather advice
            if weather.lower() in ['rain', 'fog', 'snow']:
                advice = "Poor weather conditions. Drive carefully and reduce speed."
            else:
                advice = "Weather conditions are good."
            
            return f"The weather condition is {weather} with temperature {temperature} degrees celsius. {advice}"
        
        # Alertness queries
        if 'alertness' in cmd or 'alert' in cmd or 'drowsy' in cmd or 'fatigue' in cmd or 'tired' in cmd:
            alertness = round(fatigue_data.get('alertness_score', 0), 1)
            fatigue_detected = fatigue_data.get('fatigue_detected', False)
            
            # Alertness status
            if alertness > 75:
                status = "You are alert and focused. Good job."
            elif alertness > 50:
                status = "Your alertness is moderate. Stay focused."
            else:
                status = "You are showing signs of fatigue. Consider taking a break."
            
            if fatigue_detected:
                status += " Warning: Fatigue detected. Please pull over and rest."
            
            return f"The driver alertness level is {alertness} percent. {status}"
        
        # Status/Summary query
        if 'status' in cmd or 'report' in cmd or 'summary' in cmd:
            speed = round(driving_data.get('speed', 0), 1)
            risk_score = round(risk_analysis.get('risk_score', 0), 1)
            risk_level = risk_analysis.get('risk_level', 'Unknown')
            alertness = round(fatigue_data.get('alertness_score', 0), 1)
            traffic_density = round(driving_data.get('traffic_density', 0), 1)
            weather = driving_data.get('weather', 'Unknown')
            
            return (f"System status report: Vehicle speed is {speed} kilometers per hour. "
                   f"Risk score is {risk_score}, level {risk_level}. "
                   f"Driver alertness is {alertness} percent. "
                   f"Traffic density is {traffic_density} percent. "
                   f"Weather is {weather}. All systems operational.")
        
        # Help query
        if 'help' in cmd or 'command' in cmd:
            return ("You can ask about risk score, vehicle speed, traffic conditions, "
                   "weather, driver alertness, or system status. "
                   "You can also say start monitoring or stop monitoring.")
        
        # Default response
        return "Command not recognized. Say help to hear available commands."
    
    def handle_command_with_speech(self, risk_analysis=None, driving_data=None, fatigue_data=None):
        """
        Listen for command and respond with speech
        
        Args:
            risk_analysis (dict): Risk analysis data
            driving_data (dict): Driving data
            fatigue_data (dict): Fatigue data
        """
        command = self.listen()
        if command:
            response = self.process_command(command, risk_analysis, driving_data, fatigue_data)
            self.speak(response)
    
    def continuous_listening(self, get_data_callback, stop_event):
        """
        Continuously listen for commands in background
        
        Args:
            get_data_callback (callable): Function that returns (risk_analysis, driving_data, fatigue_data)
            stop_event (threading.Event): Event to stop listening
        """
        self.speak("Voice assistant activated. Say help for available commands.")
        
        while not stop_event.is_set():
            try:
                command = self.listen()
                if command:
                    # Get latest data
                    risk_analysis, driving_data, fatigue_data = get_data_callback()
                    
                    # Process command
                    response = self.process_command(command, risk_analysis, driving_data, fatigue_data)
                    self.speak(response)
                    
                    # Check if stop command
                    if 'stop monitoring' in command.lower():
                        break
                
                time.sleep(0.5)  # Small delay between listening cycles
                
            except Exception as e:
                print(f"[Voice Assistant Error]: {e}")
                time.sleep(1)
        
        self.speak("Voice assistant deactivated.")


# Example usage
if __name__ == "__main__":
    # Initialize voice assistant
    assistant = VoiceAssistant()
    
    # Example data (replace with real data from your modules)
    risk_analysis = {
        'risk_score': 45.5,
        'risk_level': 'Medium',
        'risk_factors': ['Heavy traffic', 'Moderate speed']
    }
    
    driving_data = {
        'speed': 85.3,
        'weather': 'Clear',
        'traffic_density': 65.2,
        'temperature': 28.5
    }
    
    fatigue_data = {
        'alertness_score': 72.8,
        'fatigue_detected': False
    }
    
    # Test voice commands
    print("\n=== Testing Voice Assistant ===\n")
    
    test_commands = [
        "What is the current risk score?",
        "What is the vehicle speed?",
        "How is the traffic?",
        "What is the weather condition?",
        "What is the driver alertness level?",
        "Give me a status report"
    ]
    
    for command in test_commands:
        print(f"\nCommand: {command}")
        response = assistant.process_command(command, risk_analysis, driving_data, fatigue_data)
        print(f"Response: {response}")
        assistant.speak(response)
        time.sleep(1)
