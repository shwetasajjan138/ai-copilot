# Tesla-Style AI Co-Pilot Dashboard - Setup Guide

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure OpenWeatherMap API

Edit `modules/data_collection.py` and replace `YOUR_API_KEY` with your actual API key:

```python
self.weather_api_key = "your_actual_api_key_here"
```

Get a free API key at: https://openweathermap.org/api

### 3. Run the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000`

## 📁 Project Structure

```
ai_copilot/
│
├── app.py                          # Flask backend
│
├── modules/                        # Core AI modules (unchanged)
│   ├── data_collection.py         # Real-time data collection
│   ├── driver_monitoring.py       # MediaPipe fatigue detection
│   ├── risk_analysis.py           # AI risk assessment
│   └── decision_agent.py          # Recommendation engine
│
├── templates/                      # HTML templates
│   ├── base.html                  # Base template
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
└── requirements.txt
```

## 🎨 Features

### 1. Home Page (`/`)
- Tesla-style hero section
- Feature cards with glassmorphism
- Animated pulse effects
- Statistics display

### 2. Detection Page (`/detection`)
- Live webcam feed with MediaPipe face mesh
- Real-time fatigue detection
- Eye closure and yawn detection
- Driver status monitoring
- Active alerts panel
- AI recommendations

### 3. Dashboard Page (`/dashboard`)
- **3D Autopilot Visualization**
  - Three.js 3D scene
  - Animated car model
  - Road lanes with movement
  - Detected vehicles (cyan markers)
  - Pedestrians (orange markers)
  - Traffic lights (red/yellow/green)
  - Risk-based car glow (green/yellow/red)

- **Real-time Metrics**
  - Speed display
  - Weather conditions
  - Temperature
  - Traffic level
  - Driver alertness
  - Risk score

- **Interactive Map**
  - Leaflet.js integration
  - City selection (6 Indian cities)
  - Live location marker
  - Traffic information

- **AI Alert Panel**
  - Animated slide-in alerts
  - Color-coded by severity
  - Real-time recommendations

- **Voice Assistant**
  - Web Speech API integration
  - Voice commands:
    - "Start monitoring"
    - "Stop monitoring"
    - "Status"
    - "Help"

### 4. Reports Page (`/reports`)
- Driving score trend chart
- Risk distribution (doughnut chart)
- Speed analysis (bar chart)
- Alertness monitoring (line chart)
- Summary statistics

## 🎮 Usage

### Starting Monitoring

1. Navigate to `/dashboard`
2. Select your city from dropdown
3. System automatically starts monitoring
4. View real-time 3D visualization
5. Monitor alerts and recommendations

### Voice Commands

Click the microphone button (bottom-right) and say:
- "Start monitoring" - Begin monitoring
- "Status" - Get system status
- "Help" - List available commands

### Camera Detection

1. Go to `/detection`
2. Click "Start Monitoring"
3. Allow camera access
4. System detects:
   - Eye closure (EAR < 0.25)
   - Yawning (MAR > 0.6)
   - Fatigue levels
   - Alertness score

## 🔧 API Endpoints

### GET `/api/data?city=<city_name>`
Returns complete driving data:
```json
{
  "driving": {
    "speed": 85.3,
    "weather": "Clear",
    "temperature": 28.5,
    "traffic": 45.2,
    "traffic_level": "Moderate",
    "road_type": "Highway",
    "coordinates": [15.3647, 75.1240]
  },
  "driver": {
    "alertness": 92.5,
    "fatigue_detected": false,
    "eyes_closed": false,
    "yawn_detected": false
  },
  "risk": {
    "level": 0,
    "score": 15.3,
    "factors": []
  },
  "recommendations": ["✓ Driving conditions are good"],
  "suggested_speed": 85.3,
  "suggested_mode": "Normal Mode"
}
```

### GET `/api/environment`
Returns simulated environment objects for 3D visualization:
```json
{
  "vehicles": [...],
  "pedestrians": [...],
  "traffic_lights": [...],
  "obstacles": []
}
```

### GET `/video_feed`
Returns MJPEG stream of webcam with face mesh overlay

## 🎨 Customization

### Colors (CSS Variables)
Edit `static/css/style.css`:
```css
:root {
    --bg-primary: #0F172A;      /* Dark blue background */
    --primary: #4F46E5;         /* Indigo primary */
    --accent: #22D3EE;          /* Cyan accent */
    --success: #10B981;         /* Green success */
    --warning: #F59E0B;         /* Orange warning */
    --danger: #EF4444;          /* Red danger */
}
```

### 3D Scene Settings
Edit `static/js/autopilot.js`:
```javascript
camera.position.set(0, 8, 15);  // Camera position
scene.fog = new THREE.Fog(0x0a0e1a, 50, 200);  // Fog settings
```

### Detection Thresholds
Edit `modules/driver_monitoring.py`:
```python
self.EAR_THRESHOLD = 0.25        # Eye closure threshold
self.MOUTH_AR_THRESHOLD = 0.6    # Yawn threshold
self.EYE_CLOSED_THRESHOLD = 7    # Frames before alert
self.YAWN_THRESHOLD = 15         # Frames before alert
```

## 🚨 Troubleshooting

### Camera not working
- Check browser permissions
- Ensure no other app is using camera
- Try different browser (Chrome recommended)

### 3D scene not loading
- Check browser console for errors
- Ensure Three.js CDN is accessible
- Try clearing browser cache

### Voice assistant not working
- Only works in Chrome/Edge (WebKit Speech API)
- Check microphone permissions
- Ensure HTTPS or localhost

### Weather data not loading
- Verify API key is correct
- Check internet connection
- System falls back to simulation if API fails

## 📊 Performance Tips

1. **Reduce 3D objects**: Lower vehicle count in `/api/environment`
2. **Adjust update interval**: Change `setInterval` timing in dashboard.html
3. **Disable shadows**: Set `renderer.shadowMap.enabled = false`
4. **Lower camera quality**: Reduce MediaPipe detection confidence

## 🔐 Security Notes

- Never commit API keys to version control
- Use environment variables for production
- Implement user authentication for production
- Sanitize all user inputs
- Use HTTPS in production

## 📱 Browser Compatibility

- ✅ Chrome 90+ (Recommended)
- ✅ Edge 90+
- ✅ Firefox 88+ (limited voice support)
- ⚠️ Safari 14+ (limited WebRTC support)

## 🎯 Future Enhancements

- [ ] Add real GPS integration
- [ ] Implement user authentication
- [ ] Store driving history in database
- [ ] Add mobile responsive design
- [ ] Integrate real traffic APIs
- [ ] Add night mode
- [ ] Export reports as PDF
- [ ] Multi-language support

## 📄 License

This project is for educational purposes.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

---

**Enjoy your Tesla-style AI Co-Pilot! 🚗✨**
