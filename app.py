from flask import Flask, render_template, jsonify, request, Response, send_from_directory
import cv2
import json
import os
import tempfile
from werkzeug.utils import secure_filename
from modules.data_collection import DataCollector
from modules.driver_monitoring import DriverMonitor
from modules.risk_analysis import RiskAnalyzer
from modules.decision_agent import DecisionAgent
from modules.video_analysis import VideoAnalyzer
from modules.trip_recommender import TripRecommender
from modules.trip_planner import trip_planner
from database import init_db, save_risk_event, save_trip, get_full_report, save_intoxication_event
import threading
import time

app = Flask(__name__)

# Initialise database on startup
init_db()

# Initialize modules
data_collector = DataCollector()
driver_monitor = DriverMonitor()
risk_analyzer = RiskAnalyzer()
decision_agent = DecisionAgent()
video_analyzer = VideoAnalyzer()
trip_recommender = TripRecommender(data_collector)

# Global state
camera = None
camera_lock = threading.Lock()
current_district = "Hubballi"
monitoring_active = False

# Video upload configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max file size

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def init_camera():
    global camera
    with camera_lock:
        if camera is None or not camera.isOpened():
            if camera is not None:
                camera.release()
            camera = cv2.VideoCapture(0)
            # Optimize camera settings for real-time
            camera.set(cv2.CAP_PROP_BUFFERSIZE, 1)  # Minimize buffer
            camera.set(cv2.CAP_PROP_FPS, 30)  # 30 FPS
            camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)  # Optimal resolution
            camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            camera.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))  # Fast codec
        return camera

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/detection')
def detection():
    return render_template('detection.html')

@app.route('/mobile-detection')
def mobile_detection():
    return render_template('mobile_detection.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/reports')
def reports():
    return render_template('reports.html')

@app.route('/trip-planner')
def trip_planner_page():
    return render_template('trip_planner.html')

@app.route('/video-analysis')
def video_analysis():
    return render_template('video_analysis.html')

@app.route('/api/districts')
def get_districts():
    """Get list of all Karnataka districts"""
    districts = data_collector.get_all_districts()
    return jsonify({'districts': districts})

