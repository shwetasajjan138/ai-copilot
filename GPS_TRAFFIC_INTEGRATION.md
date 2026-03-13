# 🛰️ GPS Tracking & Real Traffic API Integration

## Overview

Your AI Co-Pilot now includes:
- **Real GPS Tracking** using browser Geolocation API
- **Google Maps Traffic API** for real-time traffic data
- **Automatic location updates** every few seconds
- **Route traffic analysis** with multiple route options

---

## 🔑 API Keys Required

### 1. Google Maps API Key

**Get Your Key:**
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable these APIs:
   - Directions API
   - Distance Matrix API
   - Maps JavaScript API
4. Create credentials → API Key
5. Copy your API key

**Configure:**
Edit `modules/gps_tracker.py`:
```python
self.api_key = google_maps_api_key or "YOUR_GOOGLE_MAPS_API_KEY"
```

Edit `modules/data_collection.py`:
```python
self.gps_tracker = GPSTracker(google_maps_api_key="YOUR_GOOGLE_MAPS_API_KEY")
```

**Free Tier:**
- $200 free credit per month
- ~40,000 Directions API requests/month free
- More than enough for personal use

---

## 🚀 Features

### 1. Real GPS Tracking

**How It Works:**
- Uses browser's Geolocation API
- Updates location every 5 seconds
- High accuracy mode enabled
- Displays GPS accuracy on dashboard

**Browser Permissions:**
- Chrome/Edge: Click "Allow" when prompted
- Firefox: Click "Share Location"
- Must use HTTPS in production

**Code:**
```javascript
// Automatically starts on dashboard load
initGPSTracking();

// Updates server with GPS coordinates
fetch('/api/gps/location', {
    method: 'POST',
    body: JSON.stringify({latitude: lat, longitude: lon, accuracy: accuracy})
});
```

### 2. Google Maps Traffic API

**Real-Time Traffic Data:**
- Traffic density (0-100%)
- Traffic level (Low/Medium/High)
- Traffic color (Green/Yellow/Red)
- Delay in minutes
- Duration with traffic

**How It Works:**
```python
# Get traffic for current location
traffic_data = gps_tracker.get_real_traffic(lat, lon)

# Returns:
{
    'density': 75.5,
    'level': 'High',
    'color': 'red',
    'duration': 600,  # seconds
    'duration_in_traffic': 900,
    'delay_minutes': 5.0,
    'source': 'google_maps'
}
```

**Fallback:**
- If API fails → time-based simulation
- If API key missing → simulation
- No internet → simulation

### 3. Route Traffic Analysis

**Get Multiple Routes:**
```javascript
fetch('/api/traffic/route?origin_lat=15.3647&origin_lon=75.1240&dest_lat=12.9716&dest_lon=77.5946')
    .then(res => res.json())
    .then(data => {
        // data.routes contains multiple route options
        data.routes.forEach(route => {
            console.log(route.distance);  // "350 km"
            console.log(route.duration);  // "6 hours 30 mins"
            console.log(route.duration_in_traffic);  // "7 hours 15 mins"
            console.log(route.summary);  // "NH 48"
        });
    });
```

---

## 📡 API Endpoints

### POST `/api/gps/location`
Update GPS location from browser

**Request:**
```json
{
    "latitude": 15.3647,
    "longitude": 75.1240,
    "accuracy": 10
}
```

**Response:**
```json
{
    "success": true,
    "location": {
        "lat": 15.3647,
        "lon": 75.1240,
        "accuracy": 10,
        "timestamp": "2024-01-15T10:30:00"
    }
}
```

### GET `/api/traffic/route`
Get traffic info for a route

**Parameters:**
- `origin_lat`: Starting latitude
- `origin_lon`: Starting longitude
- `dest_lat`: Destination latitude
- `dest_lon`: Destination longitude

**Response:**
```json
{
    "success": true,
    "routes": [
        {
            "distance": "350 km",
            "duration": "6 hours 30 mins",
            "duration_in_traffic": "7 hours 15 mins",
            "summary": "NH 48"
        }
    ]
}
```

### GET `/api/data?city=Bengaluru&real_traffic=true`
Get all driving data with real traffic

