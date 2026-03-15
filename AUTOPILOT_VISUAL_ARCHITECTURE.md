# 🎨 Autopilot System - Visual Architecture

## System Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     DASHBOARD DATA INPUT                        │
│  (Risk Level, Alertness, Speed, Traffic, Weather)              │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                  updateAutopilotScene(data)                     │
│  • Updates currentRiskLevel                                     │
│  • Updates currentAlertness                                     │
│  • Updates speed display                                        │
│  • Updates mode display                                         │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                   ANIMATION LOOP (60 FPS)                       │
│                      animate()                                  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                  updateVehicleBehavior()                        │
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ STEP 1: OBSTACLE DETECTION                                │ │
│  │ • Scan vehicles ahead (30m range)                         │ │
│  │ • Check pedestrians (10m radius)                          │ │
│  │ • Check traffic lights (20m range)                        │ │
│  │ • Calculate closest distance                              │ │
│  │ • Identify obstacle type                                  │ │
│  └───────────────────────────────────────────────────────────┘ │
│                             │                                   │
│                             ▼                                   │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ STEP 2: DETERMINE TARGET SPEED                            │ │
│  │ determineTargetSpeed()                                    │ │
│  │                                                           │ │
│  │ A. Base Speed (Risk Level)                                │ │
│  │    Risk 0: maxSpeed = 80 km/h                            │ │
│  │    Risk 1: maxSpeed = 60 km/h                            │ │
│  │    Risk 2: maxSpeed = 40 km/h                            │ │
│  │                                                           │ │
│  │ B. Alertness Adjustment                                   │ │
│  │    Alertness < 50%: maxSpeed = min(maxSpeed, 30)        │ │
│  │    Alertness < 70%: maxSpeed = min(maxSpeed, 50)        │ │
│  │                                                           │ │
│  │ C. Obstacle Adjustment                                    │ │
│  │    Distance < 8m:    targetSpeed = 0                     │ │
│  │    Distance 8-15m:   targetSpeed = 20                    │ │
│  │    Distance 15-22m:  targetSpeed = 40                    │ │
│  │    Distance > 22m:   targetSpeed = maxSpeed * 0.8        │ │
│  └───────────────────────────────────────────────────────────┘ │
│                             │                                   │
│                             ▼                                   │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ STEP 3: SMOOTH SPEED TRANSITION                           │ │
│  │ if (currentSpeed < targetSpeed)                           │ │
│  │     currentSpeed += 0.5  // Accelerate                    │ │
│  │ else                                                      │ │
│  │     currentSpeed -= 0.8  // Decelerate                    │ │
│  └───────────────────────────────────────────────────────────┘ │
│                             │                                   │
│                             ▼                                   │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │ STEP 4: SHOW ALERTS                                       │ │
│  │ showAutopilotAlert()                                      │ │
│  │                                                           │ │
│  │ if (distance < 8m):                                       │ │
│  │     "⚠️ Obstacle detected. Slow down." (DANGER)          │ │
│  │ if (distance < 15m):                                      │ │
│  │     "⚡ Vehicle ahead. Maintain safe distance." (WARNING) │ │
│  │ if (alertness < 50%):                                     │ │
│  │     "😴 Driver fatigue detected..." (DANGER)              │ │
│  │ if (alertness < 70%):                                     │ │
│  │     "⚠️ Low alertness. Stay focused." (WARNING)           │ │
│  └───────────────────────────────────────────────────────────┘ │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    VISUAL UPDATES                               │
│  • Update car position (lane discipline)                       │
│  • Update road animation (speed-based)                         │
│  • Update car glow color (risk-based)                          │
│  • Update lane colors (risk-based)                             │
│  • Animate vehicles and pedestrians                            │
│  • Render 3D scene                                             │
└─────────────────────────────────────────────────────────────────┘
```

## Obstacle Detection Visualization

```
                    DETECTION RANGE (30m)
        ◄─────────────────────────────────────────►
        
        ┌─────────────────────────────────────────┐
        │                                         │
        │         CRITICAL ZONE (< 8m)            │
        │              🚨 STOP                    │
        │  ┌───────────────────────────────────┐  │
        │  │                                   │  │
        │  │    SAFE ZONE (8-15m)              │  │
        │  │    ⚠️ SLOW DOWN                   │  │
        │  │  ┌─────────────────────────────┐  │  │
        │  │  │                             │  │  │
        │  │  │  CAUTION ZONE (15-22m)      │  │  │
        │  │  │  ⚡ REDUCE SPEED            │  │  │
        │  │  │  ┌───────────────────────┐  │  │  │
        │  │  │  │                       │  │  │  │
        │  │  │  │   NORMAL ZONE         │  │  │  │
        │  │  │  │   ✅ MAINTAIN SPEED   │  │  │  │
        │  │  │  │                       │  │  │  │
        │  │  │  │        🚗 (Car)       │  │  │  │
        │  │  │  │                       │  │  │  │
        │  │  │  └───────────────────────┘  │  │  │
        │  │  └─────────────────────────────┘  │  │
        │  └───────────────────────────────────┘  │
        └─────────────────────────────────────────┘

        Lane Width: 3.5m
        ◄──────────►
