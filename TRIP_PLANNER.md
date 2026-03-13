# 🗓️ Trip Recommendation System

## Overview
Smart trip planner that suggests 7 optimal travel dates based on your selected date, analyzing traffic patterns, weather forecasts, and safety scores.

## Features

### 📅 Date Analysis
- **7 Recommendations**: 3 days before, selected date, 3 days after
- **Smart Scoring**: Weighted algorithm considering multiple factors
- **Best Date Highlight**: Top recommendation clearly marked

### 🎯 Scoring Factors

#### Traffic Score (40% weight)
- **Weekend**: 75-95% (Low traffic)
- **Monday/Friday**: 40-60% (High traffic)
- **Weekdays**: 55-75% (Medium traffic)

#### Weather Score (40% weight)
- **Clear**: 95% (Excellent)
- **Cloudy**: 75% (Good)
- **Rain**: 40% (Fair)
- **Fog**: 30% (Poor)

#### Safety Score (20% weight)
- **Weekend**: 75-95% (Safer)
- **Weekdays**: 65-85% (Normal)

### 🎨 Visual Indicators

**Score Badges:**
- 🟢 Excellent: 80-100%
- 🔵 Good: 65-79%
- 🟡 Fair: 50-64%
- 🔴 Poor: 0-49%

**Card Highlights:**
- ⭐ **Best Date**: Green border (highest score)
- 📌 **Your Selection**: Cyan border (selected date)

## Usage

### 1. Access Trip Planner
Navigate to: `/trip-planner`

### 2. Enter Trip Details
- **Origin City**: Select starting location
- **Destination City**: Select destination
- **Travel Date**: Pick your preferred date

### 3. Get Recommendations
Click "Get Recommendations" to see 7 optimal dates

### 4. Review Results
- Compare overall scores
- Check weather conditions
- Review traffic levels
- Evaluate safety scores

## API Endpoint

### POST `/api/trip/recommendations`

**Request:**
```json
{
  "date": "2024-01-15",
  "origin": "Bengaluru",
  "destination": "Mysuru"
}
```

**Response:**
```json
{
  "success": true,
  "recommendations": [
    {
      "date": "2024-01-14",
      "day": "Sunday",
      "score": {
        "traffic_score": 85.2,
        "traffic_level": "Low",
        "weather_score": 95.0,
        "weather_condition": "Clear",
        "safety_score": 88.5,
        "overall_score": 89.4
      },
      "weather": "Clear",
      "traffic": "Low",
      "safety": 88.5,
      "overall": 89.4,
      "is_selected": false
    }
    // ... 6 more recommendations
  ]
}
```

## Supported Cities

**Karnataka (12):**
- Bengaluru, Mysuru, Hubballi, Dharwad, Belagavi
- Kalaburagi, Ballari, Shivamogga, Mangaluru
- Tumakuru, Bidar, Vijayapura

**Major Cities (5):**
- Hyderabad, Mumbai, Delhi, Chennai, Pune

## Implementation

### Files Created
1. **modules/trip_recommender.py**: Core recommendation engine
2. **templates/trip_planner.html**: User interface
3. **app.py**: API endpoint integration

### Algorithm
```python
overall_score = (
    traffic_score * 0.4 +
    weather_score * 0.4 +
    safety_score * 0.2
)
```

## Future Enhancements
- [ ] Real weather API integration
- [ ] Historical traffic data
- [ ] Holiday detection
- [ ] Event-based recommendations
- [ ] Route optimization
- [ ] Cost estimation
- [ ] Hotel availability
- [ ] Multi-stop trips

## Quick Start

1. **Start Server:**
   ```bash
   python app.py
   ```

2. **Access Trip Planner:**
   ```
   http://localhost:5000/trip-planner
   ```

3. **Select Date & Cities**

4. **Get Recommendations**

---

**Built for smarter travel planning** 🚗✨
