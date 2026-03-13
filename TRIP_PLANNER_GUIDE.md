# 🗺️ Trip Planner - Complete Guide

## Overview

The Trip Planner is a comprehensive feature that helps users plan trips with intelligent route calculation, cost estimation, and safety recommendations. It supports 3 distinct modes tailored for different travel scenarios.

## 🎯 Features

### 3 Travel Modes

#### 1. 👤 Solo Mode
- **Purpose**: Individual travel planning
- **Default Setup**:
  - 1 person (You - Driver)
  - 1 personal car (5 seats, Petrol)
- **Use Cases**:
  - Daily commute
  - Business trips
  - Solo adventures
- **Safety Focus**:
  - Regular break reminders every 2 hours
  - Live location sharing recommendations
  - Fatigue monitoring alerts

#### 2. 👨👩👧👦 Family Mode
- **Purpose**: Family vacation and trip planning
- **Default Setup**:
  - 1 person (You - Driver)
  - 1 family car (7 seats, Diesel)
- **Use Cases**:
  - Weekend getaways
  - Holiday trips
  - Family visits
- **Safety Focus**:
  - Child safety seat reminders
  - Entertainment planning for kids
  - Family-friendly rest stops

#### 3. 👥 Group Mode
- **Purpose**: Multi-vehicle group travel
- **Default Setup**:
  - 1 person (Person 1 - Driver)
  - 1 car (5 seats, Petrol)
- **Use Cases**:
  - Road trips with friends
  - Corporate outings
  - Multi-family trips
- **Safety Focus**:
  - Backup driver designation
  - Inter-vehicle communication
  - Convoy coordination

## 📋 Trip Planning Process

### Step 1: Select Mode
Click on one of the three mode buttons:
- **Solo** - For individual travel
- **Family** - For family trips
- **Group** - For group travel

### Step 2: Enter Trip Details

#### Basic Information
- **From**: Starting location (city name)
- **To**: Destination (city name)
- **Date**: Travel date (defaults to today)
- **Time**: Departure time

#### People Management
- **Add Person**: Click "+ Add Person" button
- **Fields**:
  - Name (text input)
  - Age (number input)
  - Role (Driver/Passenger dropdown)
- **Remove**: Click "✕" button to remove a person
- **Validation**: System checks if enough seats are available

#### Vehicle Management
- **Add Vehicle**: Click "+ Add Vehicle" button
- **Fields**:
  - Model (text input - e.g., "Honda City", "Toyota Innova")
  - Seats (number input - passenger capacity)
  - Fuel Type (dropdown):
    - Petrol (₹105/liter, 15 km/liter)
    - Diesel (₹95/liter, 20 km/liter)
    - Electric (₹8/kWh, 5 km/kWh)
    - Hybrid (₹90/liter, 22 km/liter)
- **Remove**: Click "✕" button to remove a vehicle

### Step 3: Plan Trip
Click the "🚀 Plan Trip" button to generate comprehensive trip analysis.

## 📊 Trip Results

### 1. Trip Summary
Displays key metrics in a grid layout:
- **Distance**: Total kilometers to travel
- **Duration**: Estimated travel time (includes breaks)
- **People**: Total number of travelers
- **Vehicles**: Total number of vehicles

### 2. Route Details
- **Interactive Map**: 
  - Leaflet.js powered map
  - Start and end markers
  - Route polyline in indigo color
  - Zoom and pan controls
- **Step-by-Step Directions**:
  - Numbered route steps
  - Highway information
  - Rest stop recommendations
  - Break suggestions for long trips

### 3. Cost Breakdown
Detailed financial analysis:

#### Fuel Cost
- Calculated based on:
  - Distance
  - Vehicle fuel type
  - Current fuel prices
  - Vehicle mileage
- Formula: `(Distance / Mileage) × Fuel Price`

#### Toll Charges
- Estimated at ₹2 per km for highways
- Covers major toll plazas

#### Food & Breaks
- **< 100 km**: ₹0 (no break needed)
- **100-300 km**: ₹200 per person
- **> 300 km**: ₹400 per person

#### Total Cost
- Sum of all expenses
- Displayed prominently with border highlight

### 4. Safety Recommendations
Intelligent safety tips based on:

#### Mode-Specific Tips
- **Solo**: Break reminders, location sharing
- **Family**: Child safety, entertainment
- **Group**: Backup drivers, communication

#### Distance-Based Tips
- **> 200 km**: Fuel check, vehicle maintenance
- **> 400 km**: Overnight stay suggestion, avoid late night driving

#### Capacity Warnings
- Alerts if passengers exceed available seats
- Displayed in red with warning icon

#### General Safety
- Safe following distance
- Weather forecast check
- Emergency contacts

## 🧮 Calculation Logic

### Distance Calculation
Uses simplified Haversine formula:
```python
lat_diff = abs(end_lat - start_lat)
lng_diff = abs(end_lng - start_lng)
distance = sqrt(lat_diff² + lng_diff²) × 111 km
```
Minimum distance: 50 km

### Duration Calculation
```python
base_hours = distance / 60 km/h
if distance > 200 km: add 1 hour break
if distance > 400 km: add 1 more hour break
```

### Route Path Generation
Creates 10 intermediate points between start and end for smooth polyline rendering.

## 🎨 UI/UX Features

