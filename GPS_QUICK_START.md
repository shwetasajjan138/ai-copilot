# 🚀 Quick Start: GPS & Traffic Integration

## ⚡ 5-Minute Setup

### Step 1: Get API Keys (2 minutes)

**Google Maps API:**
1. Go to https://console.cloud.google.com/
2. Create project → Enable "Directions API"
3. Create API Key → Copy it

**Free Tier:** $200/month credit = ~40,000 requests FREE

### Step 2: Configure (1 minute)

**Run Setup Script:**
```bash
python setup_gps_traffic.py
```

**Or Manual:**
```python
# modules/gps_tracker.py
self.api_key = "YOUR_GOOGLE_MAPS_KEY"

# modules/data_collection.py
self.gps_tracker = GPSTracker(google_maps_api_key="YOUR_KEY")
```

### Step 3: Run (1 minute)

```bash
python app.py
```

Open: http://127.0.0.1:5000/dashboard

### Step 4: Test (1 minute)

1. **Allow GPS** when browser prompts
2. **Check bottom-right** for GPS accuracy badge
3. **Watch traffic update** with real data
4. **Open console** (F12) → Check for "google_maps" source

---

## 🎯 What You Get

### Real GPS Tracking
- ✅ Live location updates every 5 seconds
- ✅ GPS accuracy display (meters)
- ✅ Automatic map updates
- ✅ Works on mobile browsers

### Real Traffic Data
- ✅ Traffic density (0-100%)
- ✅ Traffic level (Low/Medium/High)
- ✅ Color-coded (Green/Yellow/Red)
- ✅ Delay in minutes
- ✅ Automatic fallback if API fails

---

## 🧪 Quick Tests

### Test GPS
```javascript
// Browser console (F12)
console.log('GPS Enabled:', realGPSEnabled);
```

### Test Traffic API
```python
# Python
from modules.gps_tracker import GPSTracker
tracker = GPSTracker(google_maps_api_key="YOUR_KEY")
traffic = tracker.get_real_traffic(15.3647, 75.1240)
print(traffic['source'])  # Should be 'google_maps'
```

### Test Route Traffic
```javascript
// Browser console
fetch('/api/traffic/route?origin_lat=15.3647&origin_lon=75.1240&dest_lat=12.9716&dest_lon=77.5946')
    .then(res => res.json())
    .then(data => console.log(data.routes));
```

---

## 🔧 Common Issues

### GPS Not Working
- ✅ Allow location in browser settings
- ✅ Use Chrome/Edge (best support)
- ✅ Check console for errors (F12)

### Traffic Shows "Simulated"
- ✅ Check API key is correct
- ✅ Enable "Directions API" in Google Cloud
- ✅ Verify billing is enabled (free tier needs card)

### High API Costs
- ✅ Use `real_traffic=false` for testing
- ✅ Cache results for 30-60 seconds
- ✅ Monitor usage in Google Cloud Console

---

## 📊 API Usage

**Dashboard Updates:**
- Every 2 seconds = 30 requests/minute
- 1,800 requests/hour
- 43,200 requests/day

**Free Tier:**
- 40,000 requests/month FREE
- ~1 day of continuous use

**Recommendation:**
- Use simulation during development
- Enable real traffic only when needed
- Cache results to reduce requests

---

## 🎓 Advanced Features

### Disable Real Traffic
```javascript
// Force simulation
fetch('/api/data?city=Bengaluru&real_traffic=false')
```

### Get Multiple Routes
```javascript
fetch('/api/traffic/route?origin_lat=15.3647&origin_lon=75.1240&dest_lat=12.9716&dest_lon=77.5946')
    .then(res => res.json())
    .then(data => {
        data.routes.forEach(route => {
            console.log(`${route.summary}: ${route.duration_in_traffic}`);
        });
    });
```

### Update GPS Manually
```javascript
fetch('/api/gps/location', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({latitude: 15.3647, longitude: 75.1240, accuracy: 10})
});
```

---

## 📖 Full Documentation

Read **GPS_TRAFFIC_INTEGRATION.md** for:
- Detailed API documentation
- Configuration options
- Troubleshooting guide
- Security best practices
- Cost optimization tips

---

## ✅ Checklist

- [ ] Got Google Maps API key
- [ ] Configured API key in code
- [ ] Ran `python app.py`
- [ ] Opened dashboard
- [ ] Allowed GPS access
- [ ] Saw GPS accuracy badge
- [ ] Verified traffic source is "google_maps"
- [ ] Tested route traffic API

---

## 🆘 Need Help?

**Check Console:**
```javascript
// F12 → Console
console.log('GPS:', realGPSEnabled);
console.log('Current City:', currentDistrict);
```

**Check Traffic Source:**
```javascript
fetch('/api/data?city=Bengaluru')
    .then(res => res.json())
    .then(data => console.log('Traffic Source:', data.driving.traffic_source));
```

**Common Errors:**
- "REQUEST_DENIED" → Enable Directions API
- "OVER_QUERY_LIMIT" → Check API quota
- "GPS not available" → Allow location access

---

**Ready to drive! 🚗💨**
