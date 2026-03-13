"""
Test script for Trip Planner module
"""

from modules.trip_planner import trip_planner

# Test data
test_trip = {
    'mode': 'solo',
    'from': 'Bengaluru',
    'to': 'Mysuru',
    'date': '2024-01-20',
    'time': '08:00',
    'people': [
        {'name': 'You', 'age': 25, 'role': 'Driver'}
    ],
    'cars': [
        {'model': 'Personal Car', 'seats': 5, 'fuelType': 'Petrol'}
    ]
}

print("Testing Trip Planner...")
print("="* 60)
print(f"Mode: {test_trip['mode']}")
print(f"From: {test_trip['from']} to {test_trip['to']}")
print(f"People: {len(test_trip['people'])}")
print(f"Cars: {len(test_trip['cars'])}")
print("=" * 60)

try:
    result = trip_planner.plan_trip(test_trip)
    
    print("\nSUCCESS! Trip planned successfully\n")
    print(f"Distance: {result['distance']} km")
    print(f"Duration: {result['duration']}")
    print(f"Total People: {result['totalPeople']}")
    print(f"Total Cars: {result['totalCars']}")
    
    print("\nCost Breakdown:")
    print(f"  Fuel: Rs.{result['costs']['fuel']}")
    print(f"  Toll: Rs.{result['costs']['toll']}")
    print(f"  Food: Rs.{result['costs']['food']}")
    print(f"  Total: Rs.{result['costs']['total']}")
    
    print("\nRoute Steps:")
    for i, step in enumerate(result['steps'], 1):
        print(f"  {i}. {step}")
    
    print("\nSafety Tips:")
    for i, tip in enumerate(result['safetyTips'], 1):
        # Remove emojis for console output
        clean_tip = ''.join(c for c in tip if ord(c) < 128 or c.isalnum() or c in ' .,!?:-/()')
        print(f"  {i}. {clean_tip}")
    
    print("\n" + "=" * 60)
    print("All tests passed!")
    
except Exception as e:
    print(f"\nERROR: {str(e)}")
    import traceback
    traceback.print_exc()
