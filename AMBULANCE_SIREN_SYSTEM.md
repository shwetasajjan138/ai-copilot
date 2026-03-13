# 🚨 Ambulance Siren Alert System

## Overview

The AI Co-Pilot now features an **escalating ambulance siren system** that increases in intensity as driver drowsiness levels rise. The system uses authentic wee-woo ambulance siren sounds with 10 progressive levels.

---

## 🎵 Siren Levels (1-10)

### **Level 1-3: MILD DROWSINESS** 🟡
- **Frequency Range**: 600-1000 Hz
- **Volume**: 30-50%
- **Speed**: Slow wee-woo pattern
- **Color**: Orange
- **Message**: "LOW intensity alert"

### **Level 4-6: MODERATE DROWSINESS** 🟠
- **Frequency Range**: 750-1300 Hz
- **Volume**: 60-75%
- **Speed**: Medium wee-woo pattern
- **Color**: Red
- **Message**: "MEDIUM intensity alert"

### **Level 7-8: HIGH DROWSINESS** 🔴
- **Frequency Range**: 900-1500 Hz
- **Volume**: 80-85%
- **Speed**: Fast wee-woo pattern
- **Color**: Dark Red
- **Message**: "HIGH intensity alert"

### **Level 9-10: CRITICAL/EMERGENCY** 🚨
- **Frequency Range**: 1000-1800 Hz
- **Volume**: 90-100%
- **Speed**: Very fast wee-woo pattern
- **Color**: Very Dark Red
- **Message**: "CRITICAL/EMERGENCY alert"

---

## 🎚️ How Siren Levels Escalate

The siren level is calculated based on:

1. **Drowsiness Level** (0-3):
   - 0 = Alert (No siren)
   - 1 = Mild
   - 2 = Moderate
   - 3 = Severe

2. **Consecutive Drowsy Frames**:
   - More consecutive frames = higher siren level
   - System tracks sustained drowsiness, not momentary lapses

### Escalation Logic:

```
MILD (Level 1):
├─ < 25 frames → Siren Level 1
├─ 25-35 frames → Siren Level 2
└─ > 35 frames → Siren Level 3

MODERATE (Level 2):
├─ < 20 frames → Siren Level 4
├─ 20-30 frames → Siren Level 5
└─ > 30 frames → Siren Level 6

SEVERE (Level 3):
├─ < 25 frames → Siren Level 7
├─ 25-35 frames → Siren Level 8
├─ 35-50 frames → Siren Level 9
└─ > 50 frames → Siren Level 10 (EMERGENCY)
```

---

## 🔊 Siren Sound Design

### Authentic Ambulance Wee-Woo Pattern

The system uses **3 oscillators** to create a realistic ambulance siren:

1. **Main Oscillator** (Sine wave)
   - Creates the primary wee-woo frequency sweep
   - Sweeps from low to high frequency and back

2. **Detuned Oscillator** (Sine wave, +1%)
   - Adds richness and beating effect
   - Creates the characteristic ambulance sound texture

3. **Harmonic Oscillator** (Triangle wave, 1.5x frequency)
   - Adds depth and harmonic content
   - Makes the siren more attention-grabbing

### Volume Envelope
- Smooth fade-in (50ms)
- Sustained volume during wee-woo
- Smooth fade-out (50ms)
- Prevents clicking and harsh transitions

---

## 🎨 Visual Indicator

### Siren Indicator Display

Located at the **top center** of the screen:

```
┌─────────────────────────────────────┐
│  🚨  DROWSINESS ALERT               │
│      Level 7/10 - HIGH              │
└─────────────────────────────────────┘
```

**Features:**
- Pulsing animation (faster at higher levels)
- Color-coded background (orange → red → dark red)
- Rotating siren icon 🚨
- Real-time level display
- Intensity label (LOW/MEDIUM/HIGH/CRITICAL/EMERGENCY)

---

## 🎯 Key Features

### 1. **Progressive Escalation**
- Siren intensity increases gradually
- Gives driver time to respond
- Prevents alarm fatigue

### 2. **Continuous Playback**
- Siren plays continuously while drowsiness detected
- Automatic stop when driver becomes alert
- Smooth transitions between levels

### 3. **Realistic Sound**
- Authentic European ambulance siren
- Wee-woo pattern (low → high → low)
- Multi-oscillator synthesis for richness

### 4. **Smart Detection**
- Requires sustained drowsiness (not momentary)
- Tracks consecutive frames
- Prevents false alarms

### 5. **Visual Feedback**
- Top-screen indicator
- Color-coded severity
- Real-time level updates

---

## 🛠️ Technical Implementation