```

## Speed Control Decision Tree

```
                    START
                      │
                      ▼
            ┌─────────────────┐
            │  Get Risk Level │
            └────────┬─────────┘
                     │
         ┌───────────┼───────────┐
         │           │           │
         ▼           ▼           ▼
    Risk=0      Risk=1      Risk=2
    Max=80      Max=60      Max=40
         │           │           │
         └───────────┼───────────┘
                     │
                     ▼
            ┌─────────────────┐
            │ Check Alertness │
            └────────┬─────────┘
                     │
         ┌───────────┼───────────┐
         │           │           │
         ▼           ▼           ▼
    Alert>70%   50-70%      <50%
    Normal      Max=50      Max=30
         │           │           │
         └───────────┼───────────┘
                     │
                     ▼
            ┌─────────────────┐
            │ Check Obstacles │
            └────────┬─────────┘
                     │
         ┌───────────┼───────────┬───────────┐
         │           │           │           │
         ▼           ▼           ▼           ▼
      <8m        8-15m      15-22m       >22m
    Speed=0    Speed=20   Speed=40   Speed=Max*0.8
         │           │           │           │
         └───────────┼───────────┴───────────┘
                     │
                     ▼
            ┌─────────────────┐
            │  Target Speed   │
            │   Determined    │
            └────────┬─────────┘
                     │
                     ▼
            ┌─────────────────┐
            │ Smooth Transition│
            │  to Target Speed│
            └─────────────────┘
```

## Lane Discipline System

```
        LEFT LANE    CENTER LANE    RIGHT LANE
           │             │              │
           │             │              │
    ───────┼─────────────┼──────────────┼───────
           │             │              │
           │             │              │
    Position: -3.5m    0.0m          +3.5m
           │             │              │
           │             │              │
           │         ┌───┴───┐          │
           │         │  🚗   │          │  ← Car stays centered
           │         └───┬───┘          │
           │             │              │
           │             │              │
    ───────┼─────────────┼──────────────┼───────
           │             │              │
           │             │              │

    Smooth Positioning:
    targetX = carLanePosition * LANE_WIDTH
    car.position.x += (targetX - car.position.x) * 0.05
```

## Alert System Flow

```
┌─────────────────────────────────────────────────────────────┐
│                    ALERT TRIGGER                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
                ┌────────────────┐
                │ Check for      │
                │ Duplicate      │
                └────────┬───────┘
                         │
                    ┌────┴────┐
                    │         │
                    ▼         ▼
                 Exists    New Alert
                    │         │
                 Ignore       ▼
                         ┌─────────────┐
                         │ Create Alert│
                         │   Element   │
                         └──────┬──────┘
                                │
                                ▼
                         ┌─────────────┐
                         │ Apply Style │
                         │ & Animation │
                         └──────┬──────┘
                                │
                                ▼
                         ┌─────────────┐
                         │ Add to DOM  │
                         │ (Top-Center)│
                         └──────┬──────┘
                                │
                                ▼
                         ┌─────────────┐
                         │ Wait 3 sec  │
                         └──────┬──────┘
                                │
                                ▼
                         ┌─────────────┐
                         │ Fade Out &  │
                         │   Remove    │
                         └─────────────┘