### Glassmorphism Design
- Frosted glass effect cards
- Backdrop blur filters
- Neon borders (Indigo #4F46E5)
- Smooth animations

### Responsive Layout
- **Desktop**: 2-column grid for form inputs
- **Mobile**: Single column stacked layout
- Adaptive mode selector buttons

### Color Coding
- **Primary**: #4F46E5 (Indigo) - Buttons, borders
- **Accent**: #22D3EE (Cyan) - Labels, highlights
- **Success**: #10B981 (Green) - Safe indicators
- **Warning**: #F59E0B (Orange) - Caution alerts
- **Danger**: #EF4444 (Red) - Critical warnings

### Interactive Elements
- Hover effects on buttons
- Smooth scroll to results
- Dynamic form updates
- Real-time validation

## 🗺️ Supported Cities

### Karnataka Districts (12)
1. Bengaluru (12.9716°N, 77.5946°E)
2. Mysuru (12.2958°N, 76.6394°E)
3. Hubballi (15.3647°N, 75.1240°E)
4. Dharwad
5. Belagavi
6. Kalaburagi
7. Ballari
8. Shivamogga
9. Mangaluru (12.9141°N, 74.8560°E)
10. Tumakuru
11. Bidar
12. Vijayapura

### Major Indian Cities (5)
1. Hyderabad (17.3850°N, 78.4867°E)
2. Mumbai (19.0760°N, 72.8777°E)
3. Delhi (28.7041°N, 77.1025°E)
4. Chennai (13.0827°N, 80.2707°E)
5. Pune (18.5204°N, 73.8567°E)

## 🔧 Technical Implementation

### Backend (Flask)
- **Route**: `/api/plan_trip` (POST)
- **Module**: `modules/trip_planner.py`
- **Class**: `TripPlanner`
- **Methods**:
  - `plan_trip()` - Main planning function
  - `_calculate_route()` - Route calculation
  - `_calculate_duration()` - Time estimation
  - `_calculate_costs()` - Cost breakdown
  - `_generate_steps()` - Route steps
  - `_generate_safety_tips()` - Safety recommendations

### Frontend (JavaScript)
- **Mode Switching**: Event listeners on mode buttons
- **Dynamic Forms**: Real-time people/car list rendering
- **API Integration**: Fetch API for trip planning
- **Map Rendering**: Leaflet.js for interactive maps
- **Smooth Scrolling**: Auto-scroll to results

### Data Structure
```javascript
{
  mode: 'solo' | 'family' | 'group',
  from: 'City Name',
  to: 'City Name',
  date: 'YYYY-MM-DD',
  time: 'HH:MM',
  people: [
    {name: 'Name', age: 25, role: 'Driver'}
  ],
  cars: [
    {model: 'Model', seats: 5, fuelType: 'Petrol'}
  ]
}
```

## 📱 Mobile Optimization

### Touch-Friendly
- Large tap targets (44×44px minimum)
- Swipe-friendly scrolling
- No hover-dependent features

### Performance
- Lazy loading of map tiles
- Optimized image rendering
- Minimal JavaScript bundle

### Responsive Breakpoints
- **Desktop**: > 768px (2-column grid)
- **Mobile**: ≤ 768px (single column)

## 🚀 Usage Examples

### Example 1: Solo Weekend Trip
```
Mode: Solo
From: Bengaluru
To: Mysuru
Date: 2024-01-20
Time: 08:00
People: 1 (You - Driver)
Cars: 1 (Personal Car, 5 seats, Petrol)

Results:
- Distance: 150 km
- Duration: 2h 30m
- Fuel Cost: ₹1,050
- Toll: ₹300
- Food: ₹200
- Total: ₹1,550
```

### Example 2: Family Vacation
```
Mode: Family
From: Bengaluru
To: Mangaluru
Date: 2024-02-15
Time: 06:00
People: 4 (2 adults, 2 children)
Cars: 1 (SUV, 7 seats, Diesel)

Results:
- Distance: 350 km
- Duration: 6h 50m
- Fuel Cost: ₹1,662
- Toll: ₹700
- Food: ₹1,600
- Total: ₹3,962
```

### Example 3: Group Road Trip
```
Mode: Group
From: Bengaluru
To: Hyderabad
Date: 2024-03-10
Time: 05:00
People: 8 (4 drivers, 4 passengers)
Cars: 2 (Sedan + SUV, Petrol + Diesel)

Results:
- Distance: 570 km
- Duration: 10h 30m
- Fuel Cost: ₹4,500
- Toll: ₹1,140
- Food: ₹3,200
- Total: ₹8,840
```

## ⚠️ Important Notes

1. **Seat Capacity**: System validates that total seats ≥ total people
2. **Fuel Prices**: Based on current average prices (may vary)
3. **Route Calculation**: Uses straight-line distance (actual may vary)
4. **Break Times**: Automatically added for trips > 200 km
5. **Safety First**: Always prioritize driver alertness and vehicle condition

## 🔮 Future Enhancements

- [ ] Real-time traffic integration
- [ ] Weather-based route optimization
- [ ] Hotel booking integration
- [ ] Fuel station locator
- [ ] Alternative route suggestions
- [ ] Historical trip data storage
- [ ] Cost comparison between modes
- [ ] Carbon footprint calculation
- [ ] Group expense splitting
- [ ] Real-time location sharing

## 📞 Support

For issues or suggestions:
- Check console for error messages
- Verify all required fields are filled
- Ensure valid city names are used
- Check network connectivity

---

**Built with ❤️ for safer and smarter travel planning**
