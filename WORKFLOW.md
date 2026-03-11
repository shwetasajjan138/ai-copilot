# System Workflow & Flowcharts

## 🔄 Main System Loop

```
START
  ↓
┌─────────────────────────────────────┐
│  Initialize System Components       │
│  - Load AI Model                    │
│  - Initialize Camera (optional)     │
│  - Setup Dashboard                  │
└──────────────┬──────────────────────┘
               ↓
┌──────────────────────────────────────┐
│  MAIN LOOP (Every 2-3 seconds)      │
└──────────────┬───────────────────────┘
               ↓
       ┌───────────────┐
       │ STEP 1:       │
       │ Collect Data  │
       └───────┬───────┘
               ↓
    ┌──────────────────────┐
    │ - Vehicle Speed      │
    │ - Weather Condition  │
    │ - Traffic Density    │
    │ - Road Type          │
    └──────────┬───────────┘
               ↓
       ┌───────────────┐
       │ STEP 2:       │
       │ Monitor Driver│
       └───────┬───────┘
               ↓
    ┌──────────────────────┐
    │ - Capture Frame      │
    │ - Detect Face        │
    │ - Track Eyes         │
    │ - Detect Yawning     │
    │ - Calculate Alertness│
    └──────────┬───────────┘
               ↓
       ┌───────────────┐
       │ STEP 3:       │
       │ Analyze Risk  │
       └───────┬───────┘
               ↓
    ┌──────────────────────┐
    │ - Prepare Features   │
    │ - Run AI Model       │
    │ - Calculate Score    │
    │ - Identify Factors   │
    └──────────┬───────────┘
               ↓
       ┌───────────────────┐
       │ STEP 4:           │
       │ Generate Advice   │
       └───────┬───────────┘
               ↓
    ┌──────────────────────┐
    │ - Create Recommendations│
    │ - Suggest Actions    │
    │ - Calculate Safe Speed│
    │ - Suggest Mode       │
    └──────────┬───────────┘
               ↓
       ┌───────────────┐
       │ STEP 5:       │
       │ Display Results│
       └───────┬───────┘
               ↓
    ┌──────────────────────┐
    │ - Update Dashboard   │
    │ - Show Metrics       │
    │ - Display Alerts     │
    │ - Update Charts      │
    └──────────┬───────────┘
               ↓
       ┌───────────────┐
       │ Wait for      │
       │ Refresh       │
       └───────┬───────┘
               ↓
               │
       ┌───────┴───────┐
       │ Auto Refresh? │
       └───────┬───────┘
               ↓
          YES  │  NO
       ┌───────┴───────┐
       ↓               ↓
   Loop Back      Wait for User
       ↑               ↓
       └───────────────┘
```

---

## 🎯 Risk Analysis Decision Tree

```
                    START
                      ↓
            ┌─────────────────┐
            │ Collect All Data│
            └────────┬────────┘
                     ↓
        ┌────────────────────────┐
        │ Calculate Risk Score   │
        │ (0-100)                │
        └────────┬───────────────┘
                 ↓
    ┌────────────────────────────┐
    │ Speed > 120 km/h?          │
    └────┬───────────────┬───────┘
         YES             NO
         ↓               ↓
    Add 30 points    Speed > 100?
                         ↓
                    YES  │  NO
                         ↓
                    Add 15 pts
                         ↓
    ┌────────────────────────────┐
    │ Weather = Rain/Fog/Snow?   │
    └────┬───────────────┬───────┘
         YES             NO
         ↓               ↓
    Add 20 points    Continue
         ↓               ↓
    ┌────────────────────────────┐
    │ Traffic > 70%?             │
    └────┬───────────────┬───────┘
         YES             NO
         ↓               ↓
    Add 15 points    Continue
         ↓               ↓
    ┌────────────────────────────┐
    │ Fatigue Detected?          │
    └────┬───────────────┬───────┘
         YES             NO
         ↓               ↓
    Add 35 points    Alertness < 50?
                         ↓
                    YES  │  NO
                         ↓
                    Add 30 pts
                         ↓
    ┌────────────────────────────┐
    │ Total Risk Score           │
    └────────┬───────────────────┘
             ↓
    ┌────────────────────────────┐
    │ Score >= 60?               │
    └────┬───────────────┬───────┘
         YES             NO
         ↓               ↓
    🔴 HIGH RISK    Score >= 30?
         ↓               ↓
         │          YES  │  NO
         │               ↓
         │          🟡 MEDIUM RISK
         │               ↓
         │               │
         │          🟢 LOW RISK
         ↓               ↓
    ┌────────────────────────────┐
    │ Generate Recommendations   │
    └────────────────────────────┘
```

---

## 👁️ Fatigue Detection Flow

