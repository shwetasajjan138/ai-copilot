# 🎤 Voice Assistant - Complete Guide

## ✅ Voice Assistant Now Integrated with Real-Time Data!

Your AI Co-Pilot voice assistant can now access and respond with actual dashboard data.

---

## 🎯 Supported Voice Commands

### 1. **Start/Stop Monitoring**
**Commands:**
- "Start monitoring"
- "Stop monitoring"

**Response:**
- "Monitoring started. Drive safely."
- "Monitoring stopped."

---

### 2. **Risk Score Query**
**Commands:**
- "What is the current risk score?"
- "What is the risk level?"
- "Tell me about the risk"

**Response:**
- "The current risk score is 45. Risk level is Medium. Driving conditions are moderate."

**Data Used:**
- `risk_analysis['risk_score']`
- `risk_analysis['risk_level']`

---

### 3. **Vehicle Speed Query**
**Commands:**
- "What is the vehicle speed?"
- "How fast am I going?"
- "What is my speed?"

**Response:**
- "The vehicle speed is 85 kilometers per hour. Speed is fast."

**Data Used:**
- `driving_data['speed']`

**Speed Status:**
- > 100 km/h: "very fast"
- > 80 km/h: "fast"
- ≤ 80 km/h: "normal"

---

### 4. **Traffic Query**
**Commands:**
- "How is the traffic?"
- "What is the traffic condition?"
- "Tell me about traffic"

**Response:**
- "The current traffic density is 65 percent. Traffic level is Medium."

**Data Used:**
- `driving_data['traffic_density']`
- `driving_data['traffic_level']`

---

### 5. **Weather Query**
**Commands:**
- "What is the weather?"
- "What is the weather condition?"
- "How is the temperature?"

**Response:**
- "The weather condition is Clear with temperature 28 degrees celsius."

**Data Used:**
- `driving_data['weather']`
- `driving_data['temperature']`

---

### 6. **Driver Alertness Query**
**Commands:**
- "What is the driver alertness level?"
- "Am I alert?"
- "Check my alertness"
- "Am I drowsy?"

**Response:**
- "The driver alertness level is 72 percent. You are alert and focused."

**Data Used:**
- `fatigue_data['alertness_score']`
- `fatigue_data['fatigue_detected']`

**Alertness Status:**
- > 75%: "alert and focused"
- > 50%: "moderate"
- ≤ 50%: "showing signs of fatigue"

---

### 7. **System Status Query**
**Commands:**
- "Give me a status report"
- "What is the system status?"
- "Give me a summary"

**Response:**
- "System status: Speed 85 kilometers per hour. Risk score 45. Alertness 72 percent. All systems operational."

**Data Used:**
- All dashboard data combined

---

### 8. **Help Query**
**Commands:**
- "Help"
- "What can you do?"
- "List commands"

**Response:**
- "You can ask about risk score, vehicle speed, traffic conditions, weather, driver alertness, or system status."

---

## 🔧 Implementation Details

### Frontend (JavaScript)

The voice assistant is implemented in `static/js/script.js`:

```javascript
class VoiceAssistant {
    handleCommand(command) {
        // Fetch real-time data from API
        fetch(`/api/data?city=${window.currentDistrict}`)
            .then(res => res.json())
            .then(data => {
                const response = this.processCommand(command, data);
                this.speak(response);
            });
    }
    
    processCommand(command, data) {
        // Process command with real data
        if (command.includes('risk score')) {
            return `The current risk score is ${data.risk.score}...`;
        }
        // ... more commands
    }
}
```

**Features:**
- ✅ Real-time data fetching
- ✅ Intelligent command processing
- ✅ Natural language responses
- ✅ Error handling with fallbacks

---

### Backend (Python)

Voice assistant module in `modules/voice_assistant.py`:

```python
class VoiceAssistant:
    def process_command(self, command, risk_analysis, driving_data, fatigue_data):
        """Process command with real-time data"""
        if 'risk score' in command:
            risk_score = round(risk_analysis['risk_score'], 1)
            return f"The current risk score is {risk_score}..."
        # ... more commands
```

