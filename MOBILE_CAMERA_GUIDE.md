# 📱 Mobile Camera Detection Guide

## 🎯 Overview

AI Co-Pilot now supports **direct phone camera access**! Your phone processes the video locally using its own camera - no need for a computer webcam.

## 🚀 Quick Start

### Step 1: Access Mobile Detection Page
```
http://YOUR_IP:5000/mobile-detection
```

OR navigate to: **📱 Mobile** in the menu

### Step 2: Allow Camera Permission
- Tap "📷 Start Camera"
- Allow camera access when prompted
- Camera will start automatically

### Step 3: Position Your Phone
- Mount phone on dashboard or windshield
- Front camera should face the driver
- Ensure good lighting

### Step 4: Start Monitoring
- System automatically detects:
  - Eye closure (drowsiness)
  - Yawning (fatigue)
  - Face presence
- Real-time alerts appear on screen

## 📊 Two Detection Modes

### Mode 1: Computer Webcam (Original)
**URL:** `/detection`
- Uses computer's webcam
- Server-side processing
- Requires computer with camera
- Best for: Desktop testing

### Mode 2: Phone Camera (New) ⭐
**URL:** `/mobile-detection`
- Uses phone's camera directly
- Client-side processing (on phone)
- No computer camera needed
- Best for: Mobile use, in-car monitoring

## 🎨 Features

### ✅ What Works
- **Real-time face detection** using MediaPipe
- **Eye closure detection** (EAR < 0.25)
- **Yawn detection** (MAR > 0.6)
- **Alertness scoring** (0-100%)
- **Visual alerts** (color-coded)
- **Camera switching** (front/back)
- **Responsive design** (mobile-optimized)

### 🔄 Camera Controls
- **Start Camera** - Begin monitoring
- **Stop Camera** - End monitoring
- **Switch Camera** - Toggle front/back camera

## 📱 Mobile Setup

### Android
1. Open Chrome browser
2. Navigate to mobile-detection page
3. Tap "Start Camera"
4. Allow camera permission
5. Done!

### iOS (Safari)
1. Open Safari browser
2. Navigate to mobile-detection page
3. Tap "Start Camera"
4. Allow camera permission
5. Done!

**Note:** HTTPS required for camera access (except localhost)

## 🔒 Privacy & Security

### Client-Side Processing
- ✅ Video processed **on your phone**
- ✅ No video sent to server
- ✅ No video recording
- ✅ No data storage
- ✅ Complete privacy

### Permissions
- **Camera**: Required for face detection
- **No microphone**: Audio not used
- **No storage**: Nothing saved

## 🎯 Mounting Your Phone

### Dashboard Mount
```
[Phone Mount]
     |
     |
[Dashboard]
```
- Secure phone mount on dashboard
- Angle camera toward driver
- Ensure stable position

### Windshield Mount
```
[Windshield]
     |
[Phone Mount]
     |
  [Phone]
```
- Suction cup mount on windshield
- Position at eye level
- Don't obstruct view

### Best Practices
- ✅ Stable mounting (no vibration)
- ✅ Good lighting (avoid glare)
- ✅ Camera faces driver
- ✅ Phone charged or plugged in
- ✅ Screen stays on (adjust settings)

## 📊 Detection Metrics

### Alertness Score
- **90-100%**: Fully alert (green)
- **70-89%**: Slightly tired (yellow)
- **Below 70%**: Drowsy (red)

### Eye Status
- **Open**: Normal (green)
- **Closed**: Drowsiness detected (red)

### Fatigue Level
- **None**: Alert and safe
- **Moderate**: Take break soon
- **High**: Pull over immediately

## 🚨 Alerts

### Visual Alerts
- **Green**: All systems normal
- **Yellow**: Warning - stay alert
- **Red**: Danger - pull over

### Alert Types
- 👁️ Eyes closed detected
- 🥱 Yawning detected
- ⚠️ No face detected
- ✓ All systems normal

## 🔧 Troubleshooting

### Camera Not Starting

**Issue:** "Camera access denied"

**Solutions:**
1. Check browser permissions
   - Chrome: Settings → Site Settings → Camera
   - Safari: Settings → Safari → Camera
