# 🚗 Tesla-Style AI Co-Pilot - Quick Reference

## 🎯 Pages Overview

| Page | URL | Purpose |
|------|-----|---------|
| Home | `/` | Landing page with features |
| Detection | `/detection` | Live camera monitoring |
| Dashboard | `/dashboard` | 3D autopilot visualization |
| Reports | `/reports` | Analytics and statistics |

## 🎨 Visual Features

### 3D Autopilot Dashboard
- **Car Model**: Blue Tesla-style vehicle with glow effect
- **Road**: Animated lanes moving forward
- **Vehicles**: Cyan glowing markers
- **Pedestrians**: Orange warning markers
- **Traffic Lights**: Red/Yellow/Green signals
- **Risk Glow**: Car changes color based on risk
  - 🟢 Green = Safe
  - 🟡 Yellow = Medium Risk
  - 🔴 Red = High Risk

### Glassmorphism Design
- Frosted glass cards
- Backdrop blur effects
- Neon borders (Indigo #4F46E5)
- Smooth animations
- Dark theme (#0F172A background)

## 📊 Real-time Metrics

| Metric | Source | Update Rate |
|--------|--------|-------------|
| Speed | Simulated | 2 seconds |
| Weather | OpenWeatherMap API | 10 minutes (cached) |
| Temperature | OpenWeatherMap API | 10 minutes (cached) |
| Traffic | Time-based estimation | 2 seconds |
| Alertness | MediaPipe face mesh | Real-time |
| Risk Score | AI model | 2 seconds |

## 🎤 Voice Commands

| Command | Action |
|---------|--------|
| "Start monitoring" | Begin monitoring |
| "Stop monitoring" | Stop monitoring |
| "Status" | Get system status |
| "Help" | List commands |

## 👁️ Driver Monitoring

### Detection Methods
- **Eye Closure**: EAR (Eye Aspect Ratio) < 0.25
- **Yawning**: MAR (Mouth Aspect Ratio) > 0.6
- **Fatigue**: Consecutive frames threshold
- **Alertness**: 0-100 score

### Alerts
- 🔴 **Critical**: Driver drowsy, eyes closed
- 🟡 **Warning**: Low alertness, yawning
- 🔵 **Info**: Recommendations, tips

## 🗺️ Supported Cities

1. Hubli (15.3647°N, 75.1240°E)
2. Bangalore (12.9716°N, 77.5946°E)
3. Mumbai (19.0760°N, 72.8777°E)
4. Delhi (28.7041°N, 77.1025°E)
5. Chennai (13.0827°N, 80.2707°E)
6. Kolkata (22.5726°N, 88.3639°E)

## 🚦 Traffic Levels

| Time | Level | Density |
|------|-------|---------|
| 8-10 AM | High | 70-100% |
| 5-7 PM | High | 70-100% |
| 10 PM-5 AM | Low | 0-30% |
| Other | Moderate | 30-70% |

## ⚠️ Risk Levels

### Level 0 - Low Risk (Green)
- Normal driving conditions
- Good weather
- Alert driver
- Moderate traffic

### Level 1 - Medium Risk (Yellow)
- Speed 80-100 km/h
- Moderate weather
- Alertness 50-70%
- Heavy traffic

### Level 2 - High Risk (Red)
- Speed > 120 km/h
- Poor weather (Rain/Fog/Snow)
- Driver fatigue detected
- Alertness < 50%

## 🎮 Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Space | Toggle voice assistant |
| Esc | Close modals |
| F11 | Fullscreen |

## 🔧 Configuration Files

| File | Purpose |
|------|---------|
| `modules/data_collection.py` | Weather API key |
| `static/css/style.css` | Colors and theme |
| `static/js/autopilot.js` | 3D scene settings |
| `modules/driver_monitoring.py` | Detection thresholds |

## 📡 API Response Times

- `/api/data`: ~100-200ms
- `/api/environment`: ~50ms
- `/video_feed`: Real-time stream
- Weather API: ~500ms (cached)

## 🎨 Color Palette

```css
Background:  #0F172A (Dark Blue)
Primary:     #4F46E5 (Indigo)
Accent:      #22D3EE (Cyan)
Success:     #10B981 (Green)
Warning:     #F59E0B (Orange)
Danger:      #EF4444 (Red)
Text:        #F1F5F9 (Light Gray)
Secondary:   #94A3B8 (Gray)
```

## 🚀 Performance Benchmarks

- **3D FPS**: 60 FPS (target)
- **Detection Latency**: < 50ms
- **API Response**: < 200ms
- **Page Load**: < 2 seconds
- **Memory Usage**: ~150MB

## 📱 Browser Support

| Browser | Support | Notes |
|---------|---------|-------|
| Chrome | ✅ Full | Recommended |
| Edge | ✅ Full | Chromium-based |
| Firefox | ⚠️ Partial | No voice API |
| Safari | ⚠️ Partial | Limited WebRTC |

## 🔐 Security Checklist

- [ ] Replace API key placeholder
- [ ] Enable HTTPS in production
- [ ] Add user authentication
- [ ] Sanitize inputs
- [ ] Rate limit APIs
- [ ] Secure camera access

## 🐛 Common Issues

| Issue | Solution |
|-------|----------|
| Camera not working | Check permissions |
| 3D scene blank | Check Three.js CDN |
| Voice not working | Use Chrome/Edge |
| Weather not loading | Check API key |
| High CPU usage | Reduce 3D objects |

## 📞 Quick Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

# Access dashboard
http://127.0.0.1:5000/dashboard

# View logs
# Check terminal output
```

## 🎯 Key Modules

| Module | Function |
|--------|----------|
| `DataCollector` | Weather, traffic, speed |
| `DriverMonitor` | Face mesh, fatigue |
| `RiskAnalyzer` | AI risk assessment |
| `DecisionAgent` | Recommendations |

## 📊 Data Flow

```
Camera → MediaPipe → Driver Monitor → Risk Analyzer
                                            ↓
Weather API → Data Collector ──────────────┘
                                            ↓
                                    Decision Agent
                                            ↓
                                    Flask API → Dashboard
```

---

**Quick Start**: `python app.py` → Open `http://127.0.0.1:5000/dashboard` 🚀
