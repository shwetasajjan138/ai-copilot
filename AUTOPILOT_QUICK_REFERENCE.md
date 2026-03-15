# 🚗 Autopilot Simulation - Quick Reference

## 🎯 Key Features at a Glance

### Speed Control
| Risk Level | Max Speed | Behavior |
|------------|-----------|----------|
| Low (0) | 80 km/h | Normal driving |
| Medium (1) | 60 km/h | Cautious driving |
| High (2) | 40 km/h | Slow, careful |

### Alertness Impact
| Alertness | Speed Limit | Alert |
|-----------|-------------|-------|
| > 70% | Normal | None |
| 50-70% | 50 km/h | "Low alertness. Stay focused." |
| < 50% | 30 km/h | "Driver fatigue detected. Take a break." |

### Distance Thresholds
```
Safe Distance:     15 meters
Critical Distance: 8 meters
Lane Width:        3.5 meters
Detection Range:   30 meters
```

## 🚨 Alert Types

### Danger (Red)
- ⚠️ Obstacle detected. Slow down.
- 😴 Driver fatigue detected. Consider taking a break.
- 🚦 Red light ahead. Stopping.

### Warning (Orange)
- ⚡ Vehicle ahead. Maintain safe distance.
- ⚠️ Low alertness. Stay focused.

## 🎮 Driving Modes

| Mode | Condition |
|------|-----------|
| Normal Mode | Safe conditions, no obstacles |
| 🚗 Adaptive Cruise | Following vehicle ahead |
| ⚠️ Caution Mode | High risk or low alertness |
| 🐢 Slow Mode | Speed < 30 km/h |

## 🎨 Visual Indicators

### Car Glow Colors
- 🟢 Green: Low risk (safe)
- 🟡 Yellow: Medium risk (caution)
- 🔴 Red: High risk (danger)

### Lane Markers
- White: Safe conditions
- Yellow: Caution
- Red: Danger

## ⚡ Speed Behavior

### Obstacle Response
| Distance | Action |
|----------|--------|
| < 8m | STOP (0 km/h) |
| 8-15m | Slow (20 km/h) |
| 15-22m | Reduce (40 km/h) |
| > 22m | Normal |

### Speed Transitions
- Acceleration: +0.5 km/h per frame
- Deceleration: -0.8 km/h per frame

## 🔧 Quick Configuration

```javascript
// In autopilot.js

// Adjust safety distances
const SAFE_DISTANCE = 15;      // meters
const CRITICAL_DISTANCE = 8;   // meters

// Adjust speed limits
let maxSpeed = 80;             // km/h

// Adjust lane width
const LANE_WIDTH = 3.5;        // meters
```

## 📊 Behavior Examples

### Example 1: Clear Road
```
Risk: Low | Alertness: 100% | Obstacles: None
→ Speed: 80 km/h | Mode: Normal
```

### Example 2: Vehicle Ahead
```
Risk: Low | Alertness: 100% | Vehicle: 12m ahead
→ Speed: 40 km/h | Mode: Adaptive Cruise
→ Alert: "Vehicle ahead. Maintain safe distance."
```

### Example 3: High Risk
```
Risk: High | Alertness: 80% | Obstacles: None
→ Speed: 40 km/h | Mode: Caution
```

### Example 4: Fatigue
```
Risk: Medium | Alertness: 45% | Obstacles: None
→ Speed: 30 km/h | Mode: Caution
→ Alert: "Driver fatigue detected. Take a break."
```

### Example 5: Emergency
```
Risk: Any | Alertness: Any | Obstacle: 5m ahead
→ Speed: 0 km/h | Mode: Caution
→ Alert: "Obstacle detected. Slow down."
```

## 🎯 Testing Checklist

- [ ] Vehicle slows down when obstacle appears
- [ ] Vehicle stops at critical distance
- [ ] Speed adjusts based on risk level
- [ ] Speed adjusts based on alertness
- [ ] Alerts appear for obstacles
- [ ] Alerts appear for low alertness
- [ ] Car stays within lane boundaries
- [ ] Glow color matches risk level
- [ ] Mode display updates correctly
- [ ] Speed display shows current speed

## 🐛 Common Issues

| Issue | Solution |
|-------|----------|
| No speed changes | Check updateVehicleBehavior() is called |
| No alerts | Verify CSS animations loaded |
| Jerky movement | Adjust acceleration rates |
| Wrong lane position | Check LANE_WIDTH value |

## 📱 Dashboard Integration

```javascript
// Update from dashboard data
updateAutopilotScene(data);

// Data used:
// - data.risk.level (0-2)
// - data.driver.alertness (0-100)
// - data.driving.speed
// - data.driving.traffic_level
```

## 🚀 Quick Start

1. Open dashboard: `/dashboard`
2. Select location from dropdown
3. Watch 3D visualization respond to:
   - Risk level changes
   - Alertness changes
   - Obstacle detection
4. Observe speed adjustments and alerts

## 📚 Full Documentation

See **AUTOPILOT_SIMULATION_GUIDE.md** for complete details.

---

**Drive safely with intelligent automation!** 🚗✨