**Features:**
- ✅ Server-side processing
- ✅ pyttsx3 text-to-speech
- ✅ Speech recognition support
- ✅ Continuous listening mode

---

### API Endpoint

New endpoint in `app.py`:

```python
@app.route('/api/voice_command', methods=['POST'])
def process_voice_command():
    """Process voice command with real-time data"""
    command = request.json.get('command')
    
    # Get current data
    driving_data = data_collector.collect_all_data(city)
    fatigue_data = driver_monitor.detect_fatigue(frame)
    risk_data = risk_analyzer.analyze_risk(driving_data, fatigue_data)
    
    # Process command
    response = process_command_logic(command, risk_data, driving_data, fatigue_data)
    
    return jsonify({'response': response})
```

---

## 🚀 How to Use

### Method 1: Browser Voice Assistant (Recommended)

1. **Open Dashboard**
   ```
   http://127.0.0.1:5000/dashboard
   ```

2. **Click Microphone Button** (bottom-right corner)

3. **Allow Microphone Access** when prompted

4. **Speak Your Command**
   - Wait for "Listening" confirmation
   - Speak clearly: "What is the current risk score?"

5. **Hear Response**
   - Assistant speaks the answer with real data

**Browser Support:**
- ✅ Chrome 90+ (Best)
- ✅ Edge 90+ (Best)
- ⚠️ Firefox 88+ (Limited)
- ⚠️ Safari 14+ (Limited)

---

### Method 2: Python Voice Assistant

```python
from modules.voice_assistant import VoiceAssistant

# Initialize
assistant = VoiceAssistant()

# Get current data
risk_analysis = {'risk_score': 45, 'risk_level': 'Medium'}
driving_data = {'speed': 85, 'weather': 'Clear', 'traffic_density': 65}
fatigue_data = {'alertness_score': 72, 'fatigue_detected': False}

# Process command
command = "What is the current risk score?"
response = assistant.process_command(command, risk_analysis, driving_data, fatigue_data)

# Speak response
assistant.speak(response)
```

---

### Method 3: API Call

```javascript
// Send voice command to API
fetch('/api/voice_command', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
        command: 'What is the current risk score?',
        city: 'Hubballi'
    })
})
.then(res => res.json())
.then(data => {
    console.log(data.response);
    // Speak response
    const utterance = new SpeechSynthesisUtterance(data.response);
    speechSynthesis.speak(utterance);
});
```

---

## 📊 Data Flow

```
User Voice Command
    ↓
Speech Recognition (Web Speech API / SpeechRecognition)
    ↓
Command Processing (processCommand function)
    ↓
Fetch Real-Time Data (/api/data endpoint)
    ↓
├─ data_collection.py → driving_data
├─ driver_monitoring.py → fatigue_data
└─ risk_analysis.py → risk_analysis
    ↓
Generate Intelligent Response
    ↓
Text-to-Speech (SpeechSynthesis / pyttsx3)
    ↓
User Hears Response
```

---

## 🎨 Example Conversations

### Conversation 1: Risk Check
```
User: "What is the current risk score?"
Assistant: "The current risk score is 45. Risk level is Medium. Driving conditions are moderate."

User: "What is my speed?"
Assistant: "The vehicle speed is 85 kilometers per hour. Speed is fast."

User: "How is the traffic?"
Assistant: "The current traffic density is 65 percent. Traffic level is Medium."
```

### Conversation 2: Safety Check
```
User: "Am I alert?"
Assistant: "The driver alertness level is 72 percent. You are alert and focused."

User: "What is the weather?"
Assistant: "The weather condition is Clear with temperature 28 degrees celsius."

User: "Give me a status report"
Assistant: "System status: Speed 85 kilometers per hour. Risk score 45. Alertness 72 percent. All systems operational."
```

---

