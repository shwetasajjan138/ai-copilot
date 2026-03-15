# 🚗 Intelligent Autopilot Simulation - Complete Guide

## Overview
The AI Co-Pilot dashboard now features a realistic autopilot simulation that dynamically responds to obstacles, traffic conditions, driver alertness, and risk levels. The vehicle behaves intelligently by adjusting speed, maintaining safe distances, and providing real-time alerts.

## 🎯 Key Features

### 1. Obstacle Detection
- **Real-time scanning** of vehicles, pedestrians, and traffic lights ahead
- **Distance calculation** to determine proximity to obstacles
- **Lane awareness** - only considers obstacles in the same lane
- **Multi-object tracking** - monitors all nearby objects simultaneously

### 2. Safe Distance Management
- **Safe Distance**: 15 meters - triggers speed reduction
- **Critical Distance**: 8 meters - triggers emergency braking
- **Adaptive spacing** - adjusts based on vehicle speed and conditions

### 3. Risk-Based Speed Control
```
Risk Level 0 (Low):    Max Speed = 80 km/h
Risk Level 1 (Medium): Max Speed = 60 km/h
Risk Level 2 (High):   Max Speed = 40 km/h
```

### 4. Alertness-Based Behavior
```
Alertness > 70%:  Normal operation
Alertness 50-70%: Max speed limited to 50 km/h + warning
Alertness < 50%:  Max speed limited to 30 km/h + critical alert
```

### 5. Lane Discipline
- Vehicle stays within lane boundaries
- Smooth lane positioning with gradual adjustments
- Lane width: 3.5 meters (standard highway lane)

### 6. Dynamic Alerts
- **Obstacle Alerts**: "⚠️ Obstacle detected. Slow down."
- **Safe Distance Alerts**: "⚡ Vehicle ahead. Maintain safe distance."
- **Fatigue Alerts**: "😴 Driver fatigue detected. Consider taking a break."
- **Low Alertness**: "⚠️ Low alertness. Stay focused."
- **Traffic Light**: "🚦 Red light ahead. Stopping."

## 🔧 Technical Implementation

### Speed Control Algorithm

```javascript
// Base speed determination
if (currentRiskLevel === 2) {
    maxSpeed = 40;  // High risk
} else if (currentRiskLevel === 1) {
    maxSpeed = 60;  // Medium risk
} else {
    maxSpeed = 80;  // Low risk
}

// Alertness adjustment
if (currentAlertness < 50) {
    maxSpeed = min(maxSpeed, 30);
} else if (currentAlertness < 70) {
    maxSpeed = min(maxSpeed, 50);
}

// Obstacle-based adjustment
if (closestDistance < CRITICAL_DISTANCE) {
    targetSpeed = 0;  // Stop
} else if (closestDistance < SAFE_DISTANCE) {
    targetSpeed = min(20, maxSpeed * 0.3);  // Slow down
} else if (closestDistance < SAFE_DISTANCE * 1.5) {
    targetSpeed = min(40, maxSpeed * 0.6);  // Reduce speed
} else {
    targetSpeed = maxSpeed * 0.8;
}
```

### Obstacle Detection Logic

```javascript
// Check vehicles ahead
vehicles.forEach(vehicle => {
    const distance = car.position.z - vehicle.position.z;
    const lateralDistance = abs(car.position.x - vehicle.position.x);
    
    // Only consider vehicles in same lane
    if (distance < 0 && distance > -30 && lateralDistance < LANE_WIDTH) {
        if (abs(distance) < SAFE_DISTANCE) {
            obstacleDetected = true;
        }
    }
});
```

### Lane Positioning

```javascript
// Smooth lane transitions
const targetX = carLanePosition * LANE_WIDTH;
car.position.x += (targetX - car.position.x) * 0.05;
```

## 📊 Behavior Scenarios

### Scenario 1: Normal Driving
```
Conditions:
- Risk Level: 0 (Low)
- Alertness: 100%
- No obstacles

Behavior:
- Speed: 80 km/h (max)
- Mode: "Normal Mode"
- Alerts: None
```

