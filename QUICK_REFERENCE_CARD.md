# 🎴 Quick Reference Card - Drowsiness Detection System

## 🚀 Quick Start
```bash
# Test the system
python test_drowsiness_detection.py

# Run full app
python app.py
# Then: http://127.0.0.1:5000/detection
```

## 📊 Metrics at a Glance

| Metric | Normal | Warning | Critical |
|--------|--------|---------|----------|
| **EAR** | 0.25-0.35 | 0.20-0.25 | < 0.20 |
| **MAR** | 0.30-0.50 | 0.50-0.60 | > 0.60 |
| **Blinks/min** | 10-25 | 25-30 or <8 | >30 or <5 |
| **Alertness** | 75-100% | 50-75% | < 50% |

## 🚦 Alert Levels

| Level | Color | Trigger | Action |
|-------|-------|---------|--------|
| **0 - Alert** | 🟢 Green | Score 0-1 | Continue driving |
| **1 - Mild** | 🟠 Orange | Score 2-3 | Voice: "Stay alert" |
| **2 - Moderate** | 🟠 Dark Orange | Score 4-5 | Voice: "Take break" |
| **3 - Severe** | 🔴 Red | Score 6+ | SIREN: "Pull over!" |

## 🎯 Scoring System

```
Eyes Closed:        +4 points
EAR < 0.20:         +3 points
EAR < 0.23:         +2 points
Yawning:            +3 points
MAR > 0.7:          +2 points
MAR > 0.6:          +1 point
Alertness < 30%:    +4 points
Alertness < 50%:    +3 points
Alertness < 65%:    +2 points
Alertness < 80%:    +1 point
Head Turned:        +2 points
Excessive Blinks:   +2 points
Low Blinks:         +2 points
```

## 🎨 Display Elements

### Top Banner
- Alert level message
- Color-coded (orange/red)
- Flashing for severe

### Top Right Panel
```
DRIVER STATUS
├─ Alertness: XX% [bar]
├─ Eyes: OPEN/CLOSED (EAR)
├─ Yawning: YES/NO (MAR)
├─ Blinks/min: XX
├─ Head: FORWARD/LEFT/RIGHT/UP/DOWN
├─ Status: ALERT/MILD/MODERATE/SEVERE
└─ Drowsy Frames: XX
```

### Bottom Left
```
EAR: 0.XXX
MAR: 0.XXX
Blinks: XX
Head: direction
```

### Top Left
```
FPS: XX.X
```

## ⚙️ Configuration Quick Edit

### More Sensitive
```python
# modules/driver_monitoring.py
EAR_THRESHOLD = 0.25
MOUTH_AR_THRESHOLD = 0.65
EYE_CLOSED_THRESHOLD = 2
```

### Less Sensitive
```python
# modules/driver_monitoring.py
EAR_THRESHOLD = 0.20
MOUTH_AR_THRESHOLD = 0.55
EYE_CLOSED_THRESHOLD = 4
```

### Alert Frequency
```python
# modules/drowsiness_alert.py
voice_cooldown = 5  # seconds
siren_cooldown = 3  # seconds
```

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| No face detected | Face camera, improve lighting |
| False alerts | Increase EAR_THRESHOLD to 0.25 |
| Missed drowsiness | Decrease EAR_THRESHOLD to 0.20 |
| No voice | Check pyttsx3, system audio |
| Low FPS | Close other apps, reduce resolution |

## 📈 Performance Targets

- **FPS**: 30
- **Latency**: < 100ms
- **Accuracy**: 92%+
- **CPU**: 15-25%
- **RAM**: ~200MB

## 🎯 Best Practices

✅ Face camera directly
✅ Good lighting on face
✅ Remove sunglasses
✅ 1-2 feet from camera
✅ Test before driving
✅ Take breaks every 2 hours

## 📱 Keyboard Shortcuts

- **Q**: Quit detection
- **ESC**: Exit full screen

## 📚 Documentation Files

1. `FINAL_SUMMARY.md` - Complete overview
2. `DROWSINESS_DETECTION.md` - Technical guide
3. `DROWSINESS_QUICKSTART.md` - Quick start
4. `ENHANCED_FEATURES.md` - Enhancement details
5. `VISUAL_GUIDE.md` - Display guide

## 🆘 Emergency

**If Level 3 (Severe) alert triggers:**
1. ⚠️ PULL OVER IMMEDIATELY
2. 🛑 Stop the vehicle safely
3. 😴 Rest for 15-20 minutes
4. ☕ Get caffeine if available
5. 🚶 Walk around to wake up
6. 🏨 Consider finding accommodation

## 📞 Support

Check documentation:
- `FINAL_SUMMARY.md` for overview
- `DROWSINESS_DETECTION.md` for technical details
- Console logs for errors

---

**Keep this card handy while using the system!** 🎴
