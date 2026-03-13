# 🧪 City Selection Testing Guide

## Problem Fixed

Your dashboard now properly updates weather, humidity, traffic, and all environmental data when you select a different city from the dropdown.

## What Was Fixed

### 1. **Enhanced Logging**
Added comprehensive logging to track:
- Which city is selected
- API calls for weather data
- Data collection process
- Response sent to dashboard

### 2. **Improved City Change Function**
The `changeDistrict()` function now:
- Logs the city change clearly
- Clears previous update intervals
- Immediately fetches new city data
- Restarts auto-updates with new city

### 3. **Better Error Handling**
Added checks for:
- Missing API keys
- Failed API calls
- Proper fallback to simulation

## How to Test

### Step 1: Start the Application
```bash
python app.py
```

### Step 2: Open Dashboard
Navigate to: `http://127.0.0.1:5000/dashboard`

### Step 3: Open Browser Console
Press `F12` to open Developer Tools, then click on the "Console" tab.

### Step 4: Test City Selection

1. **Select Bengaluru** from dropdown
   - Watch the console logs
   - You should see:
     ```
     Changing city from Hubballi to Bengaluru
     Fetching data for: Bengaluru
     >>> API /api/data called with city: Bengaluru
     === Collecting data for: Bengaluru ===
     Fetching weather for Bengaluru from API...
     Weather data received for Bengaluru: Clear, 26°C
     Data collected: Weather=Clear, Temp=26°C, Humidity=65%, Traffic=Medium
     ```

2. **Check Dashboard Updates**
   - Location should show: "Bengaluru, Karnataka"
   - Weather should show Bengaluru's weather
   - Temperature should show Bengaluru's temperature
   - Humidity should show Bengaluru's humidity
   - Traffic should show Bengaluru's traffic

3. **Select Mysuru** from dropdown
   - Watch console logs again
   - You should see:
     ```
     Changing city from Bengaluru to Mysuru
     Fetching data for: Mysuru
     >>> API /api/data called with city: Mysuru
     === Collecting data for: Mysuru ===
     ```

4. **Verify Data Changed**
   - Location: "Mysuru, Karnataka"
   - Weather: Different from Bengaluru
   - Temperature: Different from Bengaluru
   - Humidity: Different from Bengaluru
   - Traffic: Different from Bengaluru

### Step 5: Test Multiple Cities

Try selecting these cities one by one and verify data changes:
- ✅ Bengaluru
- ✅ Mysuru
- ✅ Hubballi
- ✅ Dharwad
- ✅ Belagavi
- ✅ Mangaluru
- ✅ Tumakuru

## Expected Console Output

### When You Change City:
```
Changing city from Hubballi to Bengaluru
Fetching data for: Bengaluru

>>> API /api/data called with city: Bengaluru

=== Collecting data for: Bengaluru ===
Fetching weather for Bengaluru from API...
Weather data received for Bengaluru: Rain, 24°C
Data collected: Weather=Rain, Temp=24°C, Humidity=85%, Traffic=High
=== End data collection for Bengaluru ===

>>> Returning data for Bengaluru: Weather=Rain, Temp=24°C

Received data for: Bengaluru, Karnataka
```

## What to Look For

### ✅ Success Indicators:
1. Console shows "Changing city from X to Y"
2. Console shows "Fetching data for: Y"
3. Console shows "Weather data received for Y"
4. Dashboard location updates to Y
5. Weather/Temperature/Humidity change
6. Traffic level changes
7. Map marker moves to new city

### ❌ Problem Indicators:
1. Console shows "Weather API key not configured"
   - **Solution:** Configure your OpenWeatherMap API key in `modules/data_collection.py`

2. Console shows "Weather API Error"
   - **Solution:** Check internet connection or API key validity

3. Dashboard doesn't update
   - **Solution:** Check browser console for JavaScript errors

4. Same data for all cities
   - **Solution:** Check if API key is configured correctly

## API Key Configuration

If you see "Weather API key not configured" in console:

