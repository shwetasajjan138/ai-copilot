# 🚗 AI Co-Pilot: Tesla-Style Autopilot Dashboard

An intelligent driving assistant with a futuristic Tesla-style 3D visualization dashboard that monitors driving conditions, detects risky behavior, and provides real-time recommendations.

## ✨ Features

### 🎨 Tesla-Style UI
- **3D Autopilot Visualization** with Three.js
- **🆕 Intelligent Vehicle Behavior** with obstacle detection
- **🆕 Safe Distance Management** - maintains 15m safe distance
- **🆕 Risk-Based Speed Control** - adjusts speed based on conditions
- **🆕 Lane Discipline** - vehicle stays within lane boundaries
- **🆕 Smart Lane Changing** - smoothly changes lanes to avoid obstacles
- **🆕 Dynamic Alerts** - real-time warnings for obstacles and fatigue
- **Glassmorphism Design** with neon effects
- **Real-time 3D Environment** showing vehicles, pedestrians, and traffic lights
- **Animated Road Lanes** with forward movement
- **Risk-based Car Glow** (green/yellow/red)

### 🤖 AI Capabilities
- **Real-time driving parameter monitoring** (speed, weather, traffic)
- **Advanced driver drowsiness detection** with 3-level alert system
- **Eye closure & blink frequency monitoring** using MediaPipe face mesh
- **Yawn detection** through mouth aspect ratio analysis
- **Head direction detection** (left, right, up, down) with distraction alerts
- **Voice assistant alerts** - "Stay alert" warnings for mild drowsiness
- **Loud siren alerts** - "PULL OVER NOW!" for severe drowsiness
- **AI-based risk analysis** with ML model
- **Real-time driving recommendations**
- **Voice assistant** with Web Speech API
- **Live weather integration** with OpenWeatherMap
- **Interactive maps** with Leaflet.js
- **🆕 Real GPS tracking** with browser Geolocation API
- **🆕 Google Maps Traffic API** for real-time traffic data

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
          └───────────────────┘       │ • Head Pose     │  └────────────────┘
                                      └─────────────────┘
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

### 2. Generate PWA Icons
```bash
python generate_icons.py
```

### 3. Configure Firewall (Windows)
```bash
# Right-click and "Run as Administrator"
setup_firewall.bat
```

### 4. Configure API Keys

**Option A: Automated Setup (Recommended)**
```bash
python setup_gps_traffic.py
```

**Option B: Manual Setup**

Edit `modules/data_collection.py`:
```python
self.weather_api_key = "your_openweathermap_key"
```

Edit `modules/gps_tracker.py`:
```python
self.api_key = "your_google_maps_key"
```

**Get API Keys:**
- OpenWeatherMap: https://openweathermap.org/api (FREE)
- Google Maps: https://console.cloud.google.com/ ($200 free/month)

### 5. Run the Application
```bash
python app.py
```

Server displays all access URLs automatically:
- **Local**: `http://localhost:5000`
- **Network**: `http://YOUR_IP:5000`

### 6. Access from Mobile Device

**Option A: Same WiFi Network**
```bash
python generate_qr.py  # Scan QR code
```
OR enter `http://YOUR_IP:5000` in phone browser

**Option B: ANY WiFi Network (Ngrok)**
```bash
# Install ngrok from https://ngrok.com/download
# Configure: ngrok config add-authtoken YOUR_TOKEN
python setup_ngrok.py
```
Access from ANYWHERE using the public URL!

**Option C: Mobile Hotspot**
- Enable hotspot on phone
- Connect computer to hotspot
- Access: `http://192.168.43.1:5000`

### 7. Install as Mobile App

**Android (Chrome):**
- Tap "Install AI Co-Pilot" prompt
- OR Menu → "Install app"

**iOS (Safari):**
- Share → "Add to Home Screen"

**Desktop (Chrome/Edge):**
- Click install icon in address bar

### 8. Open Dashboard
Navigate to: `/dashboard`

**Allow GPS and camera access when prompted!**

## 📱 Pages

### 🏠 Home (`/`)
- Tesla-style landing page
- Feature showcase
- Animated hero section

### 👁️ Detection (`/detection`)
- Live webcam feed
- **Real-time drowsiness detection with 3-level alerts**:
  - **Level 1 (Mild)**: Voice warning - "Stay alert and drive safely"
  - **Level 2 (Moderate)**: Voice warning - "Consider taking a break soon"
  - **Level 3 (Severe)**: LOUD SIREN - "PULL OVER IMMEDIATELY!"