@app.route('/api/data')
def get_data():
    try:
        city = request.args.get('city', request.args.get('district', current_district))
        use_real_traffic = request.args.get('real_traffic', 'true').lower() == 'true'
        
        print(f"\n>>> API /api/data called with city: {city}")
        
        driving_data = data_collector.collect_all_data(city, use_real_traffic)
        
        # Get driver monitoring data (with fallback if camera fails)
        try:
            cap = init_camera()
            frame = driver_monitor.get_frame(cap)
            fatigue_data = driver_monitor.detect_fatigue(frame)
        except Exception as cam_error:
            print(f">>> Camera error (using simulated data): {cam_error}")
            # Use simulated fatigue data if camera fails
            fatigue_data = {
                'alertness_score': 85.0,
                'fatigue_detected': False,
                'eyes_closed': False,
                'yawn_detected': False,
                'phone_detected': False,
                'head_turned': False,
                'head_direction': 'forward',
                'camera_blocked': False,
                'camera_status': 'simulated',
                'no_face_frames': 0
            }
        
        # Risk analysis
        risk_data = risk_analyzer.analyze_risk(driving_data, fatigue_data)

        # Persist medium/high risk events
        if risk_data['risk_level'] >= 1:
            try:
                save_risk_event({
                    'risk_level':    int(risk_data['risk_level']),
                    'risk_score':    float(risk_data['risk_score']),
                    'risk_factors':  risk_data['risk_factors'],
                    'speed':         float(driving_data['speed']),
                    'weather':       str(driving_data['weather']),
                    'traffic_level': str(driving_data['traffic_level']),
                    'location':      str(driving_data['location']),
                })
            except Exception as db_err:
                print(f'[DB] risk_event save error: {db_err}')

        # Persist intoxication events (level >= 1 = possible)
        if fatigue_data.get('intox_level', 0) >= 1:
            try:
                save_intoxication_event({
                    'intox_level':    int(fatigue_data['intox_level']),
                    'intox_label':    str(fatigue_data['intox_label']),
                    'sway_score':     float(fatigue_data['sway_score']),
                    'sway_reversals': int(fatigue_data.get('sway_reversals', 0)),
                    'alertness_score': float(fatigue_data['alertness_score']),
                    'location':       str(driving_data['location']),
                })
            except Exception as db_err:
                print(f'[DB] intoxication save error: {db_err}')

        # Get recommendations
        recommendations = decision_agent.generate_recommendations(risk_data, driving_data, fatigue_data)
        
        response_data = {
            'driving': {
                'speed': float(driving_data['speed']),
                'weather': str(driving_data['weather']),
                'temperature': float(driving_data['temperature']),
                'humidity': int(driving_data['humidity']),
                'wind_speed': float(driving_data['wind_speed']),
                'weather_description': str(driving_data['weather_description']),
                'traffic': float(driving_data['traffic_density']),
                'traffic_level': str(driving_data['traffic_level']),
                'traffic_color': str(driving_data['traffic_color']),
                'road_type': str(driving_data['road_type']),
                'coordinates': [float(driving_data['coordinates'][0]), float(driving_data['coordinates'][1])],
                'location': str(driving_data['location']),
                'district': str(driving_data['district']),
                'gps': driving_data['gps']
            },
            'driver': {
                'alertness': float(fatigue_data['alertness_score']),
                'fatigue_detected': bool(fatigue_data['fatigue_detected']),
                'eyes_closed': bool(fatigue_data['eyes_closed']),
                'yawn_detected': bool(fatigue_data['yawn_detected']),
                'phone_detected': bool(fatigue_data.get('phone_detected', False)),
                'head_turned': bool(fatigue_data.get('head_turned', False)),
                'head_direction': str(fatigue_data.get('head_direction', 'forward')),
                'ear': float(fatigue_data.get('ear', 0.3)),
                'mar': float(fatigue_data.get('mar', 0.4)),
                'blink_frequency': float(fatigue_data.get('blink_frequency', 15)),
                'camera_blocked': bool(fatigue_data.get('camera_blocked', False)),
                'camera_status': str(fatigue_data.get('camera_status', 'active')),
                'no_face_frames': int(fatigue_data.get('no_face_frames', 0)),
                'alert_info': fatigue_data.get('alert_info', {'level': 0, 'siren_level': 0}),
                'sway_score':    float(fatigue_data.get('sway_score', 0)),
                'intox_level':   int(fatigue_data.get('intox_level', 0)),
                'intox_label':   str(fatigue_data.get('intox_label', 'None')),
                'sway_reversals': int(fatigue_data.get('sway_reversals', 0)),
            },
            'risk': {
                'level': int(risk_data['risk_level']),
                'score': float(risk_data['risk_score']),
                'factors': [str(f) for f in risk_data['risk_factors']]
            },
            'recommendations': [str(r) for r in recommendations['recommendations']],
            'suggested_speed': float(recommendations['suggested_speed']),
            'suggested_mode': str(recommendations['suggested_mode'])
        }
        
        print(f">>> Returning data for {city}: Weather={response_data['driving']['weather']}, Temp={response_data['driving']['temperature']}°C\n")
        
        return jsonify(response_data)
    
    except Exception as e:
        print(f">>> ERROR in /api/data: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/rest_locations')
def get_rest_locations():
    """Return rest stops and hotels for the selected city."""
    city = request.args.get('city', 'Hubballi')
    data = data_collector.get_rest_locations(city)
    return jsonify(data)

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
    last_detection_time = time.time()
    detection_interval = 0.033  # Process every frame at 30 FPS
    last_fatigue_data = None
    
    while True:
        try:
            frame = driver_monitor.get_frame(cap)
            if frame is None:
                time.sleep(0.01)
                continue
            
            current_time = time.time()
            
            # Process detection every frame for real-time
            if current_time - last_detection_time >= detection_interval:
                try:
                    last_fatigue_data = driver_monitor.detect_fatigue(frame)
                    last_detection_time = current_time
                except Exception as e:
                    print(f"Detection error: {e}")
            
            # Encode frame with good quality
            encode_param = [int(cv2.IMWRITE_JPEG_QUALITY), 85]
            ret, buffer = cv2.imencode('.jpg', frame, encode_param)
            
            if not ret:
                continue
                
            frame_bytes = buffer.tobytes()
            del buffer
            
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
            
        except GeneratorExit:
            break
        except Exception as e:
            print(f"Frame generation error: {e}")
            time.sleep(0.01)
            continue

@app.route('/api/voice_command', methods=['POST'])
def process_voice_command():
    """Process voice command and return response"""
    try:
        data = request.get_json()
        command = data.get('command', '')
        city = data.get('city', current_district)
        
        # Get current system data
        driving_data = data_collector.collect_all_data(city)
        
        # Get driver monitoring data
        cap = init_camera()
        frame = driver_monitor.get_frame(cap)
        fatigue_data = driver_monitor.detect_fatigue(frame)
        
        # Risk analysis
        risk_data = risk_analyzer.analyze_risk(driving_data, fatigue_data)
        
        # Process command
        response_text = process_command_logic(command, risk_data, driving_data, fatigue_data)
        
        return jsonify({
            'success': True,
            'command': command,
            'response': response_text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e),
            'response': 'Unable to process command. Please try again.'
        }), 500

