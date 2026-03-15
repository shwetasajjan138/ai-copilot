# 🔄 Lane Changing - Quick Reference

## 🎯 How It Works

```
Obstacle in Lane → Scan Lanes → Select Best → Smooth Change → Continue
```

## 🚦 Trigger Conditions

| Condition | Required |
|-----------|----------|
| Obstacle detected | ✅ Yes |
| Obstacle in current lane | ✅ Yes |
| Distance < 15m | ✅ Yes |
| Not already changing | ✅ Yes |

## 🛣️ Lane Positions

```
Lane -1 (Left):   X = -3.5m
Lane  0 (Center): X =  0.0m
Lane  1 (Right):  X = +3.5m
```

## ⏱️ Timing

| Metric | Value |
|--------|-------|
| Duration | ~0.83 seconds |
| Speed | 0.02 per frame |
| Frames | ~50 frames |
| FPS | 60 |

## 🎨 Visual Indicators

### During Lane Change
- **Mode**: "🔄 Lane Change"
- **Alert**: "🔄 Obstacle detected. Changing lane."
- **Animation**: Smooth S-curve motion

### After Completion
- **Mode**: Returns to normal
- **Alert**: Cleared
- **Position**: New lane

## 🔧 Key Parameters

```javascript
LANE_CHANGE_SPEED = 0.02    // Animation speed
LANE_WIDTH = 3.5            // Lane width (meters)
SAFE_DISTANCE = 15          // Trigger distance
LANE_SCAN_RANGE = 20        // Obstacle scan range
```

## 📊 Lane Selection Logic

```
For each lane:
  Count obstacles within 20m
  
Select lane with:
  Minimum obstacles
  
If tie:
  Prefer adjacent lane
```

## 🎮 Behavior Flow

```
1. Detect obstacle in current lane
2. Scan all 3 lanes for obstacles
3. Select safest lane (fewest obstacles)
4. Start smooth animation (0→1)
5. Use easing for natural motion
6. Complete when progress = 1.0
7. Update lane position
8. Continue driving forward
```

## ⚡ Quick Examples

### Example 1: Simple Change
```
Current: Center (0)
Obstacle: 12m ahead in center
Left: Clear
Right: 1 vehicle

Action: Change to left lane
Time: 0.83 seconds
```

### Example 2: Multiple Changes
```
Change 1: Left → Center (avoid obstacle)
Continue driving...
Change 2: Center → Right (avoid new obstacle)
Continue driving...
No restart!
```

## 🚨 Safety Features

- ✅ Scans before changing
- ✅ Stays within boundaries
- ✅ One change at a time
- ✅ Smooth, gradual motion
- ✅ No simulation restart

## 🎯 Key Differences

### Old Behavior ❌
```
Obstacle → Stop → Restart → Begin Again
```

### New Behavior ✅
```
Obstacle → Scan → Change Lane → Continue
```

## 🔄 Animation Curve

```
Speed
  │     ╱────╲
  │   ╱        ╲
  │ ╱            ╲
  │╱              ╲
  └────────────────► Time
  Start  Mid   End

Smooth acceleration & deceleration
```

## 🛠️ Customization

### Faster Changes
```javascript
const LANE_CHANGE_SPEED = 0.04;  // 0.5 sec
```

### Slower Changes
```javascript
const LANE_CHANGE_SPEED = 0.01;  // 1.67 sec
```

### Wider Lanes
```javascript
const LANE_WIDTH = 4.0;  // 4 meters
```

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| No lane change | Check obstacle in current lane |
| Jerky motion | Reduce LANE_CHANGE_SPEED |
| Goes outside | Verify lane limits (-1, 0, 1) |
| Too slow | Increase LANE_CHANGE_SPEED |

## 📱 Testing

1. Start dashboard
2. Wait for obstacle in lane
3. Watch for "🔄 Lane Change" mode
4. Observe smooth transition
5. Verify continuous operation
6. No restart should occur

## 📚 Documentation

- **LANE_CHANGE_GUIDE.md** - Complete guide
- **AUTOPILOT_SIMULATION_GUIDE.md** - Full autopilot docs
- **AUTOPILOT_QUICK_REFERENCE.md** - Autopilot quick ref

---

**Smooth lane changes, no restarts!** 🔄✨
