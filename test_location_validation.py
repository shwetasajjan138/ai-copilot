"""
Test script for Location Validation
"""

from modules.trip_planner import trip_planner

print("Testing Location Validation...")
print("=" * 60)

# Test cases
test_cases = [
    {
        'name': 'Valid locations',
        'from': 'Bengaluru',
        'to': 'Mysuru',
        'should_pass': True
    },
    {
        'name': 'Numbers in From location',
        'from': '243',
        'to': 'Mysuru',
        'should_pass': False
    },
    {
        'name': 'Numbers in To location',
        'from': 'Bengaluru',
        'to': '123',
        'should_pass': False
    },
    {
        'name': 'Mixed numbers and letters',
        'from': 'Bengaluru123',
        'to': 'Mysuru',
        'should_pass': False
    },
    {
        'name': 'Special characters',
        'from': 'Bengaluru@#',
        'to': 'Mysuru',
        'should_pass': False
    },
    {
        'name': 'Valid with spaces',
        'from': 'New Delhi',
        'to': 'Mumbai City',
        'should_pass': True
    },
    {
        'name': 'Empty string',
        'from': '',
        'to': 'Mysuru',
        'should_pass': False
    },
    {
        'name': 'Only spaces',
        'from': '   ',
        'to': 'Mysuru',
        'should_pass': False
    }
]

passed = 0
failed = 0

for test in test_cases:
    print(f"\nTest: {test['name']}")
    print(f"  From: '{test['from']}' -> To: '{test['to']}'")
    
    trip_data = {
        'mode': 'solo',
        'from': test['from'],
        'to': test['to'],
        'date': '2024-01-15',
        'time': '08:00',
        'people': [{'name': 'Test', 'age': 25, 'role': 'Driver'}],
        'cars': [{'model': 'Car', 'seats': 5, 'fuelType': 'Petrol'}]
    }
    
    try:
        result = trip_planner.plan_trip(trip_data)
        if test['should_pass']:
            print(f"  Result: PASS (Accepted as expected)")
            passed += 1
        else:
            print(f"  Result: FAIL (Should have been rejected)")
            failed += 1
    except ValueError as e:
        if not test['should_pass']:
            print(f"  Result: PASS (Rejected as expected)")
            print(f"  Error: {str(e)}")
            passed += 1
        else:
            print(f"  Result: FAIL (Should have been accepted)")
            print(f"  Error: {str(e)}")
            failed += 1
    except Exception as e:
        print(f"  Result: ERROR (Unexpected exception)")
        print(f"  Error: {str(e)}")
        failed += 1

print("\n" + "=" * 60)
print(f"Tests Passed: {passed}/{len(test_cases)}")
print(f"Tests Failed: {failed}/{len(test_cases)}")

if failed == 0:
    print("\nAll validation tests passed!")
else:
    print(f"\n{failed} test(s) failed!")