def process_command_logic(command, risk_data, driving_data, fatigue_data):
    """Process voice command and return appropriate response"""
    cmd = command.lower().strip()
    
    # Start/Stop monitoring
    if 'start monitoring' in cmd:
        return 'Monitoring started. Drive safely.'
    if 'stop monitoring' in cmd:
        return 'Monitoring stopped.'
    
    # Risk score
    if 'risk score' in cmd or 'risk level' in cmd or ('what' in cmd and 'risk' in cmd):
        risk_score = round(risk_data['risk_score'], 1)
        risk_level = risk_data['risk_level']
        condition = 'safe' if risk_data['risk_level'] == 0 else 'moderate' if risk_data['risk_level'] == 1 else 'dangerous'
        return f"The current risk score is {risk_score}. Risk level is {risk_level}. Driving conditions are {condition}."
    
    # Speed
    if 'speed' in cmd or 'how fast' in cmd:
        speed = round(driving_data['speed'], 1)
        status = 'very fast' if speed > 100 else 'fast' if speed > 80 else 'normal'
        return f"The vehicle speed is {speed} kilometers per hour. Speed is {status}."
    
    # Traffic
    if 'traffic' in cmd:
        traffic = round(driving_data['traffic_density'], 1)
        level = driving_data['traffic_level']
        return f"The current traffic density is {traffic} percent. Traffic level is {level}."
    
    # Weather
    if 'weather' in cmd or 'temperature' in cmd:
        weather = driving_data['weather']
        temp = round(driving_data['temperature'], 1)
        return f"The weather condition is {weather} with temperature {temp} degrees celsius."
    
    # Alertness
    if 'alertness' in cmd or 'alert' in cmd or 'drowsy' in cmd or 'fatigue' in cmd:
        alertness = round(fatigue_data['alertness_score'], 1)
        status = 'alert and focused' if alertness > 75 else 'moderate' if alertness > 50 else 'showing signs of fatigue'
        return f"The driver alertness level is {alertness} percent. You are {status}."
    
    # Status
    if 'status' in cmd or 'report' in cmd or 'summary' in cmd:
        speed = round(driving_data['speed'], 1)
        risk_score = round(risk_data['risk_score'], 1)
        alertness = round(fatigue_data['alertness_score'], 1)
        return f"System status: Speed {speed} kilometers per hour. Risk score {risk_score}. Alertness {alertness} percent. All systems operational."
    
    # Help
    if 'help' in cmd:
        return 'You can ask about risk score, vehicle speed, traffic conditions, weather, driver alertness, or system status.'
    
    return 'Command not recognized. Say help for available commands.'

@app.route('/api/gps/location', methods=['POST'])
def update_gps_location():
    """Update GPS location from browser geolocation"""
    try:
        data = request.get_json()
        lat = data.get('latitude')
        lon = data.get('longitude')
        accuracy = data.get('accuracy', 10)
        
        if lat and lon:
            location = data_collector.gps_tracker.update_location(lat, lon, accuracy)
            return jsonify({'success': True, 'location': location})
        
        return jsonify({'success': False, 'error': 'Missing coordinates'}), 400
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/traffic/route')
def get_route_traffic():
    """Get traffic info for a route"""
    try:
        origin_lat = float(request.args.get('origin_lat'))
        origin_lon = float(request.args.get('origin_lon'))
        dest_lat = float(request.args.get('dest_lat'))
        dest_lon = float(request.args.get('dest_lon'))
        
        routes = data_collector.gps_tracker.get_route_info(origin_lat, origin_lon, dest_lat, dest_lon)
        return jsonify({'success': True, 'routes': routes})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/trip/plan', methods=['POST'])
def plan_trip():
    """Plan a complete trip"""
    try:
        data = request.get_json()
        result = trip_recommender.plan_trip(data)
        return jsonify({'success': True, 'result': result})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/trip/suggest', methods=['POST'])