## 🔧 Customization

### Add New Commands

**JavaScript (script.js):**
```javascript
processCommand(command, data) {
    // Add new command
    if (cmd.includes('fuel') || cmd.includes('gas')) {
        return `Fuel level is ${data.fuel_level} percent.`;
    }
}
```

**Python (voice_assistant.py):**
```python
def process_command(self, command, risk_analysis, driving_data, fatigue_data):
    # Add new command
    if 'fuel' in cmd or 'gas' in cmd:
        fuel_level = driving_data.get('fuel_level', 0)
        return f"Fuel level is {fuel_level} percent."
```

---

### Adjust Voice Settings

**JavaScript:**
```javascript
speak(text) {
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.rate = 1.0;    // Speed (0.1 to 10)
    utterance.pitch = 1.0;   // Pitch (0 to 2)
    utterance.volume = 1.0;  // Volume (0 to 1)
    speechSynthesis.speak(utterance);
}
```

**Python:**
```python
def __init__(self):
    self.engine = pyttsx3.init()
    self.engine.setProperty('rate', 150)    # Speed
    self.engine.setProperty('volume', 0.9)  # Volume
```

---

## 🐛 Troubleshooting

### Issue 1: "Unable to fetch data"
**Cause:** API endpoint not responding  
**Solution:**
- Check if Flask app is running
- Verify `/api/data` endpoint works
- Check browser console for errors

### Issue 2: Voice not recognized
**Cause:** Microphone not working  
**Solution:**
- Allow microphone permissions in browser
- Check system microphone settings
- Speak clearly and wait for "Listening"

### Issue 3: No voice output
**Cause:** Text-to-speech not working  
**Solution:**
- Check system volume
- Try different browser (Chrome/Edge)
- Verify SpeechSynthesis API support

### Issue 4: Wrong data in response
**Cause:** Data not updating  
**Solution:**
- Check dashboard is updating (every 2 seconds)
- Verify API returns correct data
- Clear browser cache

---

## 📊 Testing Commands

Run this test script:

```python
# test_voice_assistant.py
from modules.voice_assistant import VoiceAssistant

assistant = VoiceAssistant()

# Test data
risk_analysis = {'risk_score': 45, 'risk_level': 'Medium'}
driving_data = {'speed': 85, 'weather': 'Clear', 'traffic_density': 65, 'temperature': 28}
fatigue_data = {'alertness_score': 72, 'fatigue_detected': False}

# Test commands
commands = [
    "What is the current risk score?",
    "What is the vehicle speed?",
    "How is the traffic?",
    "What is the weather?",
    "What is the driver alertness level?",
    "Give me a status report"
]

for cmd in commands:
    print(f"\nCommand: {cmd}")
    response = assistant.process_command(cmd, risk_analysis, driving_data, fatigue_data)
    print(f"Response: {response}")
```

---

## ✅ Success Criteria

Your voice assistant is working correctly if:

- [x] Microphone button responds to clicks
- [x] "Listening" message appears
- [x] Commands are recognized
- [x] Responses include real dashboard data
- [x] Numbers match dashboard display
- [x] Voice output is clear
- [x] All 7 command types work
- [x] Error handling works (fallback responses)

---

## 🎉 Summary

**Your voice assistant now:**
- ✅ Accesses real-time dashboard data
- ✅ Responds with actual values
- ✅ Supports 7+ command types
- ✅ Works in browser and Python
- ✅ Has intelligent error handling
- ✅ Provides natural language responses

**No more "Unable to fetch data" errors!** 🎊

---

## 📚 Files Modified/Created

1. **`static/js/script.js`** - Enhanced voice assistant
2. **`modules/voice_assistant.py`** - Python voice module (NEW)
3. **`app.py`** - Added `/api/voice_command` endpoint
4. **`VOICE_ASSISTANT_GUIDE.md`** - This documentation (NEW)

---

**Your voice assistant is now fully functional with real-time data integration!** 🎤✨
