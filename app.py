from flask import Flask, render_template, jsonify, request, Response
import cv2
import json
from modules.data_collection import DataCollector
from modules.driver_monitoring import DriverMonitor
from modules.risk_analysis import RiskAnalyzer
from modules.decision_agent import DecisionAgent
import threading
import time

app = Flask(__name__)

# Initialize modules
data_collector = DataCollector()
driver_monitor = DriverMonitor()
risk_analyzer = RiskAnalyzer()
decision_agent = DecisionAgent()

# Global state
camera = None
current_district = "Hubballi"
monitoring_active = False

def init_camera():
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0)
    return camera

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/detection')
def detection():
    return render_template('detection.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/reports')
def reports():
    return render_template('reports.html')

@app.route('/api/districts')
def get_districts():
    """Get list of all Karnataka districts"""
    districts = data_collector.get_all_districts()
    return jsonify({'districts': districts})

@app.route('/api/data')
def get_data():
    district = request.args.get('district', current_district)
    driving_data = data_collector.collect_all_data(district)
    
    # Get driver monitoring data
    cap = init_camera()
    frame = driver_monitor.get_frame(cap)
    fatigue_data = driver_monitor.detect_fatigue(frame)
    
    # Risk analysis
    risk_data = risk_analyzer.analyze_risk(driving_data, fatigue_data)
    
    # Get recommendations
    recommendations = decision_agent.generate_recommendations(risk_data, driving_data, fatigue_data)
    
    return jsonify({
        'driving': {
            'speed': round(driving_data['speed'], 1),
            'weather': driving_data['weather'],
            'temperature': round(driving_data['temperature'], 1),
            'humidity': driving_data['humidity'],
            'wind_speed': driving_data['wind_speed'],
            'weather_description': driving_data['weather_description'],
            'traffic': round(driving_data['traffic_density'], 1),
            'traffic_level': driving_data['traffic_level'],
            'traffic_color': driving_data['traffic_color'],
            'road_type': driving_data['road_type'],
            'coordinates': driving_data['coordinates'],
            'location': driving_data['location'],
            'district': driving_data['district']
        },
        'driver': {
            'alertness': round(fatigue_data['alertness_score'], 1),
            'fatigue_detected': fatigue_data['fatigue_detected'],
            'eyes_closed': fatigue_data['eyes_closed'],
            'yawn_detected': fatigue_data['yawn_detected']
        },
        'risk': {
            'level': risk_data['risk_level'],
            'score': round(risk_data['risk_score'], 1),
            'factors': risk_data['risk_factors']
        },
        'recommendations': recommendations['recommendations'],
        'suggested_speed': round(recommendations['suggested_speed'], 1),
        'suggested_mode': recommendations['suggested_mode']
    })

@app.route('/api/environment')
def get_environment():
    """Generate simulated environment objects for 3D visualization"""
    import random
    
    vehicles = []
    for i in range(random.randint(3, 8)):
        vehicles.append({
            'id': f'vehicle_{i}',
            'type': random.choice(['car', 'truck', 'suv']),
            'position': [random.uniform(-10, 10), 0, random.uniform(-50, -10)],
            'speed': random.uniform(40, 100)
        })
    
    pedestrians = []
    for i in range(random.randint(0, 3)):
        pedestrians.append({
            'id': f'pedestrian_{i}',
            'position': [random.uniform(-5, 5), 0, random.uniform(-20, -5)]
        })
    
    traffic_lights = []
    for i in range(random.randint(1, 3)):
        traffic_lights.append({
            'id': f'light_{i}',
            'position': [random.choice([-8, 8]), 5, random.uniform(-40, -15)],
            'state': random.choice(['red', 'yellow', 'green'])
        })
    
    return jsonify({
        'vehicles': vehicles,
        'pedestrians': pedestrians,
        'traffic_lights': traffic_lights,
        'obstacles': []
    })

def generate_frames():
    cap = init_camera()
    while True:
        frame = driver_monitor.get_frame(cap)
        if frame is None:
            break
        
        fatigue_data = driver_monitor.detect_fatigue(frame)
        
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True, threaded=True)
