# Trip Planner - Troubleshooting Guide

## ✅ Module Test Results

The trip planner module has been tested and is working correctly:

```
Distance: 129 km
Duration: 2h 8m
Cost Breakdown:
  Fuel: Rs.903
  Toll: Rs.258
  Food: Rs.200
  Total: Rs.1361
```

## 🔧 Common Issues & Solutions

### Issue 1: "Failed to plan trip" Error

**Symptoms:**
- Alert shows "Failed to plan trip"
- No results displayed

**Solutions:**

1. **Check Browser Console** (F12 → Console tab)
   - Look for error messages
   - Check network tab for failed requests

2. **Verify Form Data:**
   - From and To fields must be filled
   - Date and Time must be selected
   - At least 1 person must be added
   - At least 1 vehicle must be added

3. **Check Server Logs:**
   ```bash
   # Look for errors in terminal where app.py is running
   >>> Trip planning request: {...}
   >>> Trip planning result: {...}
   ```

### Issue 2: Empty People/Cars List

**Symptoms:**
- No people or cars showing after mode selection

**Solution:**
- Refresh the page
- Click a different mode button
- Check JavaScript console for errors

### Issue 3: Map Not Displaying

**Symptoms:**
- Results show but map is blank

**Solutions:**
1. Check internet connection (Leaflet.js requires CDN)
2. Wait a few seconds for tiles to load
3. Check browser console for Leaflet errors

### Issue 4: Invalid City Names

**Symptoms:**
- Route shows minimum 50km even for nearby cities

**Solution:**
- Use exact city names from supported list:
  - Bengaluru, Mysuru, Hubballi, Mangaluru
  - Hyderabad, Mumbai, Delhi, Chennai, Pune
- City names are case-sensitive

## 🧪 Testing the Module

Run the test script:
```bash
python test_trip_planner.py
```

Expected output:
```
SUCCESS! Trip planned successfully

Distance: 129 km
Duration: 2h 8m
Total People: 1
Total Cars: 1
```

## 🐛 Debugging Steps

### Step 1: Test Backend
```bash
# Test the module directly
python test_trip_planner.py
```

### Step 2: Test API Endpoint
```bash
# Use curl or Postman
curl -X POST http://localhost:5000/api/plan_trip \
  -H "Content-Type: application/json" \
  -d '{
    "mode": "solo",
    "from": "Bengaluru",
    "to": "Mysuru",
    "date": "2024-01-20",
    "time": "08:00",
    "people": [{"name": "You", "age": 25, "role": "Driver"}],
    "cars": [{"model": "Car", "seats": 5, "fuelType": "Petrol"}]
  }'
```

### Step 3: Check Browser Network
1. Open DevTools (F12)
2. Go to Network tab
3. Click "Plan Trip" button
4. Look for `/api/plan_trip` request
5. Check request payload and response

### Step 4: Verify Module Import
```python
# In Python console
from modules.trip_planner import trip_planner
print(trip_planner)  # Should show TripPlanner object
```

## 📋 Validation Rules

The trip planner validates:

1. **Required Fields:**
   - From location (not empty)
   - To location (not empty)
   - At least 1 person
   - At least 1 vehicle

2. **Data Types:**
   - People: array of objects with name, age, role
   - Cars: array of objects with model, seats, fuelType

3. **Seat Capacity:**
   - Warning if people > total seats
   - Does not block trip planning

## 🔍 Error Messages

| Error | Meaning | Solution |
|-------|---------|----------|
| "From and To locations are required" | Empty location fields | Fill both From and To |
| "At least one person is required" | Empty people array | Add at least 1 person |
| "At least one vehicle is required" | Empty cars array | Add at least 1 vehicle |
| "Failed to plan trip" | Generic error | Check console logs |

## 📞 Support Checklist

Before reporting an issue, verify:

- [ ] Flask server is running (`python app.py`)
- [ ] No errors in server terminal
- [ ] Browser console shows no errors
- [ ] All form fields are filled
- [ ] At least 1 person and 1 car added
- [ ] Internet connection active (for map tiles)
- [ ] Using supported browser (Chrome/Edge recommended)

## 🎯 Quick Fix Commands

```bash
# Restart server
Ctrl+C
python app.py

# Clear browser cache
Ctrl+Shift+Delete

# Test module
python test_trip_planner.py

# Check Python imports
python -c "from modules.trip_planner import trip_planner; print('OK')"
```

## ✨ Success Indicators

Trip planner is working if you see:

1. ✅ Mode buttons switch correctly
2. ✅ People/cars can be added/removed
3. ✅ "Plan Trip" button triggers API call
4. ✅ Results section appears with data
5. ✅ Map displays with route line
6. ✅ Cost breakdown shows numbers
7. ✅ Safety tips are listed

---

**Last Updated:** 2024
**Module Version:** 1.0
**Status:** ✅ Tested and Working
