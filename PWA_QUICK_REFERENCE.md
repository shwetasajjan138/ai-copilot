# 📱 AI Co-Pilot PWA - Quick Reference

## 🚀 Installation Steps

### Android
1. Open in Chrome: `http://YOUR_IP:5000`
2. Tap "Install" prompt OR Menu → "Install app"
3. Done! Launch from home screen

### iOS
1. Open in Safari: `http://YOUR_IP:5000`
2. Tap Share → "Add to Home Screen"
3. Done! Launch from home screen

### Desktop
1. Open in Chrome: `http://localhost:5000`
2. Click install icon in address bar
3. Done! Launch from Start Menu

## 🔧 Quick Commands

```bash
# Generate icons
python generate_icons.py

# Start server (local only)
python app.py

# Start server (network access)
# Already configured in app.py with host='0.0.0.0'
python app.py
```

## 🌐 Access URLs

- **Local**: `http://localhost:5000`
- **Network**: `http://YOUR_IP:5000`
- **Find IP**: `ipconfig` (Windows) or `ifconfig` (Mac/Linux)

## ✨ PWA Features

- ✅ Works offline
- ✅ Install on any device
- ✅ Fast loading
- ✅ Push notifications ready
- ✅ App-like experience
- ✅ Auto-updates

## 📂 Key Files

- `static/manifest.json` - App configuration
- `static/service-worker.js` - Offline support
- `static/icons/` - App icons (8 sizes)

## 🎯 Shortcuts

After installation, long-press app icon for:
- **Detection** - Start driver monitoring
- **Dashboard** - View 3D autopilot

## 🐛 Troubleshooting

**Install prompt not showing?**
- Clear browser cache
- Check console for errors
- Verify manifest.json loads

**Camera not working?**
- Use HTTPS in production
- Or use localhost for testing

**Can't access from phone?**
- Same WiFi network required
- Check firewall settings
- Verify IP address

## 📊 Test PWA

Chrome DevTools → Application tab:
- Check Manifest
- Verify Service Worker
- Run Lighthouse audit

---

**Ready to drive safely with AI Co-Pilot!** 🚗✨
