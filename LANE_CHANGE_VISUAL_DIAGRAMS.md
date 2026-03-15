# 🎨 Lane Changing System - Visual Diagrams

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    LANE CHANGING SYSTEM                         │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                  OBSTACLE DETECTION                             │
│  • Scan vehicles ahead (30m range)                              │
│  • Check if obstacle in current lane                            │
│  • Calculate distance to obstacle                               │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │ Obstacle in    │
                    │ Current Lane?  │
                    └────────┬───────┘
                             │
                    ┌────────┴────────┐
                    │                 │
                    ▼                 ▼
                  YES               NO
                    │                 │
                    │                 └──► Continue Normal Driving
                    │
                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                  LANE SELECTION ALGORITHM                       │
│                                                                 │
│  FOR each lane in [-1, 0, 1]:                                  │
│      obstacleCount = 0                                          │
│      FOR each vehicle:                                          │
│          IF distance < 20m AND in lane:                         │
│              obstacleCount++                                    │
│                                                                 │
│  SELECT lane with minimum obstacleCount                         │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                  LANE CHANGE ANIMATION                          │
│                                                                 │
│  progress = 0.0                                                 │
│  WHILE progress < 1.0:                                          │
│      progress += LANE_CHANGE_SPEED                              │
│      easedProgress = easeInOutCubic(progress)                   │
│      currentX = startX + (endX - startX) * easedProgress        │
│      car.position.x = currentX                                  │
│                                                                 │
│  carLanePosition = targetLanePosition                           │
│  isChangingLane = false                                         │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                  CONTINUE DRIVING                               │
│  • No simulation restart                                        │
│  • Vehicle in new lane                                          │
│  • Ready for next obstacle                                      │
└─────────────────────────────────────────────────────────────────┘
```

## Lane Change Sequence Diagram

```
Time →
  │
  │  ┌─────────────────────────────────────────────────────────┐
  │  │ PHASE 1: DETECTION                                      │
  │  │ • Obstacle detected at 12m in center lane               │
  │  │ • Distance < SAFE_DISTANCE (15m)                        │
  │  │ • Trigger lane change                                   │
  │  └─────────────────────────────────────────────────────────┘
  │
  ▼
  │  ┌─────────────────────────────────────────────────────────┐
  │  │ PHASE 2: LANE SCANNING                                  │
  │  │ Left Lane:   0 obstacles ✅                             │
  │  │ Center Lane: 1 obstacle  ❌                             │
  │  │ Right Lane:  1 obstacle  ❌                             │
  │  │ → Select: Left Lane                                     │
  │  └─────────────────────────────────────────────────────────┘
  │
  ▼
  │  ┌─────────────────────────────────────────────────────────┐
  │  │ PHASE 3: ANIMATION START                                │
  │  │ • isChangingLane = true                                 │
  │  │ • targetLanePosition = -1 (left)                        │
  │  │ • laneChangeProgress = 0.0                              │
  │  │ • Show alert: "🔄 Obstacle detected. Changing lane."    │
  │  │ • Mode: "🔄 Lane Change"                                │
  │  └─────────────────────────────────────────────────────────┘
  │
  ▼
  │  ┌─────────────────────────────────────────────────────────┐
  │  │ PHASE 4: SMOOTH TRANSITION (50 frames @ 60 FPS)         │
  │  │                                                         │
  │  │ Frame 0:  Progress=0.00, X=0.0m   (center)             │
  │  │ Frame 10: Progress=0.20, X=-0.7m                       │
  │  │ Frame 25: Progress=0.50, X=-1.75m (midpoint)           │
  │  │ Frame 40: Progress=0.80, X=-2.8m                       │
  │  │ Frame 50: Progress=1.00, X=-3.5m  (left)               │
  │  │                                                         │
  │  │ [Smooth S-curve motion using easeInOutCubic]           │
  │  └─────────────────────────────────────────────────────────┘
  │
  ▼
  │  ┌─────────────────────────────────────────────────────────┐
  │  │ PHASE 5: COMPLETION                                     │
  │  │ • carLanePosition = -1 (left)                           │
  │  │ • isChangingLane = false                                │
  │  │ • laneChangeProgress = 0                                │
  │  │ • Mode: "Normal Mode"                                   │
  │  │ • Alert cleared                                         │
  │  └─────────────────────────────────────────────────────────┘
  │
  ▼
  │  ┌─────────────────────────────────────────────────────────┐
  │  │ PHASE 6: CONTINUE DRIVING                               │
  │  │ • Vehicle in left lane                                  │
  │  │ • Normal speed resumed                                  │
  │  │ • Monitoring for next obstacle                          │
  │  │ • No simulation restart                                 │
  │  └─────────────────────────────────────────────────────────┘
  │
  ▼
