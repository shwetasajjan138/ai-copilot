"""
Video Analysis Module for AI Co-Pilot
Processes uploaded driving videos and generates real-time alerts
"""

import cv2
import numpy as np
import random
from datetime import datetime


class VideoAnalyzer:
    """Analyze driving videos and generate alerts"""
    
    def __init__(self):
        self.frame_count = 0
        self.analysis_results = []
        self.vehicle_cascade = None
        self.load_vehicle_detector()
        
    def analyze_frame(self, frame, frame_number):
        """
        Analyze a single frame and extract driving parameters
        
        Args:
            frame: OpenCV frame
            frame_number: Current frame number
            
        Returns:
            dict: Analysis results with speed, alertness, traffic, risk
        """
        # Simulate parameter extraction (in real scenario, use ML models)
        # Speed estimation (simulate based on frame motion or use fixed range)
        speed = random.uniform(40, 120)
        
        # Traffic density (simulate based on frame analysis)
        traffic_density = random.uniform(20, 90)
        
        # Driver alertness (simulate - in real scenario, use face detection)
        alertness = random.uniform(40, 95)
        
        # Calculate risk score based on parameters
        risk_score = self.calculate_risk_score(speed, traffic_density, alertness)
        
        # Generate alerts
        alerts = self.generate_alerts(speed, traffic_density, alertness, risk_score)
        
        # Determine risk level
        risk_level = self.get_risk_level(risk_score)
        
        return {
            'frame_number': frame_number,
            'timestamp': frame_number / 30.0,  # Assuming 30 FPS
            'speed': round(speed, 1),
            'traffic_density': round(traffic_density, 1),
            'alertness': round(alertness, 1),
            'risk_score': round(risk_score, 1),
            'risk_level': risk_level,
            'alerts': alerts,
            'safe_driving': len(alerts) == 0
        }
    
    def calculate_risk_score(self, speed, traffic_density, alertness):
        """Calculate risk score based on driving parameters"""
        risk = 0
        
        # Speed contribution
        if speed > 100:
            risk += 30
        elif speed > 80:
            risk += 20
        elif speed > 60:
            risk += 10
        
        # Traffic contribution
        if traffic_density > 70:
            risk += 25
        elif traffic_density > 50:
            risk += 15
        
        # Alertness contribution (inverse)
        if alertness < 50:
            risk += 30
        elif alertness < 70:
            risk += 15
        
        # Add some randomness for realism
        risk += random.uniform(-5, 5)
        
        return max(0, min(100, risk))
    
    def generate_alerts(self, speed, traffic_density, alertness, risk_score):
        """Generate alerts based on driving parameters"""
        alerts = []
        
        # Speed alerts
        if speed > 100:
            alerts.append({
                'type': 'danger',
                'icon': '🔴',
                'message': 'Speed is extremely high. Reduce speed immediately!',
                'parameter': 'speed'
            })
        elif speed > 80:
            alerts.append({
                'type': 'warning',
                'icon': '⚠️',
                'message': 'Speed is too high. Reduce speed.',
                'parameter': 'speed'
            })
        
        # Alertness alerts
        if alertness < 50:
            alerts.append({
                'type': 'danger',
                'icon': '🔴',
                'message': 'Driver drowsiness detected. Pull over immediately!',
                'parameter': 'alertness'
            })
        elif alertness < 70:
            alerts.append({
                'type': 'warning',
                'icon': '⚠️',
                'message': 'Driver alertness is low. Take a break.',
                'parameter': 'alertness'
            })
        
        # Traffic alerts
        if traffic_density > 70:
            alerts.append({
                'type': 'warning',
                'icon': '⚠️',
                'message': 'Heavy traffic ahead. Drive carefully.',
                'parameter': 'traffic'
            })
        
        # Risk alerts
        if risk_score > 70:
            alerts.append({
                'type': 'danger',
                'icon': '🔴',
                'message': 'High risk driving detected. Reduce speed and stay alert.',
                'parameter': 'risk'
            })
        
        # Safe driving
        if len(alerts) == 0:
            alerts.append({
                'type': 'success',
                'icon': '🟢',
                'message': 'Safe driving. Keep it up!',
                'parameter': 'general'
            })
        
        return alerts
    
    def load_vehicle_detector(self):
        """Load vehicle detection cascade (Haar Cascade)"""
        try:
            # Try to load Haar Cascade for vehicle detection
            cascade_path = cv2.data.haarcascades + 'haarcascade_car.xml'
            self.vehicle_cascade = cv2.CascadeClassifier(cascade_path)
            if self.vehicle_cascade.empty():
                print("Warning: Vehicle cascade not loaded. Using simulation.")
                self.vehicle_cascade = None
        except:
            print("Warning: Could not load vehicle detector. Using simulation.")
            self.vehicle_cascade = None
    
    def detect_vehicles(self, frame):
        """Detect vehicles in frame"""
        vehicles = []
        
        if self.vehicle_cascade is not None:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            detected = self.vehicle_cascade.detectMultiScale(gray, 1.1, 3)
            
            for (x, y, w, h) in detected:
                vehicles.append({'x': x, 'y': y, 'w': w, 'h': h})
        else:
            # Simulate vehicle detection
            height, width = frame.shape[:2]
            num_vehicles = random.randint(1, 4)
            
            for i in range(num_vehicles):
                x = random.randint(int(width * 0.2), int(width * 0.8))
                y = random.randint(int(height * 0.1), int(height * 0.5))
                w = random.randint(80, 150)
                h = random.randint(60, 100)
                vehicles.append({'x': x, 'y': y, 'w': w, 'h': h})
        
        return vehicles
    
    def draw_tesla_road_overlay(self, frame, analysis, vehicles):
        """Draw Tesla-style road visualization overlay"""
        height, width = frame.shape[:2]
        overlay = frame.copy()
        
        # 1. Draw road grid (3D perspective)
        grid_color = (80, 80, 80)
        
        # Horizontal grid lines (perspective)
        for i in range(height - 100, int(height * 0.3), -50):
            # Calculate perspective width
            progress = (height - i) / (height - int(height * 0.3))
            left_x = int(width * 0.5 - (width * 0.4 * progress))
            right_x = int(width * 0.5 + (width * 0.4 * progress))
            cv2.line(overlay, (left_x, i), (right_x, i), grid_color, 1)
        
        # Vertical grid lines (converging to horizon)
        horizon_y = int(height * 0.3)
        horizon_center = width // 2
        
        for i in range(-3, 4):
            start_x = int(width * 0.5 + (i * width * 0.1))
            end_x = int(horizon_center + (i * 30))
            cv2.line(overlay, (start_x, height - 50), (end_x, horizon_y), grid_color, 1)
        
        # 2. Draw lane lines (white, converging)
        lane_color = (255, 255, 255)
        
        # Left lane
        cv2.line(overlay, (int(width * 0.3), height - 20), 
                (int(width * 0.42), horizon_y), lane_color, 3)
        
        # Right lane
        cv2.line(overlay, (int(width * 0.7), height - 20), 
                (int(width * 0.58), horizon_y), lane_color, 3)
        
        # Center dashed line
        dash_length = 30
        gap_length = 20
        y_start = height - 20
        y_end = horizon_y
        
        for y in range(y_start, y_end, -(dash_length + gap_length)):
            if y - dash_length < y_end:
                break
            
            # Calculate x position with perspective
            progress = (height - y) / (height - y_end)
            x = int(width * 0.5)
            
            cv2.line(overlay, (x, y), (x, y - dash_length), (255, 255, 0), 2)
        
        # 3. Draw recommended driving path (blue line in center)
        path_color = (255, 150, 0)  # Orange-blue
        path_points = []
        
        for y in range(height - 50, horizon_y, -20):
            progress = (height - y) / (height - horizon_y)
            x = int(width * 0.5)
            path_points.append([x, y])
        
        if len(path_points) > 1:
            path_points = np.array(path_points, dtype=np.int32)
            cv2.polylines(overlay, [path_points], False, path_color, 4)
        
        # 4. Draw AI vehicle position (bottom center)
        vehicle_width = 60
        vehicle_height = 80
        vehicle_x = width // 2 - vehicle_width // 2
        vehicle_y = height - vehicle_height - 30
        
        # Vehicle body (cyan)
        cv2.rectangle(overlay, (vehicle_x, vehicle_y), 
                     (vehicle_x + vehicle_width, vehicle_y + vehicle_height), 
                     (255, 255, 0), -1)
        
        # Vehicle outline
        cv2.rectangle(overlay, (vehicle_x, vehicle_y), 
                     (vehicle_x + vehicle_width, vehicle_y + vehicle_height), 
                     (255, 255, 255), 2)
        
        # Vehicle indicator (small triangle on top)
        triangle_pts = np.array([
            [width // 2, vehicle_y - 10],
            [width // 2 - 10, vehicle_y],
            [width // 2 + 10, vehicle_y]
        ], dtype=np.int32)
        cv2.fillPoly(overlay, [triangle_pts], (0, 255, 255))
        
        # 5. Draw detected vehicles
        for vehicle in vehicles:
            x, y, w, h = vehicle['x'], vehicle['y'], vehicle['w'], vehicle['h']
            
            # Bounding box (green)
            cv2.rectangle(overlay, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Distance indicator
            distance = int((height - y) / 10)  # Rough distance estimate
            cv2.putText(overlay, f"{distance}m", (x, y - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            # Draw marker on road grid
            marker_x = x + w // 2
            marker_y = y + h
            cv2.circle(overlay, (marker_x, marker_y), 8, (0, 255, 0), -1)
            cv2.circle(overlay, (marker_x, marker_y), 10, (255, 255, 255), 2)
        
        # 6. Draw AI alerts overlay
        if analysis['alerts']:
            alert = analysis['alerts'][0]
            alert_text = alert['message']
            
            # Alert background
            alert_width = 600
            alert_height = 60
            alert_x = (width - alert_width) // 2
            alert_y = 80
            
            # Determine alert color
            if alert['type'] == 'danger':
                alert_bg_color = (0, 0, 200)  # Red
            elif alert['type'] == 'warning':
                alert_bg_color = (0, 165, 255)  # Orange
            else:
                alert_bg_color = (0, 200, 0)  # Green
            
            # Draw alert box
            cv2.rectangle(overlay, (alert_x, alert_y), 
                         (alert_x + alert_width, alert_y + alert_height), 
                         alert_bg_color, -1)
            cv2.rectangle(overlay, (alert_x, alert_y), 
                         (alert_x + alert_width, alert_y + alert_height), 
                         (255, 255, 255), 2)
            
            # Alert text (wrap if needed)
            max_chars = 50
            if len(alert_text) > max_chars:
                words = alert_text.split()
                lines = []
                current_line = []
                for word in words:
                    if len(' '.join(current_line + [word])) <= max_chars:
                        current_line.append(word)
                    else:
                        lines.append(' '.join(current_line))
                        current_line = [word]
                if current_line:
                    lines.append(' '.join(current_line))
            else:
                lines = [alert_text]
            
            # Draw text lines
            text_y = alert_y + 25
            for line in lines:
                text_size = cv2.getTextSize(line, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
                text_x = alert_x + (alert_width - text_size[0]) // 2
                cv2.putText(overlay, line, (text_x, text_y), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                text_y += 25
        
        # 7. Draw speed and metrics overlay (top left)
        metrics_x = 20
        metrics_y = 30
        
        # Semi-transparent background
        cv2.rectangle(overlay, (10, 10), (250, 140), (15, 23, 42), -1)
        
        # Speed
        speed_color = (0, 0, 255) if analysis['speed'] > 80 else (0, 255, 0)
        cv2.putText(overlay, f"Speed: {analysis['speed']} km/h", 
                   (metrics_x, metrics_y), cv2.FONT_HERSHEY_SIMPLEX, 0.6, speed_color, 2)
        
        # Alertness
        alertness_color = (0, 0, 255) if analysis['alertness'] < 60 else (0, 255, 0)
        cv2.putText(overlay, f"Alertness: {analysis['alertness']}%", 
                   (metrics_x, metrics_y + 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, alertness_color, 2)
        
        # Risk
        risk_color = (0, 0, 255) if analysis['risk_score'] > 70 else \
                     (0, 165, 255) if analysis['risk_score'] > 40 else (0, 255, 0)
        cv2.putText(overlay, f"Risk: {analysis['risk_score']}", 
                   (metrics_x, metrics_y + 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, risk_color, 2)
        
        # Traffic
        cv2.putText(overlay, f"Traffic: {analysis['traffic_density']}%", 
                   (metrics_x, metrics_y + 90), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Vehicles detected
        cv2.putText(overlay, f"Vehicles: {len(vehicles)}", 
                   (metrics_x, metrics_y + 120), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        
        # Blend overlay with original frame
        result = cv2.addWeighted(frame, 0.6, overlay, 0.4, 0)
        
        return result
    
    def get_risk_level(self, risk_score):
        """Get risk level label"""
        if risk_score > 70:
            return 'High'
        elif risk_score > 40:
            return 'Medium'
        else:
            return 'Low'
    
    def get_risk_color(self, risk_score):
        """Get risk color for visualization"""
        if risk_score > 70:
            return '#EF4444'  # Red
        elif risk_score > 40:
            return '#F59E0B'  # Yellow
        else:
            return '#10B981'  # Green
    
    def annotate_frame(self, frame, analysis):
        """
        Annotate frame with Tesla-style road visualization
        
        Args:
            frame: OpenCV frame
            analysis: Analysis results dict
            
        Returns:
            Annotated frame with Tesla-style overlay
        """
        # Detect vehicles
        vehicles = self.detect_vehicles(frame)
        
        # Draw Tesla-style road overlay
        annotated = self.draw_tesla_road_overlay(frame, analysis, vehicles)
        
        return annotated
    
    def process_video(self, video_path, max_frames=None):
        """
        Process entire video and return analysis results
        
        Args:
            video_path: Path to video file
            max_frames: Maximum frames to process (None for all)
            
        Returns:
            list: Analysis results for each frame
        """
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise ValueError("Could not open video file")
        
        results = []
        frame_number = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Analyze frame
            analysis = self.analyze_frame(frame, frame_number)
            results.append(analysis)
            
            frame_number += 1
            
            # Check max frames limit
            if max_frames and frame_number >= max_frames:
                break
        
        cap.release()
        return results
    
    def get_video_info(self, video_path):
        """Get video information"""
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            return None
        
        info = {
            'total_frames': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
            'fps': int(cap.get(cv2.CAP_PROP_FPS)),
            'width': int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
            'height': int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
            'duration': int(cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS))
        }
        
        cap.release()
        return info


# Example usage
if __name__ == "__main__":
    analyzer = VideoAnalyzer()
    
    # Test with sample frame
    test_frame = np.zeros((480, 640, 3), dtype=np.uint8)
    analysis = analyzer.analyze_frame(test_frame, 0)
    
    print("Video Analysis Test:")
    print(f"Speed: {analysis['speed']} km/h")
    print(f"Alertness: {analysis['alertness']}%")
    print(f"Risk Score: {analysis['risk_score']}")
    print(f"Risk Level: {analysis['risk_level']}")
    print(f"Alerts: {len(analysis['alerts'])}")
    for alert in analysis['alerts']:
        print(f"  {alert['icon']} {alert['message']}")
