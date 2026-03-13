# \ud83d\ude80 Quick Start: Drowsiness Detection System

## 1-Minute Setup

### Step 1: Install Dependencies
```bash
pip install opencv-python mediapipe numpy scipy pyttsx3
```

### Step 2: Test Standalone System
```bash
python test_drowsiness_detection.py
```

### Step 3: Run Full Application
```bash
python app.py
```

Then navigate to: `http://127.0.0.1:5000/detection`

## \ud83d\udcf9 What You'll See

### Real-Time Monitoring
- **Face mesh overlay** on your face
- **Eye Aspect Ratio (EAR)** - Shows eye openness
- **Mouth Aspect Ratio (MAR)** - Detects yawning
- **Blinks/min** - Tracks blink frequency
- **Head direction** - Shows where you're looking
- **Alertness %** - Overall alertness score

### Alert Levels

#### \ud83d\udfe2 Level 0: Alert (No Warning)
- Alertness > 75%
- Eyes open
- No yawning
- Head forward

#### \ud83d\udfe1 Level 1: Mild Drowsiness
**Visual**: Orange banner
**Audio**: "Warning! You appear drowsy. Please stay alert and drive safely."
**Triggers**:
- Alertness 60-75%
- Occasional eye closure
- Slight head movement

#### \ud83d\udfe0 Level 2: Moderate Drowsiness
**Visual**: Dark orange banner
**Audio**: "Attention! Drowsiness detected. Consider taking a break soon."
**Triggers**:
- Alertness 40-60%
- Frequent eye closure
- Yawning detected
- Head turning away

#### \ud83d\udd34 Level 3: Severe Drowsiness
**Visual**: Flashing red screen + siren icon
**Audio**: "DANGER! SEVERE DROWSINESS! PULL OVER IMMEDIATELY!" (repeated)
**Triggers**:
- Alertness < 40%
- Eyes closed for extended period
- Multiple yawns
- Head drooping or turned away
- 5+ consecutive drowsy frames

## \ud83c\udfae Controls

### Keyboard
- **Q**: Quit detection
- **ESC**: Exit full screen

### Mouse
- Click video feed to focus

## \u2699\ufe0f Quick Configuration

### Make Detection More Sensitive
Edit `modules/driver_monitoring.py`:
```python
self.EAR_THRESHOLD = 0.25  # Increase from 0.23
self.MOUTH_AR_THRESHOLD = 0.65  # Increase from 0.6
```

### Make Detection Less Sensitive
```python
self.EAR_THRESHOLD = 0.20  # Decrease from 0.23
self.MOUTH_AR_THRESHOLD = 0.55  # Decrease from 0.6
```

### Adjust Alert Frequency
Edit `modules/drowsiness_alert.py`:
```python
self.voice_cooldown = 10  # Increase from 5 seconds
self.siren_cooldown = 5   # Increase from 3 seconds
```

## \ud83d\udc41\ufe0f Best Practices

### For Accurate Detection
1. **Face the camera directly**
2. **Ensure good lighting** (avoid backlighting)
3. **Remove sunglasses**
4. **Keep face centered** in frame
5. **Maintain 1-2 feet distance** from camera

### For Safe Driving
1. **Test system before driving**
2. **Don't rely solely on alerts** - take breaks every 2 hours
3. **Pull over immediately** if Level 3 alert triggers
4. **Adjust sensitivity** based on your needs
5. **Keep camera lens clean**

## \ud83d\udd27 Troubleshooting

### "No face detected"
\u2705 Face camera directly
\u2705 Improve lighting
\u2705 Move closer to camera
\u2705 Remove obstructions (sunglasses, mask)

### Voice alerts not working
\u2705 Check system audio is on
\u2705 Verify pyttsx3 is installed: `pip install pyttsx3`
\u2705 Check console for errors

### False alerts (too sensitive)
\u2705 Increase EAR_THRESHOLD to 0.25
\u2705 Increase MOUTH_AR_THRESHOLD to 0.65
\u2705 Increase voice_cooldown to 10 seconds

### No alerts (not sensitive enough)
\u2705 Decrease EAR_THRESHOLD to 0.20
\u2705 Decrease MOUTH_AR_THRESHOLD to 0.55
\u2705 Decrease EYE_CLOSED_THRESHOLD to 1 frame

## \ud83d\udcca Understanding the Metrics

### EAR (Eye Aspect Ratio)
- **> 0.25**: Eyes wide open
- **0.23-0.25**: Normal
- **< 0.23**: Eyes closing/closed
- **< 0.15**: Eyes fully closed

### MAR (Mouth Aspect Ratio)
- **< 0.5**: Mouth closed
- **0.5-0.6**: Normal
- **> 0.6**: Yawning
- **> 0.8**: Wide yawn

### Alertness Score
- **90-100%**: Fully alert
- **75-90%**: Alert
- **60-75%**: Mild drowsiness
- **40-60%**: Moderate drowsiness
- **< 40%**: Severe drowsiness

### Blink Frequency
- **10-20 blinks/min**: Normal
- **20-25 blinks/min**: Slightly elevated
- **> 25 blinks/min**: Excessive (fatigue indicator)
- **< 10 blinks/min**: Reduced (fatigue indicator)

## \ud83d\udcdd Example Output

```
[Frame 150] Alertness: 85.0% | Eyes: Open | Yawn: No | Head: forward | Alert Level: 0
[Frame 180] Alertness: 72.0% | Eyes: Open | Yawn: YES | Head: forward | Alert Level: 1
\ud83d\udd0a Voice: "Warning! You appear drowsy. Please stay alert and drive safely."

[Frame 210] Alertness: 58.0% | Eyes: CLOSED | Yawn: YES | Head: down | Alert Level: 2
\ud83d\udd0a Voice: "Attention! Drowsiness detected. Consider taking a break soon."

[Frame 240] Alertness: 35.0% | Eyes: CLOSED | Yawn: YES | Head: down | Alert Level: 3
\ud83d\udea8 SIREN: "DANGER! SEVERE DROWSINESS! PULL OVER IMMEDIATELY!"
```

## \ud83d\udcf1 Integration Examples

### Flask API Endpoint
```python
@app.route('/api/check_drowsiness')
def check_drowsiness():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    
    result = driver_monitor.detect_fatigue(frame)
    
    return jsonify({
        'alertness': result['alertness_score'],
        'level': result['alert_info']['level'],
        'eyes_closed': result['eyes_closed'],
        'yawning': result['yawn_detected']
    })
```

### Real-Time Dashboard
```javascript
// Poll for drowsiness status
setInterval(() => {
    fetch('/api/check_drowsiness')
        .then(res => res.json())
        .then(data => {
            updateAlertness(data.alertness);
            if (data.level >= 2) {
                showWarning('Take a break!');
            }
        });
}, 1000);
```

## \u26a0\ufe0f Important Safety Notice

**This system is a safety aid, NOT a replacement for:**
- Adequate rest before driving
- Regular breaks during long trips
- Responsible driving practices
- Professional medical advice for sleep disorders

**Always prioritize:**
- Getting 7-8 hours of sleep before long drives
- Taking breaks every 2 hours
- Pulling over if you feel drowsy
- Seeking medical help for chronic fatigue

---

**\ud83d\ude97 Drive Safe! \ud83d\ude97**
