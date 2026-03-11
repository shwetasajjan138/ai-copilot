# AI Co-Pilot: System Architecture Documentation

## Overview
The AI Co-Pilot is a modular, real-time driving assistance system that combines computer vision, machine learning, and decision-making algorithms to enhance driving safety.

## System Architecture

### 1. Presentation Layer
**Component**: Streamlit Dashboard (app.py)
- **Purpose**: User interface and visualization
- **Features**:
  - Real-time metrics display
  - Risk assessment visualization
  - Historical data charts
  - Camera feed display
  - Interactive controls
- **Technology**: Streamlit, Plotly

### 2. Application Layer

#### 2.1 Data Collection Module
**File**: modules/data_collection.py
**Class**: DataCollector

**Responsibilities**:
- Simulate vehicle speed (0-140 km/h)
- Fetch/simulate weather conditions
- Calculate traffic density based on time
- Determine road type

**Data Flow**:
```
External APIs → DataCollector → Driving Parameters
     ↓
Simulated Data → DataCollector → Driving Parameters
```

**Output Format**:
```python
{
    'speed': float,
    'weather': str,
    'traffic_density': float,
    'road_type': str,
    'timestamp': datetime
}
```

#### 2.2 Driver Monitoring Module
**File**: modules/driver_monitoring.py
**Class**: DriverMonitor

**Responsibilities**:
- Capture webcam frames
- Detect faces using Haar Cascades
- Monitor eye closure
- Detect yawning
- Calculate alertness score

**Computer Vision Pipeline**:
```
Webcam → Frame Capture → Grayscale Conversion
    ↓
Face Detection → ROI Extraction
    ↓
Eye Detection → Closure Tracking
    ↓
Mouth Detection → Yawn Detection
    ↓
Alertness Score Calculation
```

**Algorithms**:
- Face Detection: Haar Cascade Classifier
- Eye Detection: Haar Cascade Classifier
- Fatigue Scoring: Frame-based threshold system

**Output Format**:
```python
{
    'fatigue_detected': bool,
    'eyes_closed': bool,
    'yawn_detected': bool,
    'alertness_score': float (0-100)
}
```

#### 2.3 Risk Analysis Module
**File**: modules/risk_analysis.py
**Class**: RiskAnalyzer

**Responsibilities**:
- Load trained ML model
- Encode categorical features
- Prepare feature vectors
- Predict risk levels
- Identify risk factors

**ML Pipeline**:
```
Input Features → Feature Engineering → Model Prediction
    ↓
[speed, weather, traffic, road_type, alertness]
    ↓
Encoding & Normalization
    ↓
Random Forest Classifier
    ↓
Risk Level (0: Low, 1: Medium, 2: High)
```

**Feature Engineering**:
- Weather Encoding: Clear=0, Cloudy=1, Rain=2, Fog=3, Snow=4
- Road Type Encoding: Highway=0, City=1, Rural=2
- Alertness Score: Direct numerical value (0-100)

**Risk Calculation**:
- **Rule-based** (fallback):
  - Speed > 120: +30 points
  - Adverse weather: +20 points
  - High traffic: +15 points
  - Fatigue detected: +35 points
  
- **ML-based** (primary):
  - Random Forest with 100 estimators
  - Trained on 1000 synthetic samples
  - 3-class classification

**Output Format**:
```python
{
    'risk_level': int (0-2),
    'risk_score': float (0-100),
    'risk_factors': list[str]
}
```

#### 2.4 Decision Agent Module
**File**: modules/decision_agent.py
**Class**: DecisionAgent

**Responsibilities**:
- Generate contextual recommendations
- Calculate safe speeds
- Suggest driving modes
- Simulate vehicle actions

**Decision Logic**:
```
Risk Analysis → Decision Rules → Recommendations
    ↓
High Risk (2):
  - Emergency stop
  - Reduce speed 40%
  - Safe mode
  - Alternate route

Medium Risk (1):
  - Moderate speed 20%
  - Increase distance
  - Take break soon

Low Risk (0):
  - Maintain current
  - General tips
```

**Action Simulation**:
- Speed reduction
- Mode switching (Normal/Eco/Safe)
- Distance adjustment
- Emergency protocols

**Output Format**:
```python
{
    'recommendations': list[str],
    'actions': list[str],
    'suggested_speed': float,
    'suggested_mode': str
}
```

### 3. Data Layer

#### 3.1 Training Data
**File**: data/training_data.csv
**Format**: CSV with columns:
- speed (float)
- weather_encoded (int)
- traffic_density (float)
- road_type_encoded (int)
- alertness_score (float)
- risk_level (int)

**Generation**: Synthetic data with realistic distributions

#### 3.2 Model Storage
**File**: models/risk_model.pkl
**Format**: Pickled scikit-learn RandomForestClassifier
**Size**: ~1-5 MB depending on training