```

## Visual Indicator States

```
┌─────────────────────────────────────────────────────────────┐
│                    CAR GLOW COLORS                          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Risk Level 0 (Low):                                        │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                                                     │   │
│  │              🚗 (Green Glow)                        │   │
│  │           ✨ 0x10B981 ✨                            │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  Risk Level 1 (Medium):                                     │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                                                     │   │
│  │              🚗 (Yellow Glow)                       │   │
│  │           ✨ 0xF59E0B ✨                            │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  Risk Level 2 (High):                                       │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                                                     │   │
│  │              🚗 (Red Glow)                          │   │
│  │           ✨ 0xEF4444 ✨                            │   │
│  │                                                     │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Mode Display States

```
┌──────────────────────────────────────────────────────────┐
│                   DRIVING MODES                          │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  Normal Mode                                             │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Conditions: Risk=0, Alert>70%, No obstacles        │ │
│  │ Display: "Normal Mode"                             │ │
│  │ Border: Green                                      │ │
│  └────────────────────────────────────────────────────┘ │
│                                                          │
│  Adaptive Cruise Mode                                    │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Conditions: Obstacle detected                      │ │
│  │ Display: "🚗 Adaptive Cruise"                      │ │
│  │ Border: Yellow                                     │ │
│  └────────────────────────────────────────────────────┘ │
│                                                          │
│  Caution Mode                                            │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Conditions: Risk=2 OR Alert<50%                    │ │
│  │ Display: "⚠️ Caution Mode"                         │ │
│  │ Border: Red                                        │ │
│  └────────────────────────────────────────────────────┘ │
│                                                          │
│  Slow Mode                                               │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Conditions: Speed < 30 km/h                        │ │
│  │ Display: "🐢 Slow Mode"                            │ │
│  │ Border: Orange                                     │ │
│  └────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

## Data Integration

```
┌─────────────────────────────────────────────────────────────┐
│                  DASHBOARD API (/api/data)                  │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
              ┌──────────────────────┐
              │   JSON Response      │
              ├──────────────────────┤
              │ • risk.level (0-2)   │
              │ • risk.score (0-100) │
              │ • driver.alertness   │
              │ • driving.speed      │
              │ • driving.traffic    │
              └──────────┬───────────┘
                         │
                         ▼
              ┌──────────────────────┐
              │ updateAutopilotScene │
              └──────────┬───────────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ▼               ▼               ▼
    Update Risk    Update Alert    Update Speed
    Level (0-2)    (0-100%)        Display
         │               │               │
         └───────────────┼───────────────┘
                         │
                         ▼
              ┌──────────────────────┐
              │  Vehicle Behavior    │
              │    Adjustment        │
              └──────────────────────┘
```

## Performance Metrics

```
┌─────────────────────────────────────────────────────────────┐
│                   PERFORMANCE PROFILE                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Frame Rate:           60 FPS (constant)                    │
│  Update Frequency:     Every frame (~16ms)                  │
│  API Polling:          Every 2 seconds                      │
│  Alert Duration:       3 seconds                            │
│  Speed Transition:     Smooth (0.5 accel / 0.8 decel)      │
│  Lane Adjustment:      Gradual (5% per frame)               │
│                                                             │
│  CPU Usage:            Low (~5-10%)                         │
│  Memory Usage:         Stable (~50MB)                       │
│  GPU Usage:            Moderate (Three.js rendering)        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

This visual architecture provides a complete overview of how the intelligent autopilot system works, from data input to visual output.
