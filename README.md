# 🚗 AI Co-Pilot: Tesla-Style Autopilot Dashboard

An intelligent driving assistant with a futuristic Tesla-style 3D visualization dashboard that monitors driving conditions, detects risky behavior, and provides real-time recommendations.

## ✨ Features

### 🎨 Tesla-Style UI
- **3D Autopilot Visualization** with Three.js
- **Glassmorphism Design** with neon effects
- **Real-time 3D Environment** showing vehicles, pedestrians, and traffic lights
- **Animated Road Lanes** with forward movement
- **Risk-based Car Glow** (green/yellow/red)

### 🤖 AI Capabilities
- **Real-time driving parameter monitoring** (speed, weather, traffic)
- **Driver fatigue detection** using MediaPipe face mesh (eye closure, yawning)
- **AI-based risk analysis** with ML model
- **Real-time driving recommendations**
- **Voice assistant** with Web Speech API
- **Live weather integration** with OpenWeatherMap
- **Interactive maps** with Leaflet.js

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Flask Web Application                        │
│                  (Tesla-Style Dashboard UI)                     │
└────────────┬────────────────────────────────────┬───────────────┘
             │                                    │
    ┌────────▼────────┐                  ┌────────▼────────┐
    │   Frontend      │                  │   Backend API   │
    │                 │                  │                 │
    │ • Three.js 3D   │                  │ • Flask Routes  │
    │ • Leaflet Maps  │◄─────────────────┤ • REST API      │
    │ • Voice API     │   JSON Data      │ • Video Stream  │
    │ • Chart.js      │                  │                 │
    └─────────────────┘                  └────────┬────────┘
                                                  │
                    ┌─────────────────────────────┼─────────────────┐
                    │                             │                 │
          ┌─────────▼─────────┐       ┌──────────▼──────┐  ┌───────▼────────┐
          │  Data Collection  │       │     Driver      │  │ Risk Analysis  │
          │      Module       │       │   Monitoring    │  │     Module     │
          │                   │       │     Module      │  │   (AI Model)   │
          │ • Weather API     │       │                 │  │                │
          │ • Traffic Data    │       │ • MediaPipe     │  │ • Scikit-learn │
          │ • Speed Sim       │       │ • Face Mesh     │  │ • ML Predict   │
          │ • City Coords     │       │ • EAR/MAR       │  │ • Risk Score   │
          └───────────────────┘       └─────────────────┘  └────────────────┘
                                                  │
                                        ┌─────────▼─────────┐
                                        │  Decision Agent   │
                                        │                   │
                                        │ • Recommendations │
                                        │ • Actions         │
                                        │ • Safe Speed      │
                                        └───────────────────┘
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Weather API
Edit `modules/data_collection.py` and add your OpenWeatherMap API key:
```python
self.weather_api_key = "your_api_key_here"
```
Get free API key: https://openweathermap.org/api

### 3. Run the Application
```bash
python app.py
```

### 4. Open Dashboard
Navigate to: `http://127.0.0.1:5000/dashboard`

## 📱 Pages

### 🏠 Home (`/`)
- Tesla-style landing page
- Feature showcase
- Animated hero section

### 👁️ Detection (`/detection`)
- Live webcam feed
- Real-time fatigue detection
- Driver status monitoring
- Active alerts panel

### 🎮 Dashboard (`/dashboard`) - Main Feature
- **3D Autopilot Visualization**
  - Animated car model with risk-based glow
  - Moving road lanes
  - Detected vehicles (cyan markers)
  - Pedestrians (orange markers)
  - Traffic lights (red/yellow/green)
- **Real-time Metrics**
  - Speed, Weather, Temperature
  - Traffic level, Alertness, Risk score
- **Interactive Map**
  - City selection (6 Indian cities)
  - Live location marker
- **AI Alert Panel**
  - Animated slide-in alerts
  - Color-coded by severity
- **Voice Assistant**
  - Voice commands support

### 📊 Reports (`/reports`)
- Analytics charts
- Driving statistics
- Performance metrics

## 📁 Project Structure