### Scenario 2: Vehicle Ahead
```
Conditions:
- Risk Level: 0
- Alertness: 100%
- Vehicle 12m ahead

Behavior:
- Speed: Reduced to 40 km/h
- Mode: "🚗 Adaptive Cruise"
- Alert: "⚡ Vehicle ahead. Maintain safe distance."
```

### Scenario 3: High Risk Conditions
```
Conditions:
- Risk Level: 2 (High)
- Alertness: 80%
- Clear road

Behavior:
- Speed: 40 km/h (max)
- Mode: "⚠️ Caution Mode"
- Alert: Risk-based warnings
```

### Scenario 4: Driver Fatigue
```
Conditions:
- Risk Level: 1
- Alertness: 45%
- No obstacles

Behavior:
- Speed: 30 km/h (max)
- Mode: "⚠️ Caution Mode"
- Alert: "😴 Driver fatigue detected. Consider taking a break."
```

### Scenario 5: Emergency Stop
```
Conditions:
- Risk Level: Any
- Alertness: Any
- Obstacle 5m ahead

Behavior:
- Speed: 0 km/h (stopped)
- Mode: "⚠️ Caution Mode"
- Alert: "⚠️ Obstacle detected. Slow down."
```

### Scenario 6: Red Light
```
Conditions:
- Traffic light: Red
- Distance: < 15m

Behavior:
- Speed: 0 km/h (stopped)
- Mode: "⚠️ Caution Mode"
- Alert: "🚦 Red light ahead. Stopping."
```

## 🎨 Visual Indicators

### Speed Display
- **Location**: Top-left of 3D visualization
- **Updates**: Real-time based on current speed
- **Color**: Cyan (accent color)

### Mode Display
- **Location**: Top-right of 3D visualization
- **Modes**:
  - "Normal Mode" - Safe conditions
  - "🚗 Adaptive Cruise" - Following vehicle
  - "⚠️ Caution Mode" - High risk or low alertness
  - "🐢 Slow Mode" - Speed < 30 km/h

### Car Glow Effect
```
Risk Level 0: Green glow (0x10B981)
Risk Level 1: Yellow glow (0xF59E0B)
Risk Level 2: Red glow (0xEF4444)
```

### Lane Markers
- Change color based on risk level
- Pulse effect for visual feedback
- White (safe), Yellow (caution), Red (danger)

## 🔔 Alert System

### Alert Types

#### 1. Danger Alerts (Red)
- Background: `rgba(239, 68, 68, 0.95)`
- Triggers:
  - Obstacle within critical distance
  - Driver alertness < 50%
  - Red traffic light

#### 2. Warning Alerts (Orange)
- Background: `rgba(245, 158, 11, 0.95)`
- Triggers:
  - Obstacle within safe distance
  - Driver alertness 50-70%
  - Medium risk conditions

### Alert Behavior
- **Duration**: 3 seconds
- **Animation**: Slide down from top
- **Auto-dismiss**: Fades out after timeout
- **No duplicates**: Prevents alert spam
- **Position**: Fixed at top-center of screen

## 📈 Performance Metrics

### Speed Transitions
- **Acceleration**: +0.5 km/h per frame
- **Deceleration**: -0.8 km/h per frame
- **Smooth**: Gradual speed changes for realism

### Update Frequency
- **Animation**: 60 FPS (requestAnimationFrame)
- **Obstacle detection**: Every frame
- **Dashboard data**: Every 2 seconds

### Distance Thresholds
```javascript
SAFE_DISTANCE = 15 meters
CRITICAL_DISTANCE = 8 meters
LANE_WIDTH = 3.5 meters
DETECTION_RANGE = 30 meters (forward)
```

## 🎮 User Experience

### Real-time Feedback
1. **Visual**: Car glow, lane colors, speed display
2. **Textual**: Mode display, alert messages
3. **Behavioral**: Speed changes, lane positioning

### Immersive Elements
- 3D environment with moving road
- Animated vehicles and pedestrians
- Traffic lights with state changes
- Fog effect for depth perception
- Smooth camera positioning