## Data Flow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    User Interface (Streamlit)                │
│  - Metrics Display  - Charts  - Controls  - Alerts          │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     Main Application Loop                    │
│  1. Collect Data  2. Monitor Driver  3. Analyze Risk        │
│  4. Generate Recommendations  5. Display Results            │
└─┬─────────────┬─────────────┬─────────────┬────────────────┘
  │             │             │             │
  ▼             ▼             ▼             ▼
┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────────┐
│  Data   │ │ Driver  │ │  Risk   │ │  Decision   │
│Collector│ │ Monitor │ │Analyzer │ │   Agent     │
└────┬────┘ └────┬────┘ └────┬────┘ └──────┬──────┘
     │           │           │             │
     ▼           ▼           ▼             ▼
┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────────┐
│Simulated│ │ Webcam  │ │   ML    │ │Recommendation│
│  Data   │ │  Feed   │ │  Model  │ │    Rules    │
└─────────┘ └─────────┘ └─────────┘ └─────────────┘
```

## Component Interaction Sequence

```
1. User starts application
   ↓
2. Streamlit initializes dashboard
   ↓
3. Modules are loaded (cached)
   ↓
4. Main loop begins:
   
   a. DataCollector.collect_all_data()
      → Returns driving parameters
   
   b. DriverMonitor.detect_fatigue(frame)
      → Returns fatigue status
   
   c. RiskAnalyzer.analyze_risk(driving_data, fatigue_data)
      → Returns risk assessment
   
   d. DecisionAgent.generate_recommendations(risk_analysis, ...)
      → Returns recommendations
   
   e. Dashboard displays all results
   
   f. Wait for refresh interval
   
   g. Repeat from step 4a
```

## Technology Stack Details

### Frontend
- **Streamlit**: Web framework for Python
- **Plotly**: Interactive visualizations
- **HTML/CSS**: Embedded in Streamlit

### Backend
- **Python 3.8+**: Core language
- **NumPy**: Numerical computations
- **Pandas**: Data manipulation

### Computer Vision
- **OpenCV**: Image processing and face detection
- **Haar Cascades**: Pre-trained classifiers

### Machine Learning
- **Scikit-learn**: ML framework
- **Random Forest**: Classification algorithm
- **Pickle**: Model serialization

### APIs & External
- **Requests**: HTTP client for weather API
- **OpenWeatherMap**: Weather data (optional)

## Performance Characteristics

### Latency
- Data Collection: <10ms
- Driver Monitoring: 50-100ms (with camera)
- Risk Analysis: <5ms
- Decision Generation: <5ms
- Total Loop: ~100-150ms

### Resource Usage
- CPU: Low (5-15% on modern processors)
- Memory: ~200-300 MB
- Camera: 640x480 @ 30fps (if enabled)

### Scalability
- Single user application
- Can be extended for multi-user with proper architecture

## Security Considerations

1. **Data Privacy**:
   - No data stored permanently
   - Camera feed not recorded
   - All processing local

2. **API Security**:
   - API keys in config file (not committed)
   - Timeout protection
   - Fallback to simulation

3. **Input Validation**:
   - All inputs validated
   - Safe defaults for missing data

## Extension Points

1. **New Data Sources**:
   - Add methods to DataCollector
   - Integrate GPS, accelerometer, etc.

2. **Enhanced ML Models**:
   - Replace RandomForest with deep learning
   - Add more features
   - Real-time learning

3. **Additional Sensors**:
   - Heart rate monitoring
   - Steering wheel sensors
   - Environmental sensors

4. **Cloud Integration**:
   - Store historical data
   - Fleet management
   - Remote monitoring

## Deployment Architecture

### Local Deployment (Current)
```
User Machine
├── Python Runtime
├── Streamlit Server (localhost:8501)
├── Webcam (optional)
└── Local Storage (models, data)
```

### Cloud Deployment (Future)
```
Cloud Server (AWS/Azure/GCP)
├── Streamlit App
├── Load Balancer
├── Database (PostgreSQL)
├── Object Storage (S3)
└── ML Model Serving
```

## Error Handling

1. **Camera Unavailable**: Falls back to simulation
2. **Model Missing**: Uses rule-based system
3. **API Timeout**: Uses simulated weather
4. **Invalid Data**: Uses safe defaults

## Testing Strategy

1. **Unit Tests**: Each module independently
2. **Integration Tests**: Module interactions
3. **System Tests**: End-to-end scenarios
4. **Performance Tests**: Latency and resource usage

## Maintenance

1. **Model Retraining**: Run train_model.py periodically
2. **Dependency Updates**: Update requirements.txt
3. **Configuration**: Modify config.py for thresholds
4. **Logs**: Check Streamlit logs for errors