**Parameters:**
- `city`: City/district name
- `real_traffic`: Use Google Maps API (default: true)

**Response includes:**
```json
{
    "driving": {
        "traffic": 75.5,
        "traffic_level": "High",
        "traffic_color": "red",
        "gps": {
            "lat": 15.3647,
            "lon": 75.1240,
            "accuracy": 10,
            "timestamp": "2024-01-15T10:30:00"
        }
    }
}
```

---

## 🎯 Usage Examples

### Enable Real Traffic on Dashboard

**Automatic (Default):**
```javascript
// Dashboard automatically uses real traffic
updateDashboard();  // Uses Google Maps API
```

**Manual Control:**
```javascript
// Force real traffic
fetch('/api/data?city=Bengaluru&real_traffic=true')

// Force simulation
fetch('/api/data?city=Bengaluru&real_traffic=false')
```

### Check GPS Status

**On Dashboard:**
- GPS accuracy badge appears bottom-right
- Shows accuracy in meters (e.g., "📍 GPS Accuracy: 10m")
- Green = Good (<20m), Yellow = Fair (20-50m), Red = Poor (>50m)

**In Console:**
```javascript
console.log('GPS Enabled:', realGPSEnabled);
```

### Get Current Location

**Python:**
```python
location = data_collector.gps_tracker.get_current_location()
print(f"Lat: {location['lat']}, Lon: {location['lon']}")
```

**JavaScript:**
```javascript
navigator.geolocation.getCurrentPosition(position => {
    console.log(position.coords.latitude, position.coords.longitude);
});
```

---

## 🔧 Configuration

### GPS Settings

**Update Frequency:**
Edit `dashboard.html`:
```javascript
{
    enableHighAccuracy: true,  // Use GPS instead of WiFi
    maximumAge: 5000,          // Cache location for 5 seconds
    timeout: 10000             // Wait 10 seconds max
}
```

**Accuracy Threshold:**
```javascript
if (position.coords.accuracy < 50) {
    // Good accuracy, use this location
}
```

### Traffic API Settings

**Traffic Model:**
Edit `gps_tracker.py`:
```python
params = {
    'traffic_model': 'best_guess',  # or 'optimistic', 'pessimistic'
    'departure_time': 'now'
}
```

**Timeout:**
```python
response = requests.get(url, params=params, timeout=5)  # 5 seconds
```

---

## 🧪 Testing

### Test GPS Tracking

1. Open dashboard: `http://127.0.0.1:5000/dashboard`
2. Allow location access when prompted
3. Check bottom-right for GPS accuracy badge
4. Open browser console: `console.log(realGPSEnabled)`
5. Should see: `true`

### Test Google Maps Traffic

**With API Key:**
```python
from modules.gps_tracker import GPSTracker

tracker = GPSTracker(google_maps_api_key="YOUR_KEY")
traffic = tracker.get_real_traffic(15.3647, 75.1240)
print(traffic)
# Should show: {'source': 'google_maps', ...}
```

**Without API Key:**
```python
traffic = tracker.get_real_traffic(15.3647, 75.1240)
print(traffic)
# Should show: {'source': 'simulated', ...}
```

### Test Route Traffic

**Browser Console:**
```javascript
fetch('/api/traffic/route?origin_lat=15.3647&origin_lon=75.1240&dest_lat=12.9716&dest_lon=77.5946')
    .then(res => res.json())
    .then(data => console.log(data));
```

---

## 🐛 Troubleshooting

### GPS Not Working

**Issue:** "GPS Accuracy" badge not showing

**Solutions:**
1. Check browser permissions (Settings → Privacy → Location)
2. Use HTTPS (required for production)
3. Check console for errors: `F12` → Console
4. Try different browser (Chrome recommended)

**Issue:** GPS accuracy is poor (>100m)

**Solutions:**
1. Move to open area (away from buildings)
2. Wait 30 seconds for GPS to stabilize
3. Enable "High Accuracy" in phone settings
4. Check if GPS is enabled on device

### Traffic API Not Working

**Issue:** Traffic shows "simulated" instead of "google_maps"

**Solutions:**
1. Check API key is correct
2. Verify APIs are enabled in Google Cloud Console
3. Check billing is enabled (free tier requires card)
4. Check API quota: Console → APIs → Quotas
5. Check console for error messages