## 🔄 Integration with Dashboard

### Data Flow
```
Dashboard API → updateAutopilotScene()
    ↓
Update risk level, alertness
    ↓
updateVehicleBehavior()
    ↓
Detect obstacles, adjust speed
    ↓
Show alerts, update visuals
    ↓
Render 3D scene
```

### API Data Used
- `data.risk.level` - Risk level (0-2)
- `data.driver.alertness` - Alertness percentage (0-100)
- `data.driving.speed` - Reference speed
- `data.driving.traffic_level` - Traffic conditions

## 🛠️ Configuration

### Adjustable Parameters

```javascript
// Speed limits
let maxSpeed = 80;           // Maximum speed (km/h)
let targetSpeed = 60;        // Target cruising speed

// Safety distances
const SAFE_DISTANCE = 15;    // Safe following distance (m)
const CRITICAL_DISTANCE = 8; // Emergency braking distance (m)

// Lane settings
const LANE_WIDTH = 3.5;      // Standard lane width (m)
let carLanePosition = 0;     // -1=left, 0=center, 1=right

// Detection range
const DETECTION_RANGE = 30;  // Forward scanning range (m)
```

### Customization Options

To adjust behavior, modify these values in `autopilot.js`:

**More aggressive braking:**
```javascript
const SAFE_DISTANCE = 20;
const CRITICAL_DISTANCE = 10;
```

**Higher speed limits:**
```javascript
let maxSpeed = 100;
```

**Faster acceleration:**
```javascript
currentSpeed = Math.min(currentSpeed + 1.0, targetSpeed);
```

## 🐛 Troubleshooting

### Issue: Vehicle not responding to obstacles
**Solution**: Check that environment objects are being created with correct positions

### Issue: Alerts not showing
**Solution**: Verify CSS animations are loaded and z-index is sufficient

### Issue: Jerky speed changes
**Solution**: Adjust acceleration/deceleration rates for smoother transitions

### Issue: Lane positioning incorrect
**Solution**: Verify LANE_WIDTH matches road geometry

## 🚀 Future Enhancements

- [ ] Multi-lane support with lane changing
- [ ] Overtaking slower vehicles
- [ ] Weather-based speed adjustments
- [ ] Curve detection and speed reduction
- [ ] Emergency vehicle detection
- [ ] Parking assistance visualization
- [ ] Night mode with headlight simulation
- [ ] Collision prediction with trajectory analysis

## 📝 Code Structure

### Main Functions

1. **initAutopilot()** - Initialize 3D scene
2. **createCar()** - Create main vehicle model
3. **createEnvironment()** - Generate obstacles
4. **updateVehicleBehavior()** - Core logic for speed/alerts
5. **determineTargetSpeed()** - Calculate optimal speed
6. **showAutopilotAlert()** - Display alert messages
7. **updateAutopilotScene()** - Update from dashboard data
8. **animate()** - Main render loop

### Global Variables

```javascript
scene, camera, renderer    // Three.js core
car, road, lanes          // 3D objects
vehicles, pedestrians     // Obstacles
currentSpeed              // Current vehicle speed
targetSpeed               // Desired speed
currentRiskLevel          // Risk level (0-2)
currentAlertness          // Driver alertness (0-100)
obstacleDetected          // Boolean flag
carLanePosition           // Lane position (-1, 0, 1)
```

## 🎓 Best Practices

1. **Smooth Transitions**: Always use gradual speed changes
2. **Clear Alerts**: Keep messages concise and actionable
3. **Visual Consistency**: Match colors to risk levels
4. **Performance**: Optimize obstacle detection loops
5. **User Safety**: Prioritize conservative behavior

## 📚 Related Documentation

- **DROWSINESS_DETECTION.md** - Driver monitoring system
- **GPS_TRAFFIC_INTEGRATION.md** - Real-time traffic data
- **QUICK_REFERENCE.md** - Quick start guide
- **README.md** - Project overview

---

**Built with safety and realism in mind** 🚗💨