```
ai_copilot/
│
├── app.py                          # Flask backend with API routes
│
├── modules/                        # Core AI modules (unchanged)
│   ├── data_collection.py         # Weather API, traffic, speed
│   ├── driver_monitoring.py       # MediaPipe fatigue detection
│   ├── risk_analysis.py           # AI risk assessment
│   └── decision_agent.py          # Recommendation engine
│
├── templates/                      # HTML templates
│   ├── base.html                  # Base template with navbar
│   ├── home.html                  # Landing page
│   ├── detection.html             # Driver monitoring page
│   ├── dashboard.html             # 3D autopilot dashboard
│   └── reports.html               # Analytics page
│
├── static/
│   ├── css/
│   │   └── style.css              # Tesla-style CSS
│   │
│   ├── js/
│   │   ├── script.js              # Main JavaScript
│   │   └── autopilot.js           # Three.js 3D visualization
│   │
│   └── models/
│       └── car.glb                # 3D car model (optional)
│
├── requirements.txt                # Python dependencies
├── SETUP_GUIDE.md                 # Detailed setup instructions
├── QUICK_REFERENCE.md             # Quick reference card
└── README.md                      # This file
```

## 🛠️ Technology Stack

### Backend
- **Flask 2.3.3**: Web framework
- **OpenCV 4.8**: Computer vision
- **MediaPipe 0.10.9**: Face mesh detection
- **Scikit-learn 1.3**: ML risk model
- **NumPy & Pandas**: Data processing
- **pyttsx3**: Voice alerts

### Frontend
- **Three.js**: 3D visualization
- **Leaflet.js**: Interactive maps
- **Chart.js**: Analytics charts
- **Web Speech API**: Voice commands
- **Vanilla JavaScript**: UI interactions

### APIs
- **OpenWeatherMap**: Real weather data
- **Browser Geolocation**: Location tracking

## 🎨 Design Features

### Glassmorphism UI
- Frosted glass effect cards
- Backdrop blur filters
- Neon borders (Indigo #4F46E5)
- Smooth animations

### Color Palette
- Background: `#0F172A` (Dark Blue)
- Primary: `#4F46E5` (Indigo)
- Accent: `#22D3EE` (Cyan)
- Success: `#10B981` (Green)
- Warning: `#F59E0B` (Orange)
- Danger: `#EF4444` (Red)

### Animations
- Pulse effects
- Slide-in alerts
- Smooth transitions
- 3D scene animations

## 🎤 Voice Commands

Click the microphone button and say:
- "Start monitoring" - Begin monitoring
- "Stop monitoring" - Stop monitoring
- "Status" - Get system status
- "Help" - List available commands

## 🗺️ Supported Cities

1. Hubli
2. Bangalore
3. Mumbai
4. Delhi
5. Chennai
6. Kolkata

## 📊 API Endpoints

### `GET /api/data?city=<city_name>`
Returns complete driving data including:
- Driving metrics (speed, weather, traffic)
- Driver status (alertness, fatigue)
- Risk analysis (level, score, factors)
- Recommendations

### `GET /api/environment`
Returns simulated environment objects for 3D visualization:
- Vehicles
- Pedestrians
- Traffic lights
- Obstacles

### `GET /video_feed`
MJPEG stream of webcam with face mesh overlay

## 🔧 Configuration

### Detection Thresholds
Edit `modules/driver_monitoring.py`:
```python
self.EAR_THRESHOLD = 0.25        # Eye closure
self.MOUTH_AR_THRESHOLD = 0.6    # Yawn detection
```

### 3D Scene Settings
Edit `static/js/autopilot.js`:
```javascript
camera.position.set(0, 8, 15);   # Camera position
```

## 📱 Browser Support

- ✅ Chrome 90+ (Recommended)
- ✅ Edge 90+
- ⚠️ Firefox 88+ (limited voice support)
- ⚠️ Safari 14+ (limited WebRTC)

## 🚨 Notes

- Webcam access is optional; system works with simulated data
- Weather API requires internet (falls back to simulation)
- All vehicle actions are simulated for safety
- Voice assistant requires Chrome/Edge browser
- 3D visualization requires WebGL support

## 📚 Documentation

- **SETUP_GUIDE.md**: Detailed setup and configuration
- **QUICK_REFERENCE.md**: Quick reference card
- **README.md**: This file

## 🎯 Future Enhancements

- [ ] Real GPS integration
- [ ] User authentication
- [ ] Database for driving history
- [ ] Mobile responsive design
- [ ] Real traffic API integration
- [ ] Night mode
- [ ] PDF report export

## 📄 License

Educational purposes only.

---

**Built with ❤️ for safer driving**