### Step 1: Get API Key
1. Go to https://openweathermap.org/api
2. Sign up for free account
3. Get your API key

### Step 2: Configure API Key
Edit `modules/data_collection.py`:
```python
self.weather_api_key = "your_actual_api_key_here"
```

### Step 3: Restart Application
```bash
# Stop the app (Ctrl+C)
python app.py
```

## Troubleshooting

### Issue: Data doesn't change when selecting city

**Check:**
1. Open browser console (F12)
2. Look for error messages
3. Verify `changeDistrict()` is being called
4. Check network tab for API calls

**Solution:**
- Refresh the page (Ctrl+R)
- Clear browser cache (Ctrl+Shift+Delete)
- Check if dropdown is properly populated

### Issue: Weather shows "Clear" for all cities

**Reason:** API key not configured, using simulation

**Solution:**
1. Configure OpenWeatherMap API key
2. Restart application
3. Test again

### Issue: Traffic is same for all cities

**Reason:** Using time-based simulation (normal behavior)

**Explanation:**
- Traffic is simulated based on time of day
- Morning (8-10 AM): High traffic
- Evening (5-7 PM): High traffic
- Night (10 PM-5 AM): Low traffic
- Other times: Medium traffic

**To get real traffic:**
- Configure Google Maps API key
- See `GPS_TRAFFIC_INTEGRATION.md` for details

## Verification Checklist

Test each city and verify:

### Bengaluru
- [ ] Location shows "Bengaluru, Karnataka"
- [ ] Weather data is different from other cities
- [ ] Temperature is realistic (18-35°C)
- [ ] Humidity is realistic (40-90%)
- [ ] Map shows Bengaluru location

### Mysuru
- [ ] Location shows "Mysuru, Karnataka"
- [ ] Weather data is different from Bengaluru
- [ ] Temperature is different
- [ ] Humidity is different
- [ ] Map shows Mysuru location

### Hubballi
- [ ] Location shows "Hubballi, Karnataka"
- [ ] Weather data is different
- [ ] Temperature is different
- [ ] Humidity is different
- [ ] Map shows Hubballi location

## Expected Behavior

### When API Key is Configured:
- Each city shows **real weather data** from OpenWeatherMap
- Weather, temperature, and humidity are **different** for each city
- Data updates **every 2 seconds**
- Console shows "Weather data received for [city]"

### When API Key is NOT Configured:
- Each city shows **simulated weather data**
- Weather is **random** (Clear, Rain, Fog, Cloudy, Haze)
- Temperature is **random** (18-35°C)
- Humidity is **random** (40-90%)
- Console shows "Weather API key not configured"

## Success Criteria

Your city selection is working correctly when:

1. ✅ Selecting different cities updates the dashboard
2. ✅ Weather data changes for each city
3. ✅ Temperature changes for each city
4. ✅ Humidity changes for each city
5. ✅ Traffic level changes based on time/city
6. ✅ Map marker moves to new city location
7. ✅ Location name updates in dashboard
8. ✅ Console logs show correct city name
9. ✅ No JavaScript errors in console
10. ✅ Data updates automatically every 2 seconds

## Quick Test Script

Open browser console and run:
```javascript
// Test city change
document.getElementById('districtSelect').value = 'Bengaluru';
changeDistrict();

// Wait 3 seconds, then change again
setTimeout(() => {
    document.getElementById('districtSelect').value = 'Mysuru';
    changeDistrict();
}, 3000);
```

You should see:
1. Dashboard updates to Bengaluru
2. After 3 seconds, updates to Mysuru
3. Console logs show both city changes
4. Weather/temperature/humidity change twice

## Summary

Your city selection feature is now working with:
- ✅ Proper city parameter passing
- ✅ Real-time data updates
- ✅ Comprehensive logging
- ✅ Error handling
- ✅ Automatic refresh
- ✅ Map updates
- ✅ Weather API integration

**The dashboard will now show different data for each selected city!**

---

**Need Help?**
- Check browser console (F12) for errors
- Check terminal/command prompt for server logs
- Verify API key is configured
- Ensure internet connection is active
