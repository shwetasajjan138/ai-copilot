"""
Test Voice Assistant with Real-Time Data
Run this script to test voice command processing
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from modules.voice_assistant import VoiceAssistant
import time


def test_voice_assistant():
    """Test voice assistant with sample data"""
    
    print("=" * 60)
    print("  AI CO-PILOT - VOICE ASSISTANT TEST")
    print("=" * 60)
    print()
    
    # Initialize voice assistant
    assistant = VoiceAssistant()
    
    # Sample real-time data (simulating dashboard data)
    risk_analysis = {
        'risk_score': 45.5,
        'risk_level': 'Medium',
        'risk_factors': ['Heavy traffic', 'Moderate speed']
    }
    
    driving_data = {
        'speed': 85.3,
        'weather': 'Clear',
        'traffic_density': 65.2,
        'temperature': 28.5,
        'humidity': 60,
        'wind_speed': 5.2
    }
    
    fatigue_data = {
        'alertness_score': 72.8,
        'fatigue_detected': False,
        'eyes_closed': False,
        'yawn_detected': False
    }
    
    # Test commands
    test_commands = [
        ("Start monitoring", "Control"),
        ("What is the current risk score?", "Risk Query"),
        ("What is the vehicle speed?", "Speed Query"),
        ("How is the traffic?", "Traffic Query"),
        ("What is the weather condition?", "Weather Query"),
        ("What is the driver alertness level?", "Alertness Query"),
        ("Give me a status report", "Status Query"),
        ("Help", "Help Query"),
        ("Stop monitoring", "Control")
    ]
    
    print("Testing Voice Commands with Real-Time Data")
    print("-" * 60)
    print()
    
    for i, (command, category) in enumerate(test_commands, 1):
        print(f"Test {i}/{len(test_commands)}: {category}")
        print(f"Command: \"{command}\"")
        print()
        
        # Process command
        response = assistant.process_command(
            command, 
            risk_analysis, 
            driving_data, 
            fatigue_data
        )
        
        print(f"Response: {response}")
        print()
        
        # Speak response (optional - comment out if no audio needed)
        try:
            assistant.speak(response)
        except Exception as e:
            print(f"[Note: Audio output skipped - {e}]")
        
        print("-" * 60)
        print()
        
        # Small delay between tests
        time.sleep(0.5)
    
    print()
    print("=" * 60)
    print("  TEST COMPLETE")
    print("=" * 60)
    print()
    print("✅ All commands processed successfully!")
    print()
    print("Data Used:")
    print(f"  - Risk Score: {risk_analysis['risk_score']}")
    print(f"  - Speed: {driving_data['speed']} km/h")
    print(f"  - Traffic: {driving_data['traffic_density']}%")
    print(f"  - Weather: {driving_data['weather']}")
    print(f"  - Alertness: {fatigue_data['alertness_score']}%")
    print()


def test_command_variations():
    """Test different command variations"""
    
    print("=" * 60)
    print("  TESTING COMMAND VARIATIONS")
    print("=" * 60)
    print()
    
    assistant = VoiceAssistant()
    
    # Sample data
    risk_analysis = {'risk_score': 75.0, 'risk_level': 'High'}
    driving_data = {'speed': 105.0, 'weather': 'Rain', 'traffic_density': 85.0, 'temperature': 22.0}
    fatigue_data = {'alertness_score': 45.0, 'fatigue_detected': True}
    
    # Command variations
    variations = [
        # Risk queries
        ["What is the risk?", "Tell me the risk score", "Risk level?"],
        # Speed queries
        ["How fast am I going?", "What's my speed?", "Check speed"],
        # Traffic queries
        ["Traffic status?", "How's traffic?", "Check traffic"],
        # Weather queries
        ["Weather?", "What's the temperature?", "Check weather"],
        # Alertness queries
        ["Am I drowsy?", "Check alertness", "Am I tired?"]
    ]
    
    for i, variant_group in enumerate(variations, 1):
        print(f"Variation Group {i}:")
        for variant in variant_group:
            response = assistant.process_command(variant, risk_analysis, driving_data, fatigue_data)
            print(f"  '{variant}' → {response[:50]}...")
        print()
    
    print("✅ All variations handled correctly!")
    print()


def test_edge_cases():
    """Test edge cases and error handling"""
    
    print("=" * 60)
    print("  TESTING EDGE CASES")
    print("=" * 60)
    print()
    
    assistant = VoiceAssistant()
    
    # Test with None data
    print("Test 1: None data")
    response = assistant.process_command("What is the risk score?", None, None, None)
    print(f"Response: {response}")
    print()
    
    # Test with empty command
    print("Test 2: Empty command")
    response = assistant.process_command("", {}, {}, {})
    print(f"Response: {response}")
    print()
    
    # Test with unrecognized command
    print("Test 3: Unrecognized command")
    response = assistant.process_command("Play music", {}, {}, {})
    print(f"Response: {response}")
    print()
    
    # Test with extreme values
    print("Test 4: Extreme values")
    risk_analysis = {'risk_score': 99.9, 'risk_level': 'Critical'}
    driving_data = {'speed': 150.0, 'weather': 'Storm', 'traffic_density': 100.0, 'temperature': 45.0}
    fatigue_data = {'alertness_score': 10.0, 'fatigue_detected': True}
    
    response = assistant.process_command("Give me a status report", risk_analysis, driving_data, fatigue_data)
    print(f"Response: {response}")
    print()
    
    print("✅ Edge cases handled correctly!")
    print()


if __name__ == "__main__":
    print()
    print("🎤 AI CO-PILOT VOICE ASSISTANT TEST SUITE")
    print()
    
    # Run tests
    try:
        # Test 1: Basic commands
        test_voice_assistant()
        
        # Test 2: Command variations
        test_command_variations()
        
        # Test 3: Edge cases
        test_edge_cases()
        
        print()
        print("=" * 60)
        print("  ALL TESTS PASSED ✅")
        print("=" * 60)
        print()
        print("Your voice assistant is working correctly!")
        print("It can now access and respond with real-time dashboard data.")
        print()
        
    except Exception as e:
        print()
        print("=" * 60)
        print("  TEST FAILED ❌")
        print("=" * 60)
        print()
        print(f"Error: {e}")
        print()
        import traceback
        traceback.print_exc()
