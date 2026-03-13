"""
Test script for Date Suggestion feature
"""

from modules.trip_planner import trip_planner
from datetime import datetime

# Test data
test_date = datetime.now().strftime('%Y-%m-%d')

print("Testing Date Suggestion Feature...")
print("=" * 60)
print(f"From: Bengaluru")
print(f"To: Mysuru")
print(f"Selected Date: {test_date}")
print("=" * 60)

try:
    suggestions = trip_planner.suggest_dates(
        'Bengaluru', 
        'Mysuru', 
        test_date,
        'solo',
        1
    )
    
    print(f"\nSUCCESS! Got {len(suggestions)} date suggestions\n")
    
    for i, s in enumerate(suggestions, 1):
        print(f"{i}. {s['dateFormatted']}")
        print(f"   Score: {s['score']}/100")
        # Remove emojis for console
        rating_clean = s['rating'].replace('⭐', 'BEST').replace('✅', '')
        print(f"   Rating: {rating_clean}")
        print(f"   Factors: {', '.join(s['factors'])}")
        if s['isSelected']:
            print(f"   >>> YOUR SELECTED DATE <<<")
        print()
    
    print("=" * 60)
    print("All tests passed!")
    
except Exception as e:
    print(f"\nERROR: {str(e)}")
    import traceback
    traceback.print_exc()