### Files Modified

1. **drowsiness_alert.py**
   - Added `get_siren_level()` method
   - Returns siren level (0-10) based on drowsiness
   - Included in alert_info response

2. **detection.html**
   - Added ambulance siren audio synthesis
   - Implemented 10-level escalation system
   - Created visual siren indicator
   - Real-time siren control

3. **app.py**
   - Added `alert_info` to API response
   - Includes `siren_level` in driver data

### Audio Synthesis

Uses **Web Audio API** for real-time sound generation:

```javascript
// Create oscillators
const osc1 = audioContext.createOscillator();
const osc2 = audioContext.createOscillator();
const osc3 = audioContext.createOscillator();

// Frequency sweep (wee-woo)
osc1.frequency.exponentialRampToValueAtTime(highFreq, time);
osc1.frequency.exponentialRampToValueAtTime(lowFreq, time + duration);
```

---

## 📊 Siren Parameters Table

| Level | Frequency (Hz) | Volume | Duration (s) | Speed | Intensity |
|-------|---------------|--------|--------------|-------|-----------|
| 1     | 600-800       | 30%    | 0.50         | 0.25  | LOW       |
| 2     | 650-900       | 40%    | 0.45         | 0.225 | LOW       |
| 3     | 700-1000      | 50%    | 0.40         | 0.20  | LOW       |
| 4     | 750-1100      | 60%    | 0.38         | 0.19  | MEDIUM    |
| 5     | 800-1200      | 70%    | 0.35         | 0.175 | MEDIUM    |
| 6     | 850-1300      | 75%    | 0.32         | 0.16  | MEDIUM    |
| 7     | 900-1400      | 80%    | 0.30         | 0.15  | HIGH      |
| 8     | 950-1500      | 85%    | 0.28         | 0.14  | HIGH      |
| 9     | 1000-1600     | 90%    | 0.25         | 0.125 | CRITICAL  |
| 10    | 1100-1800     | 100%   | 0.22         | 0.11  | EMERGENCY |

---

## 🚀 Usage

### Automatic Operation

The siren system operates **automatically**:

1. **Start Monitoring** - Click "Start Monitoring" button
2. **Detection** - System monitors driver drowsiness
3. **Alert** - Siren plays when drowsiness detected
4. **Escalation** - Siren level increases with sustained drowsiness
5. **Stop** - Siren stops when driver becomes alert

### Manual Control

No manual control needed - fully automatic based on drowsiness detection.

---

## 🎮 Browser Compatibility

✅ **Chrome/Edge** - Full support  
✅ **Firefox** - Full support  
✅ **Safari** - Full support (iOS may require user interaction)  
⚠️ **Mobile** - Requires user interaction to start audio

---

## 🔧 Configuration

### Adjust Siren Sensitivity

Edit `drowsiness_alert.py`:

```python
# Mild drowsiness frame thresholds
if self.consecutive_drowsy_frames < 25:  # Adjust this
    return 1

# Moderate drowsiness frame thresholds
if self.consecutive_drowsy_frames < 20:  # Adjust this
    return 4
```

### Adjust Siren Volume

Edit `detection.html`:

```javascript
const sirenParams = [
    { lowFreq: 600, highFreq: 800, duration: 0.5, volume: 0.3 },  // Change volume
    // ...
];
```

---

## 📈 Benefits

1. **Progressive Warning** - Gives driver time to respond
2. **Attention-Grabbing** - Authentic ambulance sound
3. **Clear Severity** - 10 levels indicate urgency
4. **No Alarm Fatigue** - Escalates only with sustained drowsiness
5. **Visual + Audio** - Multi-sensory alert system

---

## 🎯 Safety Features

- **Sustained Detection Required** - Prevents false alarms
- **Automatic Stop** - Stops when driver alert
- **Progressive Escalation** - Avoids sudden loud sounds
- **Visual Indicator** - Shows current level
- **Browser-Based** - No external dependencies

---

## 📝 Notes

- Siren plays through browser audio (Web Audio API)
- No external audio files needed
- Real-time synthesis for low latency
- Automatically adjusts to drowsiness changes
- Works alongside voice alerts

---

## 🆘 Emergency Response

**Level 10 (EMERGENCY)** triggers:
- Maximum volume ambulance siren
- Fastest wee-woo pattern
- Pulsing red visual indicator
- Voice alert: "PULL OVER IMMEDIATELY!"

**Driver should:**
1. Find safe location immediately
2. Pull over safely
3. Take a break
4. Do not continue driving until fully alert

---

**Built for driver safety with realistic, escalating audio alerts! 🚨**
