# 🎥 Video Analysis - Quick Reference

## 🚀 Quick Start (3 Steps)

```bash
# 1. Start app
python app.py

# 2. Open browser
http://127.0.0.1:5000/video-analysis

# 3. Upload video and click "Start Analysis"
```

---

## 📋 Supported Formats

| Format | Extension | Max Size |
|--------|-----------|----------|
| MP4 | .mp4 | 500MB |
| AVI | .avi | 500MB |
| MOV | .mov | 500MB |
| MKV | .mkv | 500MB |

---

## 📊 Analysis Parameters

| Parameter | Range | Alert Threshold |
|-----------|-------|-----------------|
| **Speed** | 40-120 km/h | > 80 km/h |
| **Alertness** | 40-95% | < 60% |
| **Traffic** | 20-90% | > 70% |
| **Risk Score** | 0-100 | > 70 |

---

## 🎨 Risk Levels

| Level | Score | Color | Meaning |
|-------|-------|-------|---------|
| **Low** | 0-40 | 🟢 Green | Safe driving |
| **Medium** | 40-70 | 🟡 Yellow | Caution advised |
| **High** | 70-100 | 🔴 Red | Dangerous |

---

## 🔔 Alert Types

| Alert | Condition | Icon | Message |
|-------|-----------|------|---------|
| **Speed** | > 100 km/h | 🔴 | "Extremely high speed" |
| **Speed** | > 80 km/h | ⚠️ | "Speed too high" |
| **Drowsy** | < 50% | 🔴 | "Pull over immediately" |
| **Drowsy** | < 70% | ⚠️ | "Take a break" |
| **Traffic** | > 70% | ⚠️ | "Heavy traffic ahead" |
| **Risk** | > 70 | 🔴 | "High risk detected" |
| **Safe** | All OK | 🟢 | "Safe driving" |

---

## 🎮 Controls

| Button | Action |
|--------|--------|
| **Choose Video** | Open file browser |
| **▶️ Start Analysis** | Begin video analysis |
| **⏸️ Pause** | Pause analysis |
| **🔄 Reset** | Reset and upload new video |

---

## 📊 Dashboard Sections

| Section | Content |
|---------|---------|
| **Video Player** | Annotated video with overlays |
| **Metrics Panel** | Speed, Alertness, Traffic, Risk |
| **Alerts Panel** | Live alert feed |
| **Risk Timeline** | Real-time risk chart |

---

## 🔄 Upload Methods

### Method 1: Drag and Drop
1. Drag video file
2. Drop on upload zone
3. Wait for upload

### Method 2: File Browser
1. Click "Choose Video"
2. Select video file
3. Click "Open"

---

## 🧪 Quick Test

```bash
# Test module
python test_video_analysis.py

# Expected output:
# ✅ All tests passed
```

---

## 📁 File Structure

```
ai_copilot/
├── modules/
│   └── video_analysis.py      # Analysis engine
├── templates/
│   └── video_analysis.html    # UI page
├── uploads/                    # Uploaded videos
├── app.py                      # Flask routes
└── test_video_analysis.py     # Test suite
```

---

## 🔧 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/video-analysis` | GET | Main page |
| `/api/upload_video` | POST | Upload video |
| `/api/analyze_video/<file>` | GET | Stream analysis |
| `/api/video_frame_analysis/<file>/<frame>` | GET | Get frame data |

---

## 📊 Example Results

### Safe Driving
```
Speed: 65 km/h
Alertness: 85%
Traffic: 45%
Risk: 25 (Low)

Alert: 🟢 Safe driving
```

### Medium Risk
```
Speed: 85 km/h
Alertness: 72%
Traffic: 65%
Risk: 55 (Medium)

Alert: ⚠️ Speed too high
```

### High Risk
```
Speed: 105 km/h
Alertness: 45%
Traffic: 80%
Risk: 85 (High)

Alerts:
🔴 Extremely high speed
🔴 Drowsiness detected
⚠️ Heavy traffic
🔴 High risk detected
```

---

## ✅ Verification

- [ ] Upload page loads
- [ ] Can upload video
- [ ] Video plays
- [ ] Metrics update
- [ ] Alerts appear
- [ ] Chart updates
- [ ] Colors correct

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Upload fails | Check file type/size |
| Video won't play | Check format (MP4 best) |
| No metrics | Wait for analysis to start |
| No alerts | Check video is playing |

---

## 💡 Pro Tips

1. **Best format:** MP4 for compatibility
2. **File size:** Keep under 100MB for faster upload
3. **Duration:** 10-30 seconds ideal for testing
4. **Quality:** 720p or higher recommended
5. **Content:** Clear road view works best

---

## 📚 Documentation

| File | Purpose |
|------|---------|
| `VIDEO_ANALYSIS_GUIDE.md` | Complete guide |
| `VIDEO_ANALYSIS_COMPLETE.md` | Implementation summary |
| `test_video_analysis.py` | Test suite |
| This file | Quick reference |

---

## 🎯 Features

- ✅ Video upload (drag-drop + browse)
- ✅ Frame-by-frame analysis
- ✅ Real-time metrics
- ✅ Dynamic alerts
- ✅ Risk visualization
- ✅ Annotated playback
- ✅ Timeline chart
- ✅ Tesla-style UI

---

**Keep this card handy for quick reference!** 📌