**Issue:** "REQUEST_DENIED" error

**Solutions:**
1. Enable Directions API in Google Cloud Console
2. Add API key restrictions (optional but recommended)
3. Check API key is not expired
4. Verify project has billing enabled

**Issue:** Traffic data is inaccurate

**Solutions:**
1. Check coordinates are correct
2. Verify time zone settings
3. Try different traffic_model ('best_guess', 'optimistic', 'pessimistic')
4. Check if location has traffic data (rural areas may not)

---

## 💰 Cost Estimation

### Google Maps API Pricing

**Directions API:**
- First 40,000 requests/month: FREE
- After: $5 per 1,000 requests

**Your Usage:**
- Dashboard updates every 2 seconds
- 1 traffic request per update
- 30 requests/minute = 1,800/hour
- 43,200 requests/day (24 hours)

**Recommendation:**
- Use `real_traffic=false` for testing
- Enable only when needed
- Cache results for 30-60 seconds
- Use simulation during development

**Optimize:**
```python
# Update traffic every 30 seconds instead of 2 seconds
traffic_value, traffic_level, traffic_color = self.get_traffic_density(district, use_real_api=False)
```

---

## 🔒 Security

### API Key Protection

**Don't:**
- ❌ Commit API keys to GitHub
- ❌ Share API keys publicly
- ❌ Use same key for multiple projects

**Do:**
- ✅ Use environment variables
- ✅ Add API key restrictions
- ✅ Monitor usage in Google Cloud Console
- ✅ Rotate keys regularly

**Environment Variables:**
```python
import os
self.api_key = os.getenv('GOOGLE_MAPS_API_KEY', 'YOUR_KEY')
```

**API Key Restrictions:**
1. Go to Google Cloud Console → Credentials
2. Click your API key
3. Add restrictions:
   - Application restrictions: HTTP referrers
   - API restrictions: Directions API only
   - IP restrictions: Your server IP

---

## 📊 Dashboard Updates

### New Features Visible

1. **GPS Accuracy Badge** (bottom-right)
   - Shows real-time GPS accuracy
   - Updates every 5 seconds
   - Color-coded by accuracy

2. **Traffic Source Indicator**
   - Check console: `data.driving.traffic.source`
   - "google_maps" = Real API
   - "simulated" = Fallback

3. **Live Map Updates**
   - Map marker moves with GPS
   - Shows current location
   - Updates automatically

---

## 🎓 Advanced Usage

### Custom Traffic Routes

**Add Route Selector:**
```javascript
function selectRoute(routeIndex) {
    fetch('/api/traffic/route?...')
        .then(res => res.json())
        .then(data => {
            const route = data.routes[routeIndex];
            displayRoute(route);
        });
}
```

### Traffic Heatmap

**Show Traffic on Map:**
```javascript
// Add traffic layer to Leaflet map
const trafficLayer = L.tileLayer('https://...traffic-tiles...');
trafficLayer.addTo(map);
```

### GPS Tracking History

**Store Location History:**
```python
class GPSTracker:
    def __init__(self):
        self.location_history = []
    
    def update_location(self, lat, lon, accuracy):
        location = {...}
        self.location_history.append(location)
        return location
```

---

## 📝 Summary

**What You Have Now:**
- ✅ Real GPS tracking with browser Geolocation API
- ✅ Google Maps Traffic API integration
- ✅ Real-time traffic data (density, level, delays)
- ✅ Route traffic analysis with multiple options
- ✅ Automatic fallback to simulation
- ✅ GPS accuracy display on dashboard
- ✅ Live map updates with GPS

**Next Steps:**
1. Get Google Maps API key
2. Configure API key in code
3. Test GPS tracking on dashboard
4. Test traffic API with real data
5. Monitor API usage and costs

**Files Modified:**
- `modules/gps_tracker.py` (NEW)
- `modules/data_collection.py`
- `app.py`
- `templates/dashboard.html`

---

**Need Help?**
- Google Maps API Docs: https://developers.google.com/maps/documentation
- Geolocation API: https://developer.mozilla.org/en-US/docs/Web/API/Geolocation_API
- Check console for errors: `F12` → Console