- **🆕 10-Level Escalating Ambulance Siren System**:
  - Authentic wee-woo ambulance sound
  - Progressive escalation (Level 1-10)
  - Increases intensity with sustained drowsiness
  - Visual indicator with color-coded severity
  - Automatic start/stop based on alertness
- Eye closure monitoring (EAR < 0.23)
- Blink frequency tracking (alerts if > 25 blinks/min)
- Yawn detection (MAR > 0.6)
- 🆕 Head direction monitoring (forward, left, right, up, down)
- Real-time alertness score (0-100%)
- Visual alert overlays (color-coded banners)
- Active alerts panel

### 🎮 Dashboard (`/dashboard`) - Main Feature
- **3D Autopilot Visualization**
  - Animated car model with risk-based glow
  - **🆕 Intelligent obstacle detection** - scans for vehicles, pedestrians, traffic lights
  - **🆕 Adaptive speed control** - slows down or stops for obstacles
  - **🆕 Safe distance management** - maintains 15m from vehicles ahead
  - **🆕 Smart lane changing** - smoothly changes lanes to avoid obstacles
  - **🆕 Risk-responsive behavior** - adjusts speed based on risk level
  - **🆕 Alertness monitoring** - reduces speed when driver is fatigued
  - **🆕 Lane discipline** - stays within lane boundaries
  - **🆕 Continuous operation** - no simulation restart on obstacle detection
  - Moving road lanes
  - Detected vehicles (cyan markers)
  - Pedestrians (orange markers)
  - Traffic lights (red/yellow/green)
- **Real-time Metrics**
  - Speed, Weather, Temperature
  - Traffic level, Alertness, Risk score
- **Interactive Map**
  - City selection (17 locations)
  - Live location marker
  - 🆕 Real GPS tracking with accuracy display
- **AI Alert Panel**
  - Animated slide-in alerts
  - Color-coded by severity
- **Voice Assistant**
  - Voice commands support
- **🆕 Real Traffic Data**
  - Google Maps Traffic API integration
  - Live traffic density and delays
  - Automatic fallback to simulation

### 📊 Reports (`/reports`)
- Analytics charts
- Driving statistics
- Performance metrics

### 🗺️ Trip Planner (`/trip-planner`) - NEW!
- **3 Travel Modes**:
  - 👤 Solo: Individual travel planning
  - 👨👩👧👦 Family: Family vacation planning
  - 👥 Group: Multi-vehicle group travel
- **🔒 Location Validation**:
  - Real-time input validation
  - Prevents numbers and special characters
  - Supported cities list with warnings
  - Visual feedback (green/red borders)
- **People Management**:
  - Add/remove travelers
  - Assign driver/passenger roles
  - Age tracking
- **Vehicle Management**:
  - Add/remove vehicles
  - Fuel type selection (Petrol/Diesel/Electric/Hybrid)
  - Seat capacity tracking
- **🆕 Date Suggestion Feature**:
  - Suggests 7 best travel dates
  - Analyzes weather, traffic, holidays
  - Intelligent scoring (60-100 points)
  - Click to select suggested date
- **Intelligent Route Planning**:
  - Distance calculation
  - Duration estimation with breaks
  - Interactive map with route visualization
- **Cost Breakdown**:
  - Fuel cost calculation
  - Toll charges estimation
  - Food & break expenses
  - Total trip cost
- **Safety Recommendations**:
  - Mode-specific safety tips
  - Distance-based warnings
  - Capacity validation
  - Break reminders

## 📁 Project Structure

