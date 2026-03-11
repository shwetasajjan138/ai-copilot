import random
import requests
from datetime import datetime
import numpy as np

class DataCollector:
    def __init__(self):
        self.weather_api_key = "YOUR_API_KEY"  # Replace with your OpenWeatherMap API key
        
        # Karnataka districts with coordinates
        self.karnataka_districts = {
            'Bengaluru': (12.9716, 77.5946),
            'Mysuru': (12.2958, 76.6394),
            'Hubballi': (15.3647, 75.1240),
            'Dharwad': (15.4589, 75.0078),
            'Belagavi': (15.8497, 74.4977),
            'Kalaburagi': (17.3297, 76.8343),
            'Ballari': (15.1394, 76.9214),
            'Shivamogga': (13.9299, 75.5681),
            'Udupi': (13.3409, 74.7421),
            'Mangaluru': (12.9141, 74.8560),
            'Tumakuru': (13.3392, 77.1006),
            'Davangere': (14.4644, 75.9218),
            'Chitradurga': (14.2226, 76.3980),
            'Bidar': (17.9130, 77.5200),
            'Vijayapura': (16.8302, 75.7100),
            'Bagalkot': (16.1697, 75.6947),
            'Hassan': (13.0072, 76.0962),
            'Kolar': (13.1358, 78.1298),
            'Mandya': (12.5244, 76.8951),
            'Ramanagara': (12.7172, 77.2800)
        }
    
    def get_weather_for_district(self, district_name):
        """Get real weather data from OpenWeatherMap API for Karnataka district"""
        try:
            # Add Karnataka state to query for better accuracy
            url = f"https://api.openweathermap.org/data/2.5/weather?q={district_name},IN&appid={self.weather_api_key}&units=metric"
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'temperature': round(data['main']['temp'], 1),
                    'weather': data['weather'][0]['main'],
                    'humidity': data['main']['humidity'],
                    'wind_speed': round(data['wind']['speed'], 1),
                    'description': data['weather'][0]['description']
                }
            else:
                return self._simulate_weather_detailed()
        except Exception as e:
            print(f"Weather API Error: {e}")
            return self._simulate_weather_detailed()
    
    def _simulate_weather_detailed(self):
        """Fallback simulated weather with detailed info"""
        conditions = ['Clear', 'Rain', 'Fog', 'Cloudy', 'Haze']
        weather = random.choice(conditions)
        return {
            'temperature': round(random.uniform(18, 35), 1),
            'weather': weather,
            'humidity': random.randint(40, 90),
            'wind_speed': round(random.uniform(2, 15), 1),
            'description': weather.lower()
        }
    
    def get_district_coordinates(self, district):
        """Get coordinates for a Karnataka district"""
        return self.karnataka_districts.get(district, (15.3647, 75.1240))
    
    def get_all_districts(self):
        """Get list of all Karnataka districts"""
        return sorted(self.karnataka_districts.keys())
        
    def get_vehicle_speed(self):
        """Simulate vehicle speed (km/h)"""
        return random.uniform(0, 140)
    
    def get_weather_condition(self):
        """Get weather condition (deprecated - use get_weather instead)"""
        conditions = ['Clear', 'Rain', 'Fog', 'Snow', 'Cloudy']
        weights = [0.5, 0.2, 0.1, 0.1, 0.1]
        return random.choices(conditions, weights=weights)[0]
    
    def get_traffic_density(self, district=None):
        """Get traffic density based on time of day and location"""
        hour = datetime.now().hour
        
        # Major cities have higher base traffic
        major_cities = ['Bengaluru', 'Mysuru', 'Hubballi', 'Mangaluru', 'Belagavi']
        is_major_city = district in major_cities if district else False
        
        # Morning rush hour (8-10 AM)
        if 8 <= hour <= 10:
            traffic_level = "High"
            traffic_value = random.uniform(80, 100) if is_major_city else random.uniform(60, 85)
            traffic_color = "red"
        # Evening rush hour (5-7 PM)
        elif 17 <= hour <= 19:
            traffic_level = "High"
            traffic_value = random.uniform(85, 100) if is_major_city else random.uniform(65, 90)
            traffic_color = "red"
        # Night time (10 PM - 5 AM)
        elif 22 <= hour or hour <= 5:
            traffic_level = "Low"
            traffic_value = random.uniform(5, 25) if is_major_city else random.uniform(0, 15)
            traffic_color = "green"
        # Regular hours
        else:
            traffic_level = "Medium"
            traffic_value = random.uniform(40, 70) if is_major_city else random.uniform(25, 55)
            traffic_color = "yellow"
        
        return traffic_value, traffic_level, traffic_color
    
    def get_road_type(self):
        """Simulate road type"""
        types = ['Highway', 'City', 'Rural']
        return random.choice(types)
    
    def collect_all_data(self, district="Hubballi"):
        """Collect all driving parameters for Karnataka district"""
        weather_data = self.get_weather_for_district(district)
        traffic_value, traffic_level, traffic_color = self.get_traffic_density(district)
        
        return {
            'speed': self.get_vehicle_speed(),
            'weather': weather_data['weather'],
            'temperature': weather_data['temperature'],
            'humidity': weather_data['humidity'],
            'wind_speed': weather_data['wind_speed'],
            'weather_description': weather_data['description'],
            'traffic_density': traffic_value,
            'traffic_level': traffic_level,
            'traffic_color': traffic_color,
            'road_type': self.get_road_type(),
            'timestamp': datetime.now(),
            'district': district,
            'location': f"{district}, Karnataka",
            'coordinates': self.get_district_coordinates(district)
        }
