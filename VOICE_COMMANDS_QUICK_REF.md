# 🎤 Voice Commands - Quick Reference Card

## 🚀 Quick Start
1. Open: `http://127.0.0.1:5000/dashboard`
2. Click: 🎤 (bottom-right)
3. Speak: Your command
4. Hear: Response with real data

---

## 📋 Voice Commands

| Say This | Get This |
|----------|----------|
| **"Start monitoring"** | "Monitoring started. Drive safely." |
| **"Stop monitoring"** | "Monitoring stopped." |
| **"What is the current risk score?"** | "The current risk score is 45. Risk level is Medium. Driving conditions are moderate." |
| **"What is the vehicle speed?"** | "The vehicle speed is 85 kilometers per hour. Speed is fast." |
| **"How is the traffic?"** | "The current traffic density is 65 percent. Traffic level is Medium." |
| **"What is the weather?"** | "The weather condition is Clear with temperature 28 degrees celsius." |
| **"What is the driver alertness level?"** | "The driver alertness level is 72 percent. You are alert and focused." |
| **"Give me a status report"** | "System status: Speed 85 km/h. Risk score 45. Alertness 72%. All systems operational." |
| **"Help"** | Lists all available commands |

---

## 🎯 Command Variations

### Risk Score
- "What is the current risk score?"
- "What is the risk level?"
- "Tell me about the risk"
- "How risky is it?"

### Speed
- "What is the vehicle speed?"
- "How fast am I going?"
- "What is my speed?"
- "Check speed"

### Traffic
- "How is the traffic?"
- "What is the traffic condition?"
- "Traffic status?"
- "Check traffic"

### Weather
- "What is the weather?"
- "What is the weather condition?"
- "How is the temperature?"
- "Check weather"

### Alertness
- "What is the driver alertness level?"
- "Am I alert?"
- "Check my alertness"
- "Am I drowsy?"
- "Am I tired?"

### Status
- "Give me a status report"
- "What is the system status?"
- "Give me a summary"
- "System report"

---

## 📊 Data Sources

| Command | Data Used |
|---------|-----------|
| Risk Score | `risk_analysis['risk_score']` |
| Speed | `driving_data['speed']` |
| Traffic | `driving_data['traffic_density']` |
| Weather | `driving_data['weather']` |
| Alertness | `fatigue_data['alertness_score']` |
| Status | All data combined |

---

## ✅ Response Examples

### Low Risk
```
"The current risk score is 25. Risk level is Low. 
Driving conditions are safe."
```

### Medium Risk
```
"The current risk score is 55. Risk level is Medium. 
Driving conditions are moderate."
```

### High Risk
```
"The current risk score is 85. Risk level is High. 
Driving conditions are dangerous."
```

### Normal Speed
```
"The vehicle speed is 65 kilometers per hour. 
Speed is normal."
```

### Fast Speed
```
"The vehicle speed is 95 kilometers per hour. 
Speed is fast."
```

### Very Fast Speed
```
"The vehicle speed is 120 kilometers per hour. 
You are driving very fast. Please slow down."
```

### High Alertness
```
"The driver alertness level is 85 percent. 
You are alert and focused. Good job."
```

### Low Alertness
```
"The driver alertness level is 40 percent. 
You are showing signs of fatigue. 
Consider taking a break."
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| No response | Check microphone permissions |
| "Unable to fetch data" | Verify app is running |
| Wrong data | Refresh dashboard |
| No voice output | Check system volume |
| Not recognized | Speak clearly, try again |

---

## 🌐 Browser Support

| Browser | Voice Input | Voice Output |
|---------|-------------|--------------|
| Chrome 90+ | ✅ | ✅ |
| Edge 90+ | ✅ | ✅ |
| Firefox 88+ | ⚠️ | ✅ |
| Safari 14+ | ⚠️ | ⚠️ |

**Recommended:** Chrome or Edge

---

## 🧪 Quick Test

```bash
# 1. Start app
python app.py

# 2. Open browser
http://127.0.0.1:5000/dashboard

# 3. Click microphone (🎤)

# 4. Say: "What is the current risk score?"

# 5. Verify: Response includes actual number
```

---

## 📝 Test Commands

Try these in order:

1. ✅ "Start monitoring"
2. ✅ "What is the current risk score?"
3. ✅ "What is my speed?"
4. ✅ "How is the traffic?"
5. ✅ "What is the weather?"
6. ✅ "Am I alert?"
7. ✅ "Give me a status report"
8. ✅ "Stop monitoring"

---

## 💡 Pro Tips

1. **Speak clearly** - Wait for "Listening" message
2. **Use natural language** - "How's traffic?" works too
3. **Check dashboard** - Verify numbers match
4. **Try variations** - Multiple ways to ask same thing
5. **Use Chrome/Edge** - Best voice support

---

## 🎉 Success Indicators

Your voice assistant works if:
- ✅ Microphone button responds
- ✅ "Listening" appears
- ✅ Commands recognized
- ✅ Responses have real numbers
- ✅ Numbers match dashboard
- ✅ Voice is clear

---

## 📚 More Info

- **Full Guide:** VOICE_ASSISTANT_GUIDE.md
- **Test Suite:** test_voice_assistant.py
- **Summary:** VOICE_ASSISTANT_SUMMARY.md

---

**Keep this card handy for quick reference!** 📌