```
ai_copilot/
│
├── app.py                          # Flask backend with API routes
│
├── modules/                        # Core AI modules
│   ├── data_collection.py         # Weather API, traffic, speed
│   ├── driver_monitoring.py       # MediaPipe fatigue detection
│   ├── drowsiness_alert.py        # Voice & siren alert system
│   ├── risk_analysis.py           # AI risk assessment
│   ├── decision_agent.py          # Recommendation engine
│   ├── trip_planner.py            # Trip planning with 3 modes
│   └── gps_tracker.py             # GPS & Google Maps Traffic API
│
├── templates/                      # HTML templates
│   ├── base.html                  # Base template with PWA support
│   ├── home.html                  # Landing page
│   ├── detection.html             # Driver monitoring page
│   ├── dashboard.html             # 3D autopilot dashboard
│   ├── trip_planner.html          # Trip planner with 3 modes
│   └── reports.html               # Analytics page
│
├── static/
│   ├── css/
│   │   └── style.css              # Tesla-style CSS + PWA styles
│   │
│   ├── js/
│   │   ├── script.js              # Main JavaScript
│   │   └── autopilot.js           # Three.js 3D visualization
│   │
│   ├── icons/                     # 📱 PWA app icons
│   │   ├── icon-72x72.png
│   │   ├── icon-96x96.png
│   │   ├── icon-128x128.png
│   │   ├── icon-144x144.png
│   │   ├── icon-152x152.png
│   │   ├── icon-192x192.png
│   │   ├── icon-384x384.png
│   │   └── icon-512x512.png
│   │
│   ├── manifest.json              # 📱 PWA manifest
│   ├── service-worker.js          # 📱 Service worker
│   │
│   └── models/
│       └── car.glb                # 3D car model (optional)
│
├── requirements.txt                # Python dependencies
├── generate_icons.py               # 📱 PWA icon generator
├── generate_qr.py                  # 📱 QR code generator
├── network_test.py                 # 📱 Network diagnostics
├── setup_firewall.bat              # 📱 Windows firewall setup
├── setup_ngrok.py                  # 🌍 Ngrok public access setup
├── test_drowsiness_detection.py    # Standalone drowsiness test
├── setup_gps_traffic.py            # API key setup script
├── DROWSINESS_DETECTION.md         # Drowsiness system docs
├── GPS_TRAFFIC_INTEGRATION.md      # GPS & Traffic API docs
├── PWA_SETUP_GUIDE.md              # 📱 PWA setup guide
├── PWA_QUICK_REFERENCE.md          # 📱 PWA quick reference
├── NETWORK_CONNECTION_GUIDE.md     # 📱 Network troubleshooting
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

## 🗺️ Supported Locations

**Karnataka Districts (12):**
1. Bengaluru
2. Mysuru
3. Hubballi
4. Dharwad
5. Belagavi
6. Kalaburagi
7. Ballari
8. Shivamogga
9. Mangaluru
10. Tumakuru
11. Bidar
12. Vijayapura

**Major Indian Cities (5):**
1. Hyderabad
2. Mumbai
3. Delhi
4. Chennai
5. Pune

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

### 🆕 `POST /api/gps/location`
Update GPS location from browser geolocation

### 🆕 `GET /api/traffic/route`
Get traffic info and multiple route options between two points

### 🆕 `POST /api/plan_trip`
Plan a trip with 3 modes (Solo/Family/Group):
- Route calculation with distance and duration
- Cost breakdown (fuel, toll, food)
- Safety recommendations
- Interactive map visualization

### 🆕 `POST /api/suggest_dates`
Suggest 7 best travel dates based on selected date:
- Analyzes weather, traffic, holidays, fuel prices
- Scores each date (60-100 points)
- Returns formatted suggestions with factors

### `GET /video_feed`
MJPEG stream of webcam with face mesh overlay

## 🔧 Configuration

### Detection Thresholds
Edit `modules/driver_monitoring.py`:
```python
self.EAR_THRESHOLD = 0.25         # Eye closure
self.MOUTH_AR_THRESHOLD = 0.6     # Yawn detection
self.HEAD_YAW_THRESHOLD = 0.15    # Left/right head turn
self.HEAD_PITCH_THRESHOLD = 0.12  # Up/down head turn
```

### 3D Scene Settings
Edit `static/js/autopilot.js`:
```javascript
camera.position.set(0, 8, 15);   # Camera position
```

## 📱 Browser Support

### Desktop
- ✅ Chrome 90+ (Recommended)
- ✅ Edge 90+
- ⚠️ Firefox 88+ (limited voice support)
- ⚠️ Safari 14+ (limited WebRTC)

### Mobile
- ✅ Chrome Android 90+
- ✅ Safari iOS 14+
- ✅ Samsung Internet 14+
- ✅ Edge Mobile 90+

### PWA Support
- ✅ Android: Full PWA support
- ✅ iOS: Add to Home Screen
- ✅ Windows: Install as app
- ✅ macOS: Install as app
- ✅ Linux: Install as app

## 🚨 Notes

- Webcam access is optional; system works with simulated data
- **Drowsiness detection requires webcam for real-time monitoring**
- **Voice alerts require pyttsx3 and system audio**
- **Siren alerts trigger automatically for severe drowsiness**
- **🆕 10-Level Ambulance Siren System**:
  - Level 1-3: Mild drowsiness (soft wee-woo)
  - Level 4-6: Moderate drowsiness (medium wee-woo)
  - Level 7-8: High drowsiness (loud wee-woo)
  - Level 9-10: Critical/Emergency (maximum wee-woo)
  - Authentic ambulance sound with 3-oscillator synthesis
  - Progressive escalation based on sustained drowsiness
  - Visual indicator at top of screen
- Weather API requires internet (falls back to simulation)
- 🆕 GPS tracking requires HTTPS in production (HTTP works on localhost)
- 🆕 Google Maps API has free tier ($200/month credit)
- All vehicle actions are simulated for safety
- Voice assistant requires Chrome/Edge browser
- 3D visualization requires WebGL support

## 📚 Documentation

### Core Features
- **FINAL_SUMMARY.md**: Complete implementation overview
- **DROWSINESS_DETECTION.md**: Complete drowsiness detection guide
- **DROWSINESS_QUICKSTART.md**: Quick start guide
- **ENHANCED_FEATURES.md**: Enhancement details and improvements
- **VISUAL_GUIDE.md**: Visual display guide
- **QUICK_REFERENCE_CARD.md**: Quick reference card
- **AMBULANCE_SIREN_SYSTEM.md**: Complete ambulance siren documentation
- **SIREN_QUICK_REFERENCE.md**: Siren system quick reference
- **IMPLEMENTATION_SUMMARY.md**: Siren implementation summary
- **GPS_TRAFFIC_INTEGRATION.md**: GPS tracking & traffic API guide
- **TRIP_PLANNER_GUIDE.md**: 🗺️ Trip planner complete guide
- **DATE_SUGGESTION_GUIDE.md**: 📅 Date suggestion feature guide
- **DATE_SUGGESTION_VISUAL_GUIDE.md**: 🎨 Date suggestion UI visual guide
- **LOCATION_VALIDATION_GUIDE.md**: 🔒 Location validation implementation
- **AUTOPILOT_SIMULATION_GUIDE.md**: 🚗 Intelligent autopilot system guide
- **AUTOPILOT_QUICK_REFERENCE.md**: ⚡ Autopilot quick reference
- **LANE_CHANGE_GUIDE.md**: 🔄 Lane changing system complete guide
- **LANE_CHANGE_QUICK_REFERENCE.md**: 🔄 Lane changing quick reference
- **LANE_CHANGE_TROUBLESHOOTING.md**: 🔧 Lane changing troubleshooting
- **LANE_CHANGE_RELIABILITY_IMPROVEMENTS.md**: ✅ Reliability improvements

### PWA & Mobile App
- **PWA_SETUP_GUIDE.md**: 📱 Complete PWA setup and deployment
- **PWA_QUICK_REFERENCE.md**: 📱 Quick installation reference
- **NETWORK_CONNECTION_GUIDE.md**: 📱 Network troubleshooting
- **UNIVERSAL_WIFI_GUIDE.md**: 🌍 Access from ANY WiFi network

### Setup & Configuration
- **SETUP_GUIDE.md**: Detailed setup and configuration
- **QUICK_REFERENCE.md**: Quick reference card
- **README.md**: This file

## 🎯 Future Enhancements

- [x] Real GPS integration ✅
- [x] Real traffic API integration ✅
- [x] Head direction detection ✅
- [x] Advanced drowsiness detection with voice & siren alerts ✅
- [x] 10-Level escalating ambulance siren system ✅
- [x] Progressive Web App (PWA) ✅
- [x] Mobile app installation ✅
- [x] Offline support ✅
- [x] Phone detection ✅
- [x] Camera blocked detection ✅
- [x] Driver-only detection (ignore passengers) ✅
- [x] Blink filtering (allow normal blinking) ✅
- [x] Trip planner with 3 modes (Solo/Family/Group) ✅
- [x] Date suggestion feature with intelligent scoring ✅
- [ ] User authentication
- [ ] Database for driving history
- [ ] Night mode
- [ ] PDF report export
- [ ] SMS/Email alerts for fleet management
- [ ] Driver behavior analytics dashboard

## 📄 License

Educational purposes only.

---

**Built with ❤️ for safer driving**