```
                START
                  ↓
        ┌─────────────────┐
        │ Camera Enabled? │
        └────┬────────┬───┘
             YES      NO
             ↓        ↓
    ┌────────────┐   ┌──────────────┐
    │ Capture    │   │ Use Simulated│
    │ Frame      │   │ Data         │
    └─────┬──────┘   └──────┬───────┘
          ↓                 ↓
    ┌────────────┐          │
    │ Convert to │          │
    │ Grayscale  │          │
    └─────┬──────┘          │
          ↓                 │
    ┌────────────┐          │
    │ Detect Face│          │
    └─────┬──────┘          │
          ↓                 │
    Face Found?             │
          ↓                 │
     YES  │  NO             │
          ↓                 │
    ┌────────────┐          │
    │ Extract ROI│          │
    └─────┬──────┘          │
          ↓                 │
    ┌────────────┐          │
    │ Detect Eyes│          │
    └─────┬──────┘          │
          ↓                 │
    Eyes < 2?               │
          ↓                 │
     YES  │  NO             │
          ↓                 │
    Increment Counter       │
          ↓                 │
    Counter > 15?           │
          ↓                 │
     YES  │  NO             │
          ↓                 │
    👁️ EYES CLOSED         │
          ↓                 │
    ┌────────────┐          │
    │ Detect     │          │
    │ Mouth      │          │
    └─────┬──────┘          │
          ↓                 │
    Mouth Open?             │
          ↓                 │
     YES  │  NO             │
          ↓                 │
    Increment Counter       │
          ↓                 │
    Counter > 20?           │
          ↓                 │
     YES  │  NO             │
          ↓                 │
    🥱 YAWNING              │
          ↓                 │
          └─────────────────┘
                  ↓
        ┌─────────────────┐
        │ Calculate       │
        │ Alertness Score │
        └────────┬────────┘
                 ↓
        ┌─────────────────┐
        │ Score = 100     │
        │ - Eye Penalty   │
        │ - Yawn Penalty  │
        └────────┬────────┘
                 ↓
        ┌─────────────────┐
        │ Return Results  │
        └─────────────────┘
```

---

## 🚦 Recommendation Generation Flow

```
            START
              ↓
    ┌─────────────────┐
    │ Receive Risk    │
    │ Analysis        │
    └────────┬────────┘
             ↓
    ┌─────────────────┐
    │ Risk Level?     │
    └────┬────────────┘
         ↓
    ┌────┴────┬────────┬────────┐
    │         │        │        │
  HIGH      MEDIUM    LOW      │
    ↓         ↓        ↓        │
    │         │        │        │
┌───────┐ ┌───────┐ ┌───────┐  │
│⚠️ CRIT│ │⚡ WARN│ │✓ SAFE │  │
└───┬───┘ └───┬───┘ └───┬───┘  │
    │         │        │        │
    ↓         ↓        ↓        │
┌─────────────────────────────┐ │
│ Check Specific Factors      │ │
└────────┬────────────────────┘ │
         ↓                      │
    ┌────────────┐              │
    │ Fatigue?   │              │
    └────┬───────┘              │
         YES                    │
         ↓                      │
    "Pull over immediately"     │
         ↓                      │
    ┌────────────┐              │
    │ High Speed?│              │
    └────┬───────┘              │
         YES                    │
         ↓                      │
    "Reduce speed"              │
         ↓                      │
    ┌────────────┐              │
    │ Bad Weather│              │
    └────┬───────┘              │
         YES                    │
         ↓                      │
    "Switch to safe mode"       │
         ↓                      │
    ┌────────────┐              │
    │ High Traffic│             │
    └────┬───────┘              │
         YES                    │
         ↓                      │
    "Maintain distance"         │
         ↓                      │
         └──────────────────────┘
                  ↓
        ┌─────────────────┐
        │ Calculate Safe  │
        │ Speed           │
        └────────┬────────┘
                 ↓
        Risk = HIGH?
                 ↓
            YES  │  NO
                 ↓
        Speed * 0.6  Speed * 0.8
                 ↓
        ┌─────────────────┐
        │ Suggest Mode    │
        └────────┬────────┘
                 ↓
        Risk = HIGH?
                 ↓
            YES  │  NO
                 ↓
        Safe Mode    Normal/Eco
                 ↓
        ┌─────────────────┐
        │ Compile Actions │
        └────────┬────────┘
                 ↓
        ┌─────────────────┐
        │ Return          │
        │ Recommendations │
        └─────────────────┘
```

---

## 📊 Data Flow Architecture