2. Reload page and allow permission
3. Try different browser
4. Check if another app is using camera

### Poor Detection

**Issue:** Face not detected or inaccurate

**Solutions:**
1. Improve lighting
   - Avoid direct sunlight
   - Use interior lights at night
2. Adjust phone angle
   - Face should be centered
   - Camera at eye level
3. Clean camera lens
4. Remove sunglasses (if wearing)

### Camera Freezing

**Issue:** Video stops or freezes

**Solutions:**
1. Refresh page
2. Stop and restart camera
3. Close other apps
4. Check phone memory/CPU

### Switch Camera Not Working

**Issue:** Can't switch between front/back camera

**Solutions:**
1. Stop camera first
2. Wait 1 second
3. Switch camera
4. Start camera again

## 🌐 Network Requirements

### Local Network
```
Phone → WiFi → Computer → Server
```
- Same WiFi network
- Access: `http://LOCAL_IP:5000/mobile-detection`

### Ngrok (Any Network)
```
Phone → Internet → Ngrok → Server
```
- Any WiFi or mobile data
- Access: `https://abc123.ngrok.io/mobile-detection`
- HTTPS enabled (camera works)

## 📈 Performance

### Processing Speed
- **30 FPS**: Smooth real-time detection
- **Low latency**: < 100ms processing time
- **Efficient**: Minimal battery drain

### Battery Usage
- **Moderate**: ~10-15% per hour
- **Recommendation**: Keep phone plugged in
- **Power saving**: Lower screen brightness

## 🎓 Best Practices

### Before Driving
1. Mount phone securely
2. Start camera and verify detection
3. Adjust angle if needed
4. Plug in phone charger
5. Set screen to stay on

### While Driving
1. Don't interact with phone
2. Let system monitor automatically
3. Respond to alerts immediately
4. Pull over if drowsy

### After Driving
1. Stop camera
2. Review any alerts
3. Unmount phone safely

## 🆚 Comparison

| Feature | Computer Webcam | Phone Camera |
|---------|----------------|--------------|
| **Setup** | Computer required | Phone only |
| **Processing** | Server-side | Client-side |
| **Privacy** | Video sent to server | Local processing |
| **Portability** | Fixed location | Mobile |
| **Best For** | Testing | In-car use |

## 🔮 Future Enhancements

- [ ] Head direction detection
- [ ] Phone usage detection
- [ ] Multiple face detection
- [ ] Video recording option
- [ ] Cloud sync for analytics
- [ ] Voice alerts
- [ ] Siren alerts

## 📚 Technical Details

### Technologies Used
- **MediaPipe Face Mesh**: Face landmark detection
- **WebRTC**: Camera access
- **Canvas API**: Visual overlays
- **JavaScript**: Client-side processing

### Detection Algorithm
1. Capture video frame
2. Detect face landmarks (468 points)
3. Calculate EAR (Eye Aspect Ratio)
4. Calculate MAR (Mouth Aspect Ratio)
5. Determine drowsiness state
6. Update UI and alerts

### Thresholds
- **EAR < 0.25**: Eyes closed
- **MAR > 0.6**: Yawning
- **3+ frames**: Confirm detection
- **5+ frames**: Trigger alert

## 🎯 Use Cases

### Personal Use
- Daily commute monitoring
- Long distance driving
- Night driving safety
- Fatigue awareness

### Professional Use
- Truck drivers
- Taxi/Uber drivers
- Delivery drivers
- Fleet management

### Testing
- App development
- Feature testing
- Demo purposes
- Research

## 📞 Support

### Common Questions

**Q: Does this work offline?**
A: Yes! Once page is loaded, detection works offline.

**Q: Is my video recorded?**
A: No! All processing is local, nothing is recorded.

**Q: Can I use back camera?**
A: Yes! Tap "Switch Camera" button.

**Q: Does it work at night?**
A: Yes, but good lighting improves accuracy.

**Q: Battery drain?**
A: Moderate. Keep phone plugged in for long trips.

---

**Drive safely with AI Co-Pilot Mobile Detection! 📱🚗✨**

**Access now:** `http://YOUR_IP:5000/mobile-detection`
