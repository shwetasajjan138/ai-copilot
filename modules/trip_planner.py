"""
Trip Planner Module
Handles trip planning with 3 modes: Solo, Family, Group
Includes route calculation, cost estimation, and safety recommendations
"""

import random
from datetime import datetime, timedelta

class TripPlanner:
    def __init__(self):
        self.fuel_prices = {
            'Petrol': 105,  # ₹/liter
            'Diesel': 95,
            'Electric': 8,  # ₹/kWh
            'Hybrid': 90
        }
        
        self.mileage = {
            'Petrol': 15,  # km/liter
            'Diesel': 20,
            'Electric': 5,  # km/kWh
            'Hybrid': 22
        }
        
        # City coordinates - full list matching data_collection.py
        self.cities = {
            'Bengaluru': {'lat': 12.9716, 'lng': 77.5946},
            'Mysuru': {'lat': 12.2958, 'lng': 76.6394},
            'Hubballi': {'lat': 15.3647, 'lng': 75.1240},
            'Dharwad': {'lat': 15.4589, 'lng': 75.0078},
            'Belagavi': {'lat': 15.8497, 'lng': 74.4977},
            'Kalaburagi': {'lat': 17.3297, 'lng': 76.8343},
            'Ballari': {'lat': 15.1394, 'lng': 76.9214},
            'Shivamogga': {'lat': 13.9299, 'lng': 75.5681},
            'Mangaluru': {'lat': 12.9141, 'lng': 74.8560},
            'Tumakuru': {'lat': 13.3392, 'lng': 77.1006},
            'Bidar': {'lat': 17.9130, 'lng': 77.5200},
            'Vijayapura': {'lat': 16.8302, 'lng': 75.7100},
            'Hyderabad': {'lat': 17.3850, 'lng': 78.4867},
            'Mumbai': {'lat': 19.0760, 'lng': 72.8777},
            'Delhi': {'lat': 28.7041, 'lng': 77.1025},
            'Chennai': {'lat': 13.0827, 'lng': 80.2707},
            'Pune': {'lat': 18.5204, 'lng': 73.8567}
        }
    
    def plan_trip(self, trip_data):
        """Main trip planning function"""
        try:
            mode = trip_data.get('mode', 'solo')
            from_city = trip_data.get('from', '').strip()
            to_city = trip_data.get('to', '').strip()
            people = trip_data.get('people', [])
            cars = trip_data.get('cars', [])
            
            # Validate inputs
            if not from_city or not to_city:
                raise ValueError("From and To locations are required")
            
            # Validate location names (only letters and spaces)
            import re
            if not re.match(r'^[A-Za-z ]+$', from_city):
                raise ValueError(f"Invalid 'From' location: '{from_city}'. Only letters and spaces allowed.")
            
            if not re.match(r'^[A-Za-z ]+$', to_city):
                raise ValueError(f"Invalid 'To' location: '{to_city}'. Only letters and spaces allowed.")
            
            # Check if locations contain numbers
            if any(char.isdigit() for char in from_city):
                raise ValueError(f"Invalid 'From' location: '{from_city}'. Location names cannot contain numbers.")
            
            if any(char.isdigit() for char in to_city):
                raise ValueError(f"Invalid 'To' location: '{to_city}'. Location names cannot contain numbers.")
            
            # Check if same location
            if from_city.lower() == to_city.lower():
                raise ValueError("From and To locations cannot be the same")
            
            if not people:
                raise ValueError("At least one person is required")
            
            if not cars:
                raise ValueError("At least one vehicle is required")
            
            # Calculate route
            route = self._calculate_route(from_city, to_city)
            distance = route['distance']
            
            # Calculate duration
            duration = self._calculate_duration(distance)
            
            # Calculate costs
            costs = self._calculate_costs(distance, cars, len(people))
            
            # Generate route steps
            steps = self._generate_steps(from_city, to_city, distance)
            
            # Safety recommendations
            safety_tips = self._generate_safety_tips(mode, distance, len(people), cars)
            
            return {
                'distance': distance,
                'duration': duration,
                'totalPeople': len(people),
                'totalCars': len(cars),
                'route': route,
                'steps': steps,
                'costs': costs,
                'safetyTips': safety_tips
            }
        except Exception as e:
            print(f"Error in plan_trip: {str(e)}")
            raise
    
    def _calculate_route(self, from_city, to_city):
        """Calculate route between cities"""
        # Get coordinates or use defaults
        start = self.cities.get(from_city, {'lat': 12.9716, 'lng': 77.5946})
        end = self.cities.get(to_city, {'lat': 12.2958, 'lng': 76.6394})
        
        # Calculate distance (simplified Haversine)
        lat_diff = abs(end['lat'] - start['lat'])
        lng_diff = abs(end['lng'] - start['lng'])
        distance = int(((lat_diff**2 + lng_diff**2)**0.5) * 111)  # Rough km conversion
        
        # Generate path points
        path = []
        steps = 10
        for i in range(steps + 1):
            ratio = i / steps
            lat = start['lat'] + (end['lat'] - start['lat']) * ratio
            lng = start['lng'] + (end['lng'] - start['lng']) * ratio
            path.append([lat, lng])
        
        return {
            'start': start,
            'end': end,
            'distance': max(distance, 50),  # Minimum 50km
            'path': path
        }
    
    def _calculate_duration(self, distance):
        """Calculate trip duration"""
        avg_speed = 60  # km/h
        hours = distance / avg_speed
        
        # Add break time for long trips
        if distance > 200:
            hours += 1
        if distance > 400:
            hours += 1
        
        h = int(hours)
        m = int((hours - h) * 60)
        return f"{h}h {m}m"
    
    def _calculate_costs(self, distance, cars, num_people):
        """Calculate trip costs"""
        fuel_cost = 0
        
        for car in cars:
            fuel_type = car.get('fuelType', 'Petrol')
            price = self.fuel_prices.get(fuel_type, 100)
            mileage = self.mileage.get(fuel_type, 15)
            
            fuel_cost += (distance / mileage) * price
        
        # Toll charges (₹2 per km for highways)
        toll_cost = distance * 2
        
        # Food and breaks (₹200 per person for long trips)
        food_cost = 0
        if distance > 100:
            food_cost = num_people * 200
        if distance > 300:
            food_cost = num_people * 400
        
        total = fuel_cost + toll_cost + food_cost
        
        return {
            'fuel': int(fuel_cost),
            'toll': int(toll_cost),
            'food': int(food_cost),
            'total': int(total)
        }
    
    def _generate_steps(self, from_city, to_city, distance):
        """Generate route steps"""
        steps = [
            f"Start from {from_city}",
            f"Take NH highway towards {to_city}",
        ]
        
        if distance > 100:
            steps.append("Stop at rest area after 100 km")
        
        if distance > 200:
            steps.append("Lunch break recommended at midpoint")
        
        if distance > 300:
            steps.append("Second rest stop after 300 km")
        
        steps.append(f"Arrive at {to_city}")
        
        return steps
    
    def _generate_safety_tips(self, mode, distance, num_people, cars):
        """Generate safety recommendations"""
        tips = []
        
        # Mode-specific tips
        if mode == 'solo':
            tips.append("⚠️ Solo travel: Take regular breaks every 2 hours")
            tips.append("📱 Share your live location with family/friends")
        elif mode == 'family':
            tips.append("👨👩👧👦 Ensure all children are in appropriate car seats")
            tips.append("🎒 Pack entertainment for kids on long journeys")
        else:
            tips.append("👥 Designate backup drivers for long trips")
            tips.append("📞 Maintain communication between vehicles")
        
        # Distance-based tips
        if distance > 200:
            tips.append("⛽ Check fuel levels before departure")
            tips.append("🔧 Ensure vehicle maintenance is up to date")
        
        if distance > 400:
            tips.append("🏨 Consider overnight stay for safety")
            tips.append("😴 Avoid driving during late night hours")
        
        # Vehicle capacity check
        total_seats = sum(car.get('seats', 5) for car in cars)
        if num_people > total_seats:
            tips.append("⚠️ WARNING: Not enough seats for all passengers!")
        
        # General tips
        tips.append("🚗 Maintain safe following distance")
        tips.append("🌧️ Check weather forecast before departure")
        tips.append("📍 Keep emergency contact numbers handy")
        
        return tips

    def suggest_dates(self, from_city, to_city, selected_date, mode='solo', num_people=1):
        """Suggest 7 best travel dates based on selected date"""
        from datetime import datetime, timedelta
        import random
        import re
        
        # Validate location names
        from_city = from_city.strip()
        to_city = to_city.strip()
        
        if not re.match(r'^[A-Za-z ]+$', from_city):
            raise ValueError(f"Invalid 'From' location: '{from_city}'. Only letters and spaces allowed.")
        
        if not re.match(r'^[A-Za-z ]+$', to_city):
            raise ValueError(f"Invalid 'To' location: '{to_city}'. Only letters and spaces allowed.")
        
        if any(char.isdigit() for char in from_city):
            raise ValueError(f"Invalid 'From' location: '{from_city}'. Location names cannot contain numbers.")
        
        if any(char.isdigit() for char in to_city):
            raise ValueError(f"Invalid 'To' location: '{to_city}'. Location names cannot contain numbers.")
        
        # Parse selected date
        base_date = datetime.strptime(selected_date, '%Y-%m-%d')
        suggestions = []
        
        # Generate 7 date suggestions (3 before, selected, 3 after)
        for offset in [-3, -2, -1, 0, 1, 2, 3]:
            date = base_date + timedelta(days=offset)
            
            # Skip past dates
            if date < datetime.now():
                continue
            
            # Calculate score based on various factors
            score = 100
            factors = []
            
            # Day of week factor
            weekday = date.weekday()
            if weekday == 5 or weekday == 6:  # Saturday or Sunday
                factors.append('Weekend')
                score -= 5  # Slightly lower due to traffic
            elif weekday == 4:  # Friday
                factors.append('Friday')
                score -= 3
            else:
                factors.append('Weekday')
                score += 5  # Better for travel
            
            # Weather simulation (random for demo)
            weather_score = random.randint(70, 100)
            if weather_score >= 90:
                factors.append('Excellent Weather')
                score += 10
            elif weather_score >= 75:
                factors.append('Good Weather')
                score += 5
            else:
                factors.append('Fair Weather')
                score -= 5
            
            # Traffic prediction
            if weekday in [5, 6]:  # Weekend
                traffic_level = random.choice(['Moderate', 'High'])
                if traffic_level == 'High':
                    factors.append('High Traffic')
                    score -= 10
                else:
                    factors.append('Moderate Traffic')
                    score -= 5
            else:
                factors.append('Low Traffic')
                score += 5
            
            # Holiday check (simplified)
            if date.day == 15 or date.day == 26:
                factors.append('Public Holiday')
                score -= 8
            
            # Fuel price factor (random simulation)
            fuel_factor = random.choice(['Low', 'Normal', 'High'])
            if fuel_factor == 'Low':
                factors.append('Low Fuel Prices')
                score += 5
            elif fuel_factor == 'High':
                factors.append('High Fuel Prices')
                score -= 5
            
            # Selected date bonus
            if offset == 0:
                factors.append('Your Selected Date')
                score += 3
            
            # Determine rating
            if score >= 90:
                rating = '⭐ Best'
            elif score >= 75:
                rating = '✅ Good'
            else:
                rating = '✅ OK'
            
            suggestions.append({
                'date': date.strftime('%Y-%m-%d'),
                'dateFormatted': date.strftime('%a, %b %d, %Y'),
                'score': min(100, max(60, score)),  # Clamp between 60-100
                'rating': rating,
                'factors': factors[:3],  # Top 3 factors
                'isSelected': offset == 0
            })
        
        # Sort by score (best first)
        suggestions.sort(key=lambda x: x['score'], reverse=True)
        
        return suggestions[:7]  # Return top 7

# Global instance
trip_planner = TripPlanner()