```
┌─────────────────────────────────────────────────────┐
│                   USER INTERFACE                     │
│              (Streamlit Dashboard)                   │
└───────────────────┬─────────────────────────────────┘
                    ↓
        ┌───────────────────────┐
        │   Session State       │
        │   - History           │
        │   - Camera Status     │
        │   - Settings          │
        └───────────┬───────────┘
                    ↓
┌───────────────────────────────────────────────────────┐
│              APPLICATION LAYER                        │
├───────────────────────────────────────────────────────┤
│                                                       │
│  ┌──────────────┐  ┌──────────────┐                 │
│  │ Data         │  │ Driver       │                 │
│  │ Collector    │  │ Monitor      │                 │
│  └──────┬───────┘  └──────┬───────┘                 │
│         │                 │                          │
│         ↓                 ↓                          │
│  ┌──────────────────────────────┐                   │
│  │     Risk Analyzer            │                   │
│  │     (AI Model)               │                   │
│  └──────────────┬───────────────┘                   │
│                 ↓                                    │
│  ┌──────────────────────────────┐                   │
│  │     Decision Agent           │                   │
│  └──────────────┬───────────────┘                   │
│                                                       │
└───────────────────┬───────────────────────────────────┘
                    ↓
┌───────────────────────────────────────────────────────┐
│                DATA LAYER                             │
├───────────────────────────────────────────────────────┤
│                                                       │
│  ┌──────────────┐  ┌──────────────┐                 │
│  │ Training     │  │ Trained      │                 │
│  │ Data (CSV)   │  │ Model (PKL)  │                 │
│  └──────────────┘  └──────────────┘                 │
│                                                       │
└───────────────────────────────────────────────────────┘
                    ↓
┌───────────────────────────────────────────────────────┐
│              EXTERNAL SOURCES                         │
├───────────────────────────────────────────────────────┤
│                                                       │
│  ┌──────────────┐  ┌──────────────┐                 │
│  │ Webcam       │  │ Weather API  │                 │
│  │ (Optional)   │  │ (Optional)   │                 │
│  └──────────────┘  └──────────────┘                 │
│                                                       │
└───────────────────────────────────────────────────────┘
```

---

## 🔄 User Interaction Flow

```
    USER OPENS BROWSER
           ↓
    ┌──────────────┐
    │ Dashboard    │
    │ Loads        │
    └──────┬───────┘
           ↓
    ┌──────────────┐
    │ See Initial  │
    │ Data         │
    └──────┬───────┘
           ↓
    ┌──────────────────┐
    │ User Actions:    │
    ├──────────────────┤
    │ 1. Enable Camera │
    │ 2. Adjust Rate   │
    │ 3. Watch Metrics │
    │ 4. Read Alerts   │
    │ 5. Execute Actions│
    └──────┬───────────┘
           ↓
    ┌──────────────────┐
    │ System Responds: │
    ├──────────────────┤
    │ 1. Updates Data  │
    │ 2. Shows Alerts  │
    │ 3. Charts Update │
    │ 4. Actions Run   │
    └──────┬───────────┘
           ↓
    ┌──────────────┐
    │ Continuous   │
    │ Monitoring   │
    └──────┬───────┘
           ↓
    ┌──────────────┐
    │ User Stops   │
    │ (Ctrl+C)     │
    └──────────────┘
```

---

## 🎯 Quick Decision Matrix

```
┌─────────────────────────────────────────────────────────┐
│              RISK DECISION MATRIX                       │
├─────────────┬──────────────┬──────────────┬────────────┤
│  Condition  │  Low Risk    │ Medium Risk  │ High Risk  │
├─────────────┼──────────────┼──────────────┼────────────┤
│ Speed       │ < 100 km/h   │ 100-120 km/h │ > 120 km/h │
│ Weather     │ Clear/Cloudy │ Rain         │ Fog/Snow   │
│ Traffic     │ < 40%        │ 40-70%       │ > 70%      │
│ Alertness   │ > 70%        │ 50-70%       │ < 50%      │
│ Fatigue     │ No           │ Mild         │ Yes        │
├─────────────┼──────────────┼──────────────┼────────────┤
│ Action      │ Continue     │ Caution      │ Stop/Reduce│
│ Mode        │ Normal       │ Eco          │ Safe       │
│ Speed Adj   │ None         │ -20%         │ -40%       │
└─────────────┴──────────────┴──────────────┴────────────┘
```

---

## 📈 System State Diagram

```
    ┌─────────────┐
    │   IDLE      │
    │  (Startup)  │
    └──────┬──────┘
           ↓
    ┌─────────────┐
    │ INITIALIZING│
    │ - Load Model│
    │ - Setup UI  │
    └──────┬──────┘
           ↓
    ┌─────────────┐
    │  MONITORING │◄──────┐
    │  (Active)   │       │
    └──────┬──────┘       │
           ↓              │
    ┌─────────────┐       │
    │ ANALYZING   │       │
    │ - Collect   │       │
    │ - Detect    │       │
    │ - Predict   │       │
    └──────┬──────┘       │
           ↓              │
    ┌─────────────┐       │
    │ RECOMMENDING│       │
    │ - Generate  │       │
    │ - Display   │       │
    └──────┬──────┘       │
           ↓              │
    ┌─────────────┐       │
    │  WAITING    │       │
    │ (Refresh)   │───────┘
    └──────┬──────┘
           ↓
    ┌─────────────┐
    │  STOPPED    │
    │  (Exit)     │
    └─────────────┘
```

---

This visual guide helps understand how data flows through the system and how decisions are made at each step.
