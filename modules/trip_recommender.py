from datetime import datetime, timedelta
import random
import json
import os

class TripRecommender:
    def __init__(self, data_collector):
        self.data_collector = data_collector
        self.saved_cars_file = 'saved_cars.json'
        self.saved_people_file = 'saved_people.json'
        
    def save_car(self, car_data):
        """Save car details"""
        cars = self._load_json(self.saved_cars_file, [])
        car_data['id'] = len(cars) + 1
        cars.append(car_data)
        self._save_json(self.saved_cars_file, cars)
        return car_data
    
    def get_saved_cars(self):
        """Get all saved cars"""
        return self._load_json(self.saved_cars_file, [])
    
    def delete_car(self, car_id):
        """Delete a saved car"""
        cars = self._load_json(self.saved_cars_file, [])
        cars = [c for c in cars if c['id'] != car_id]
        self._save_json(self.saved_cars_file, cars)
        return True
    
    def save_person(self, person_data):
        """Save person details"""
        people = self._load_json(self.saved_people_file, [])
        person_data['id'] = len(people) + 1
        people.append(person_data)
        self._save_json(self.saved_people_file, people)
        return person_data
    
    def get_saved_people(self):
        """Get all saved people"""
        return self._load_json(self.saved_people_file, [])
    
    def delete_person(self, person_id):
        """Delete a saved person"""
        people = self._load_json(self.saved_people_file, [])
        people = [p for p in people if p['id'] != person_id]
        self._save_json(self.saved_people_file, people)
        return True
    
    def plan_trip(self, trip_data):
        """Plan a complete trip with all details"""
        date = datetime.strptime(trip_data['date'], '%Y-%m-%d')
        time = trip_data.get('time', '09:00')
        
        # Calculate risk analysis
        risk_analysis = self._calculate_trip_risk(
            date, time, 
            trip_data['origin'], 
            trip_data['destination'],
            trip_data.get('passengers', 1)
        )
        
        return {
            'trip_details': trip_data,
            'risk_analysis': risk_analysis,
            'recommendations': self._generate_trip_recommendations(risk_analysis)
        }
    
    def suggest_dates(self, origin, destination, selected_date, passengers=1):
        """Suggest 7 optimal travel dates"""
        selected = datetime.strptime(selected_date, '%Y-%m-%d')
        suggestions = []
        
        for offset in [-3, -2, -1, 0, 1, 2, 3]:
            date = selected + timedelta(days=offset)
            score = self._calculate_date_score(date, origin, destination, passengers)
            suggestions.append({
                'date': date.strftime('%Y-%m-%d'),
                'day': date.strftime('%A'),
                'weather': score['weather_condition'],
                'traffic': score['traffic_level'],
                'safety': score['safety_score'],
                'overall': score['overall_score'],
                'risk_level': score['risk_level'],
                'is_selected': offset == 0
            })
        
        suggestions.sort(key=lambda x: x['overall'], reverse=True)
        return suggestions
    
    def analyse_date(self, date, time, origin, destination, passengers=1):
        """Detailed analysis of a specific date and time"""
        date_obj = datetime.strptime(date, '%Y-%m-%d')
        
        risk_analysis = self._calculate_trip_risk(
            date_obj, time, origin, destination, passengers
        )
        
        return {
            'date': date,
            'time': time,
            'day': date_obj.strftime('%A'),
            'origin': origin,
            'destination': destination,
            'passengers': passengers,
            'analysis': risk_analysis,
            'recommendations': self._generate_trip_recommendations(risk_analysis)
        }
    
    def _calculate_trip_risk(self, date, time, origin, destination, passengers):
        """Calculate comprehensive trip risk"""
        day_of_week = date.weekday()
        hour = int(time.split(':')[0])
        
        # Traffic analysis
        if day_of_week >= 5:
            traffic_score = random.uniform(75, 95)
            traffic_level = 'Low'
        elif day_of_week in [0, 4]:
            traffic_score = random.uniform(40, 60)
            traffic_level = 'High'
        else:
            traffic_score = random.uniform(55, 75)
            traffic_level = 'Medium'
        
        # Time-based traffic adjustment
        if 7 <= hour <= 10 or 17 <= hour <= 20:
            traffic_score -= 20
            traffic_level = 'High' if traffic_score < 50 else traffic_level
        
        # Weather forecast
        weather_conditions = ['Clear', 'Cloudy', 'Rain', 'Fog']
        weather_weights = [0.6, 0.25, 0.1, 0.05]
        weather = random.choices(weather_conditions, weights=weather_weights)[0]
        weather_scores = {'Clear': 95, 'Cloudy': 75, 'Rain': 40, 'Fog': 30}
        weather_score = weather_scores[weather]
        temp = random.uniform(18, 35)
        
        # Safety score
        safety_base = 85 if day_of_week >= 5 else 75
        if 22 <= hour or hour <= 5:
            safety_base -= 15
        safety_score = safety_base + random.uniform(-10, 10)
        safety_score = max(0, min(100, safety_score))
        
        # Passenger risk factor
        passenger_factor = 1.0 - (passengers * 0.05)
        
        # Overall risk calculation
        overall_score = (
            traffic_score * 0.35 + 
            weather_score * 0.35 + 
            safety_score * 0.30
        ) * passenger_factor
        
        # Risk level determination
        if overall_score >= 75:
            risk_level = 'Low'
            risk_color = 'green'
        elif overall_score >= 50:
            risk_level = 'Medium'
            risk_color = 'yellow'
        else:
            risk_level = 'High'
            risk_color = 'red'
        
        return {
            'overall_score': round(overall_score, 1),
            'risk_level': risk_level,
            'risk_color': risk_color,
            'traffic': {
                'score': round(traffic_score, 1),
                'level': traffic_level,
                'description': self._get_traffic_description(traffic_level, hour)
            },
            'weather': {
                'condition': weather,
                'score': weather_score,
                'temperature': round(temp, 1),
                'description': self._get_weather_description(weather)
            },
            'safety': {
                'score': round(safety_score, 1),
                'description': self._get_safety_description(safety_score, hour)
            },
            'time_analysis': {
                'hour': hour,
                'period': self._get_time_period(hour),
                'is_peak': 7 <= hour <= 10 or 17 <= hour <= 20
            }
        }
    
    def _calculate_date_score(self, date, origin, destination, passengers):
        """Calculate score for date suggestion"""
        day_of_week = date.weekday()
        
        if day_of_week >= 5:
            traffic_score = random.uniform(75, 95)
            traffic_level = 'Low'
        elif day_of_week in [0, 4]:
            traffic_score = random.uniform(40, 60)
            traffic_level = 'High'
        else:
            traffic_score = random.uniform(55, 75)
            traffic_level = 'Medium'
        
        weather_conditions = ['Clear', 'Cloudy', 'Rain', 'Fog']
        weather_weights = [0.6, 0.25, 0.1, 0.05]
        weather = random.choices(weather_conditions, weights=weather_weights)[0]
        weather_scores = {'Clear': 95, 'Cloudy': 75, 'Rain': 40, 'Fog': 30}
        weather_score = weather_scores[weather]
        
        safety_base = 85 if day_of_week >= 5 else 75
        safety_score = safety_base + random.uniform(-10, 10)
        safety_score = max(0, min(100, safety_score))
        
        passenger_factor = 1.0 - (passengers * 0.05)
        overall = (traffic_score * 0.4 + weather_score * 0.4 + safety_score * 0.2) * passenger_factor
        
        if overall >= 75:
            risk_level = 'Low'
        elif overall >= 50:
            risk_level = 'Medium'
        else:
            risk_level = 'High'
        
        return {
            'traffic_score': round(traffic_score, 1),
            'traffic_level': traffic_level,
            'weather_score': round(weather_score, 1),
            'weather_condition': weather,
            'safety_score': round(safety_score, 1),
            'overall_score': round(overall, 1),
            'risk_level': risk_level
        }
    
    def _generate_trip_recommendations(self, risk_analysis):
        """Generate recommendations based on risk analysis"""
        recommendations = []
        
        if risk_analysis['risk_level'] == 'High':
            recommendations.append('⚠️ High risk detected - Consider postponing trip')
        
        if risk_analysis['traffic']['level'] == 'High':
            recommendations.append('🚦 Heavy traffic expected - Allow extra time')
        
        if risk_analysis['weather']['condition'] in ['Rain', 'Fog']:
            recommendations.append(f"🌧️ {risk_analysis['weather']['condition']} expected - Drive carefully")
        
        if risk_analysis['time_analysis']['is_peak']:
            recommendations.append('⏰ Peak hours - Consider alternative timing')
        
        if risk_analysis['safety']['score'] < 60:
            recommendations.append('🛡️ Low safety score - Take frequent breaks')
        
        if not recommendations:
            recommendations.append('✅ Good conditions for travel')
        
        return recommendations
    
    def _get_traffic_description(self, level, hour):
        if level == 'High':
            return 'Heavy congestion expected'
        elif level == 'Medium':
            return 'Moderate traffic flow'
        return 'Light traffic conditions'
    
    def _get_weather_description(self, condition):
        descriptions = {
            'Clear': 'Perfect driving conditions',
            'Cloudy': 'Good visibility',
            'Rain': 'Wet roads - reduced visibility',
            'Fog': 'Poor visibility - drive slow'
        }
        return descriptions.get(condition, 'Normal conditions')
    
    def _get_safety_description(self, score, hour):
        if score >= 80:
            return 'Excellent safety conditions'
        elif score >= 60:
            return 'Good safety conditions'
        return 'Exercise extra caution'
    
    def _get_time_period(self, hour):
        if 5 <= hour < 12:
            return 'Morning'
        elif 12 <= hour < 17:
            return 'Afternoon'
        elif 17 <= hour < 21:
            return 'Evening'
        return 'Night'
    
    def _load_json(self, filename, default):
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                return json.load(f)
        return default
    
    def _save_json(self, filename, data):
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