```

## Top-Down View: Lane Change in Action

```
                    BEFORE LANE CHANGE
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  LEFT LANE                                ║
        ║                                           ║
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  CENTER LANE                              ║
        ║                                           ║
        ║              🚗 (Our Car)                 ║
        ║                                           ║
        ║                                           ║
        ║              🚙 (Obstacle)                ║
        ║                 ↑                         ║
        ║              12 meters                    ║
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  RIGHT LANE                               ║
        ║                                           ║
        ═══════════════════════════════════════════════


                    DURING LANE CHANGE
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  LEFT LANE                                ║
        ║                                           ║
        ║         🚗 (Moving Left)                  ║
        ║        ↙                                  ║
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  CENTER LANE                              ║
        ║                                           ║
        ║                                           ║
        ║                                           ║
        ║              🚙 (Obstacle)                ║
        ║                                           ║
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  RIGHT LANE                               ║
        ║                                           ║
        ═══════════════════════════════════════════════


                    AFTER LANE CHANGE
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  LEFT LANE                                ║
        ║                                           ║
        ║              🚗 (Our Car)                 ║
        ║                                           ║
        ║                                           ║
        ║                                           ║
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  CENTER LANE                              ║
        ║                                           ║
        ║              🚙 (Obstacle)                ║
        ║                                           ║
        ║                                           ║
        ═══════════════════════════════════════════════
        ║                                           ║
        ║  RIGHT LANE                               ║
        ║                                           ║
        ═══════════════════════════════════════════════
```

## Animation Curve Visualization

```
Position (X-coordinate)
  │
0.0│ ────────────────────────────────────────────────
   │                                              (Center Lane)
   │
-1.0│
   │
-2.0│                    ╱────────
   │                 ╱
-3.0│              ╱
   │           ╱
-3.5│────────╱                                    (Left Lane)
   │
   └─────────────────────────────────────────────────► Time
   0.0      0.2      0.5      0.8      1.0
           (seconds)

   Smooth S-curve transition using easeInOutCubic
```

## Lane Selection Decision Tree

```
                    START
                      │
                      ▼
            ┌─────────────────┐
            │ Obstacle in     │
            │ Current Lane?   │
            └────────┬─────────┘
                     │
                ┌────┴────┐
                │         │
                ▼         ▼
              YES        NO
                │         │
                │         └──► Continue Normal
                │
                ▼
     ┌──────────────────────┐
     │ Scan All Lanes       │
     │ Count Obstacles      │
     └──────────┬───────────┘
                │
                ▼
     ┌──────────────────────┐
     │ Left Lane: 0         │
     │ Center Lane: 1       │
     │ Right Lane: 1        │
     └──────────┬───────────┘
                │
                ▼
     ┌──────────────────────┐
     │ Select Minimum       │
     │ → Left Lane (0)      │
     └──────────┬───────────┘
                │
                ▼
     ┌──────────────────────┐
     │ Start Animation      │
     │ Target: Left (-1)    │
     └──────────┬───────────┘
                │
                ▼
     ┌──────────────────────┐
     │ Smooth Transition    │
     │ 50 frames @ 60 FPS   │
     └──────────┬───────────┘
                │
                ▼
     ┌──────────────────────┐
     │ Complete             │
     │ Continue Driving     │
     └──────────────────────┘
```

## State Machine Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    STATE MACHINE                            │
└─────────────────────────────────────────────────────────────┘

    ┌──────────────────────┐
    │   NORMAL DRIVING     │
    │                      │
    │ isChangingLane=false │
    │ progress=0           │
    └──────────┬───────────┘
               │
               │ Obstacle in lane
               │ Distance < 15m
               │
               ▼
    ┌──────────────────────┐
    │  LANE SCANNING       │
    │                      │
    │ Analyze all lanes    │
    │ Select best option   │
    └──────────┬───────────┘
               │
               │ Best lane found
               │
               ▼
    ┌──────────────────────┐
    │  LANE CHANGING       │
    │                      │
    │ isChangingLane=true  │
    │ progress: 0.0→1.0    │
    └──────────┬───────────┘
               │
               │ progress >= 1.0
               │
               ▼
    ┌──────────────────────┐
    │  LANE CHANGE         │
    │  COMPLETE            │
    │                      │
    │ Update position      │
    │ Reset flags          │
    └──────────┬───────────┘
               │
               │
               ▼
    ┌──────────────────────┐
    │  NORMAL DRIVING      │
    │  (New Lane)          │
    │                      │
    │ isChangingLane=false │
    └──────────────────────┘
```

