# 🚀 Getting Started - Tesla-Style AI Co-Pilot Dashboard

## 📋 Prerequisites

- Python 3.8 or higher
- Webcam (optional, for driver monitoring)
- Internet connection (for weather API)
- Modern web browser (Chrome/Edge recommended)

## ⚡ Quick Start (3 Steps)

### Step 1: Install Dependencies

Open terminal in project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- OpenCV (computer vision)
- MediaPipe (face detection)
- NumPy, Pandas (data processing)
- Scikit-learn (ML model)
- pyttsx3 (voice alerts)
- And more...

### Step 2: Configure Weather API (Optional)

1. Get a free API key from OpenWeatherMap:
   - Visit: https://openweathermap.org/api
   - Sign up for free account
   - Copy your API key

2. Edit `modules/data_collection.py`:
   - Find line: `self.weather_api_key = "YOUR_API_KEY"`
   - Replace with: `self.weather_api_key = "your_actual_key_here"`

**Note**: If you skip this step, the system will use simulated weather data.

### Step 3: Run the Application

**Option A: Using Batch File (Windows)**
```bash
start_dashboard.bat
```

**Option B: Using Python Command**
```bash
python app.py
```

**Option C: Direct Command**
```bash
flask run
```

## 🌐 Access the Dashboard

Once the server starts, open your browser and navigate to:

### Main Dashboard (3D Autopilot)
```
http://127.0.0.1:5000/dashboard
```

### Other Pages
- Home: `http://127.0.0.1:5000/`
- Detection: `http://127.0.0.1:5000/detection`
- Reports: `http://127.0.0.1:5000/reports`

## 🎮 Using the Dashboard

### Dashboard Page

1. **Select Your City**
   - Use dropdown in top-right
   - Choose from 6 Indian cities
   - Map and weather update automatically

2. **View 3D Visualization**
   - Watch the animated car
   - See detected vehicles (cyan markers)
   - Observe pedestrians (orange markers)
   - Notice traffic lights
   - Car glows based on risk level

3. **Monitor Metrics**
   - Speed (km/h)
   - Weather conditions
   - Temperature (°C)
   - Traffic level
   - Driver alertness (%)
   - Risk score

4. **Check AI Alerts**
   - Scroll down to alerts panel
   - View real-time recommendations
   - Color-coded by severity

5. **Use Voice Assistant**
   - Click microphone button (bottom-right)
   - Say commands:
     - "Start monitoring"
     - "Status"
     - "Help"

### Detection Page

1. **Start Monitoring**
   - Click "Start Monitoring" button
   - Allow camera access when prompted
   - System begins analyzing your face

2. **View Status**
   - Check driver status indicator
   - Monitor alertness percentage
   - View eye and fatigue status

3. **Receive Alerts**
   - System detects eye closure
   - Yawn detection
   - Fatigue warnings
   - Voice alerts (if enabled)

### Reports Page

1. **View Analytics**
   - Driving score trend
   - Risk distribution
   - Speed analysis
   - Alertness monitoring

2. **Check Statistics**
   - Total driving score
   - Total kilometers
   - Drive time
   - Safe trip percentage

## 🎨 Customization

### Change Colors

Edit `static/css/style.css`:

```css
:root {
    --primary: #4F46E5;    /* Change primary color */
    --accent: #22D3EE;     /* Change accent color */
}
```

### Adjust Detection Sensitivity

Edit `modules/driver_monitoring.py`:

```python
self.EAR_THRESHOLD = 0.25        # Lower = more sensitive
self.MOUTH_AR_THRESHOLD = 0.6    # Higher = less sensitive
```

### Modify Update Interval

Edit `templates/dashboard.html`:

```javascript
setInterval(updateDashboard, 2000);  // Change 2000 to desired milliseconds
```

## 🔧 Troubleshooting

### Issue: Camera Not Working

**Solution:**
1. Check browser permissions
2. Close other apps using camera
3. Try different browser (Chrome recommended)
4. Restart browser

### Issue: 3D Scene Not Loading

**Solution:**
1. Check browser console (F12)
2. Ensure WebGL is enabled
3. Update graphics drivers
4. Try different browser
5. Clear browser cache

### Issue: Voice Assistant Not Working

**Solution:**
1. Use Chrome or Edge browser
2. Check microphone permissions
3. Ensure HTTPS or localhost
4. Test microphone in other apps

### Issue: Weather Data Not Loading

**Solution:**
1. Check API key is correct
2. Verify internet connection
3. Check API quota (free tier limits)
4. System will fallback to simulation

### Issue: High CPU Usage