def suggest_dates():
    """Suggest 7 optimal travel dates"""
    try:
        data = request.get_json()
        suggestions = trip_recommender.suggest_dates(
            data['origin'], 
            data['destination'], 
            data['date'],
            data.get('passengers', 1)
        )
        return jsonify({'success': True, 'suggestions': suggestions})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/trip/analyse', methods=['POST'])
def analyse_date():
    """Analyse a specific date and time"""
    try:
        data = request.get_json()
        analysis = trip_recommender.analyse_date(
            data['date'],
            data['time'],
            data['origin'],
            data['destination'],
            data.get('passengers', 1)
        )
        return jsonify({'success': True, 'analysis': analysis})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/plan_trip', methods=['POST'])
def plan_trip_api():
    """Plan a trip with 3 modes: Solo, Family, Group"""
    try:
        data = request.get_json()
        print(f"\n>>> Trip planning request: {data}")
        result = trip_planner.plan_trip(data)
        print(f">>> Trip planning result: {result}")

        # Save trip to database
        try:
            save_trip({
                'mode':         data.get('mode', 'solo'),
                'from_city':    data.get('from', ''),
                'to_city':      data.get('to', ''),
                'travel_date':  data.get('date'),
                'distance_km':  result.get('distance', 0),
                'duration':     result.get('duration', ''),
                'total_people': result.get('totalPeople', 1),
                'total_cars':   result.get('totalCars', 1),
                'fuel_cost':    result.get('costs', {}).get('fuel', 0),
                'toll_cost':    result.get('costs', {}).get('toll', 0),
                'food_cost':    result.get('costs', {}).get('food', 0),
                'total_cost':   result.get('costs', {}).get('total', 0),
            })
        except Exception as db_err:
            print(f'[DB] trip save error: {db_err}')

        return jsonify(result)
    except Exception as e:
        print(f">>> ERROR in plan_trip_api: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/data')
def reports_data():
    """Return all real data for the reports page."""
    try:
        return jsonify(get_full_report())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/drowsiness')
def reports_drowsiness():
    """Return paginated drowsiness alert rows."""
    from database import get_drowsiness_alerts
    limit = int(request.args.get('limit', 50))
    rows  = get_drowsiness_alerts(limit=limit)
    return jsonify({'alerts': rows})

@app.route('/api/suggest_dates', methods=['POST'])
def suggest_dates_api():
    """Suggest best travel dates based on selected date"""
    try:
        data = request.get_json()
        from_city = data.get('from', '')
        to_city = data.get('to', '')
        date = data.get('date', '')
        mode = data.get('mode', 'solo')
        num_people = data.get('people', 1)
        
        if not from_city or not to_city or not date:
            return jsonify({'error': 'Missing required fields'}), 400
        
        suggestions = trip_planner.suggest_dates(from_city, to_city, date, mode, num_people)
        return jsonify({'suggestions': suggestions})
    except Exception as e:
        print(f">>> ERROR in suggest_dates_api: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/cars', methods=['GET'])
def get_cars():
    """Get all saved cars"""
    cars = trip_recommender.get_saved_cars()
    return jsonify({'success': True, 'cars': cars})

@app.route('/api/cars', methods=['POST'])
def save_car():
    """Save a new car"""
    try:
        data = request.get_json()
        car = trip_recommender.save_car(data)
        return jsonify({'success': True, 'car': car})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/cars/<int:car_id>', methods=['DELETE'])
def delete_car(car_id):
    """Delete a saved car"""
    try:
        trip_recommender.delete_car(car_id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/people', methods=['GET'])
def get_people():
    """Get all saved people"""
    people = trip_recommender.get_saved_people()
    return jsonify({'success': True, 'people': people})

@app.route('/api/people', methods=['POST'])
def save_person():
    """Save a new person"""
    try:
        data = request.get_json()
        person = trip_recommender.save_person(data)
        return jsonify({'success': True, 'person': person})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/people/<int:person_id>', methods=['DELETE'])
def delete_person(person_id):
    """Delete a saved person"""
    try:
        trip_recommender.delete_person(person_id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/upload_video', methods=['POST'])
def upload_video():
    """Handle video upload"""
    try:
        if 'video' not in request.files:
            return jsonify({'success': False, 'error': 'No video file provided'}), 400
        
        file = request.files['video']
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            timestamp = int(time.time())
            filename = f"{timestamp}_{filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Get video info
            video_info = video_analyzer.get_video_info(filepath)
            
            return jsonify({
                'success': True,
                'filename': filename,
                'filepath': filepath,
                'video_info': video_info
            })
        else:
            return jsonify({'success': False, 'error': 'Invalid file type'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analyze_video/<filename>')
def analyze_video(filename):
    """Analyze uploaded video and stream results"""
    try:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        if not os.path.exists(filepath):
            return jsonify({'success': False, 'error': 'Video not found'}), 404
        
        cap = cv2.VideoCapture(filepath)
        
        def generate():
            frame_number = 0
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Analyze frame
                analysis = video_analyzer.analyze_frame(frame, frame_number)
                
                # Annotate frame
                annotated_frame = video_analyzer.annotate_frame(frame, analysis)
                
                # Encode frame
                ret, buffer = cv2.imencode('.jpg', annotated_frame)
                frame_bytes = buffer.tobytes()
                
                # Send frame and analysis data
                yield (b'--frame\r\n'
                       b'Content-Type: image/jpeg\r\n'
                       b'X-Frame-Analysis: ' + json.dumps(analysis).encode() + b'\r\n\r\n' + 
                       frame_bytes + b'\r\n')
                
                frame_number += 1
                time.sleep(0.033)  # ~30 FPS
            
            cap.release()
        
        return Response(generate(), mimetype='multipart/x-mixed-replace; boundary=frame')
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/video_frame_analysis/<filename>/<int:frame_number>')
def get_frame_analysis(filename, frame_number):
    """Get analysis for specific frame"""
    try:
        print(f"\n>>> API called: /api/video_frame_analysis/{filename}/{frame_number}")
        
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        print(f">>> Full filepath: {filepath}")
        print(f">>> File exists: {os.path.exists(filepath)}")
        
        if not os.path.exists(filepath):
            print(f">>> ERROR: Video file not found: {filepath}")
            return jsonify({'success': False, 'error': 'Video not found'}), 404
        
        # Create a new capture for this request
        cap = cv2.VideoCapture(filepath)
        
        if not cap.isOpened():
            print(f">>> ERROR: Could not open video file")
            cap.release()
            return jsonify({'success': False, 'error': 'Could not open video'}), 500
        
        # Get total frames
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        print(f">>> Total frames: {total_frames}, Requested frame: {frame_number}")
        
        # If frame number exceeds total, loop back
        if frame_number >= total_frames:
            frame_number = frame_number % total_frames
            print(f">>> Looping back to frame: {frame_number}")
        
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        
        ret, frame = cap.read()
        if not ret:
            cap.release()
            print(f">>> ERROR: Could not read frame {frame_number}")
            return jsonify({'success': False, 'error': 'Frame not found'}), 404
        
        # Analyze frame
        analysis = video_analyzer.analyze_frame(frame, frame_number)
        
        print(f">>> Analysis result: speed={analysis['speed']}, alertness={analysis['alertness']}, traffic={analysis['traffic_density']}, risk={analysis['risk_score']}")
        
        cap.release()
        
        return jsonify({
            'success': True,
            'analysis': analysis
        })
        
    except Exception as e:
        print(f">>> ERROR in get_frame_analysis: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded video files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/manifest.json')
def manifest():
    return send_from_directory('static', 'manifest.json')

@app.route('/service-worker.js')
def service_worker():
    return send_from_directory('static', 'service-worker.js')

if __name__ == '__main__':
    import socket
    
    # Get local IP address
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    
    print("\n" + "="*60)
    print("🚀 AI Co-Pilot Server Starting...")
    print("="*60)
    print(f"\n📱 Access from this computer:")
    print(f"   http://localhost:5000")
    print(f"   http://127.0.0.1:5000")
    print(f"\n📱 Access from mobile/other devices on same WiFi:")
    print(f"   http://{local_ip}:5000")
    
    # Try to get all network interfaces
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        network_ip = s.getsockname()[0]
        s.close()
        if network_ip != local_ip:
            print(f"   http://{network_ip}:5000")
    except:
        pass
    
    print(f"\n⚠️  Make sure:")
    print(f"   1. Your phone and computer are on the SAME WiFi network")
    print(f"   2. Windows Firewall allows Python (port 5000)")
    print(f"   3. Your router doesn't block local connections")
    print("\n" + "="*60 + "\n")
    
    app.run(debug=True, threaded=True, host='0.0.0.0', port=5000)