## Multi-Lane Change Scenario

```
Time: T0 (Start)
═══════════════════════════════════════════════
║ LEFT    │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════
║ CENTER  │     🚗       │     🚙           ║
║         │   (Car)      │  (Obstacle 1)    ║
═══════════════════════════════════════════════
║ RIGHT   │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════

Time: T1 (First Lane Change)
═══════════════════════════════════════════════
║ LEFT    │     🚗       │                  ║
║         │   (Car)      │                  ║
═══════════════════════════════════════════════
║ CENTER  │              │     🚙           ║
║         │              │  (Obstacle 1)    ║
═══════════════════════════════════════════════
║ RIGHT   │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════

Time: T2 (Continue Driving)
═══════════════════════════════════════════════
║ LEFT    │              │     🚗           ║
║         │              │   (Car)          ║
║         │              │     🚙           ║
║         │              │  (Obstacle 2)    ║
═══════════════════════════════════════════════
║ CENTER  │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════
║ RIGHT   │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════

Time: T3 (Second Lane Change)
═══════════════════════════════════════════════
║ LEFT    │              │     🚙           ║
║         │              │  (Obstacle 2)    ║
═══════════════════════════════════════════════
║ CENTER  │              │     🚗           ║
║         │              │   (Car)          ║
═══════════════════════════════════════════════
║ RIGHT   │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════

Time: T4 (Continue - No Restart!)
═══════════════════════════════════════════════
║ LEFT    │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════
║ CENTER  │              │              🚗  ║
║         │              │            (Car) ║
═══════════════════════════════════════════════
║ RIGHT   │              │                  ║
║         │              │                  ║
═══════════════════════════════════════════════

✅ Continuous operation - No simulation restart!
```

## Easing Function Graph

```
Output (0.0 to 1.0)
  │
1.0│                              ╱────────
   │                           ╱
   │                        ╱
   │                     ╱
0.8│                  ╱
   │               ╱
   │            ╱
0.6│         ╱
   │      ╱
   │   ╱
0.4│ ╱
   │╱
0.2│
   │
0.0│────────
   └──────────────────────────────────────────► Input
   0.0  0.2  0.4  0.6  0.8  1.0

   easeInOutCubic(t):
   - Slow start (acceleration)
   - Fast middle (constant speed)
   - Slow end (deceleration)
   - Natural, comfortable motion
```

## Performance Timeline

```
Frame Timeline (60 FPS)
  │
  │ Frame 0:  ┌─ Lane Change Triggered
  │           │  progress = 0.00
  │           │  X = 0.0m (center)
  │           │
  │ Frame 10: │  progress = 0.20
  │           │  X = -0.7m
  │           │
  │ Frame 20: │  progress = 0.40
  │           │  X = -1.4m
  │           │
  │ Frame 25: │  progress = 0.50
  │           │  X = -1.75m (midpoint)
  │           │
  │ Frame 30: │  progress = 0.60
  │           │  X = -2.1m
  │           │
  │ Frame 40: │  progress = 0.80
  │           │  X = -2.8m
  │           │
  │ Frame 50: └─ Lane Change Complete
  │              progress = 1.00
  │              X = -3.5m (left)
  │
  ▼
  
Total Duration: 50 frames ÷ 60 FPS = 0.833 seconds
```

## Comparison: Old vs New Behavior

```
┌─────────────────────────────────────────────────────────────┐
│                    OLD BEHAVIOR ❌                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. Obstacle detected                                       │
│  2. Show alert: "Obstacle detected. Slow down."             │
│  3. Vehicle stops                                           │
│  4. Simulation RESTARTS                                     │
│  5. Vehicle returns to start                                │
│  6. User experience interrupted                             │
│  7. Unrealistic behavior                                    │
│                                                             │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    NEW BEHAVIOR ✅                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  1. Obstacle detected in current lane                       │
│  2. Scan all available lanes                                │
│  3. Select lane with fewest obstacles                       │
│  4. Show alert: "🔄 Obstacle detected. Changing lane."      │
│  5. Smooth animation to new lane (~0.83s)                   │
│  6. Continue driving forward                                │
│  7. NO RESTART - continuous operation                       │
│  8. Realistic, intelligent behavior                         │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

This visual guide provides a complete understanding of how the lane changing system works from detection to completion!