**Solution:**
1. Close other browser tabs
2. Reduce 3D object count
3. Increase update interval
4. Disable shadows in autopilot.js

### Issue: Port Already in Use

**Solution:**
```bash
# Kill process on port 5000
netstat -ano | findstr :5000
taskkill /PID <process_id> /F

# Or use different port
flask run --port 5001
```

## 📊 Understanding the Data

### Risk Levels

| Level | Color | Score | Meaning |
|-------|-------|-------|---------|
| 0 | Green | 0-30 | Safe driving conditions |
| 1 | Yellow | 30-60 | Medium risk, caution advised |
| 2 | Red | 60-100 | High risk, immediate action needed |

### Alertness Score

| Score | Status | Action |
|-------|--------|--------|
| 80-100 | Alert | Continue driving |
| 60-79 | Tired | Take break soon |
| 40-59 | Drowsy | Pull over soon |
| 0-39 | Critical | Stop immediately |

### Traffic Levels

| Level | Time | Density |
|-------|------|---------|
| High | 8-10 AM, 5-7 PM | 70-100% |
| Moderate | Regular hours | 30-70% |
| Low | 10 PM-5 AM | 0-30% |

## 🎯 Best Practices

### For Accurate Detection

1. **Good Lighting**: Ensure face is well-lit
2. **Camera Position**: Face camera directly
3. **Stable Position**: Minimize head movement
4. **Clean Lens**: Keep camera lens clean

### For Best Performance

1. **Close Unused Tabs**: Free up browser resources
2. **Update Browser**: Use latest version
3. **Good Internet**: For weather API
4. **Modern Hardware**: GPU helps with 3D rendering

### For Safety

1. **Never Use While Driving**: This is a demonstration system
2. **Simulated Data**: All vehicle actions are simulated
3. **Educational Purpose**: Not for real-world driving decisions

## 📱 Keyboard Shortcuts

| Key | Action |
|-----|--------|
| F11 | Toggle fullscreen |
| Esc | Close modals |
| Ctrl+C | Stop server (in terminal) |

## 🔐 Privacy & Security

### Data Collection
- Camera feed processed locally
- No data sent to external servers (except weather API)
- No personal data stored

### API Keys
- Keep API keys private
- Don't commit to version control
- Use environment variables in production

### Camera Access
- Only used for face detection
- No recording or storage
- Can be disabled

## 📚 Additional Resources

### Documentation
- **README.md**: Project overview
- **SETUP_GUIDE.md**: Detailed setup
- **QUICK_REFERENCE.md**: Quick reference
- **PROJECT_SUMMARY.md**: Complete summary

### External Links
- OpenWeatherMap API: https://openweathermap.org/api
- Three.js Docs: https://threejs.org/docs/
- MediaPipe: https://google.github.io/mediapipe/
- Flask Docs: https://flask.palletsprojects.com/

## 🎓 Learning Path

### Beginner
1. Run the application
2. Explore all pages
3. Try voice commands
4. Change city selection

### Intermediate
1. Modify colors in CSS
2. Adjust detection thresholds
3. Add new cities
4. Customize 3D scene

### Advanced
1. Add new features
2. Integrate real APIs
3. Add authentication
4. Deploy to production

## 🚀 Next Steps

After getting started:

1. **Explore Features**
   - Try all pages
   - Test voice commands
   - Monitor detection

2. **Customize**
   - Change colors
   - Adjust settings
   - Add your city

3. **Enhance**
   - Add new features
   - Improve UI
   - Optimize performance

4. **Share**
   - Demo to others
   - Get feedback
   - Contribute improvements

## 💡 Tips & Tricks

### Performance Tips
- Use Chrome for best performance
- Close unnecessary tabs
- Disable browser extensions
- Use hardware acceleration

### Detection Tips
- Sit 2-3 feet from camera
- Face camera directly
- Ensure good lighting
- Remove glasses if detection fails

### Development Tips
- Use browser DevTools (F12)
- Check console for errors
- Monitor network requests
- Test in different browsers

## 🎉 You're Ready!

You now have everything you need to run and use the Tesla-Style AI Co-Pilot Dashboard.

### Quick Command Reference

```bash
# Install
pip install -r requirements.txt

# Run
python app.py

# Access
http://127.0.0.1:5000/dashboard
```

### Need Help?

1. Check troubleshooting section above
2. Review documentation files
3. Check browser console for errors
4. Verify all dependencies installed

---

**Enjoy your Tesla-style AI Co-Pilot experience! 🚗✨**

**Drive Safe, Drive Smart!** 🛡️
