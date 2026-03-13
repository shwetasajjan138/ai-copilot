import random
import requests
from datetime import datetime
import numpy as np
from modules.gps_tracker import GPSTracker

class DataCollector:
    def __init__(self):
        self.weather_api_key = "YOUR_API_KEY"  # Replace with your OpenWeatherMap API key
        self.gps_tracker = GPSTracker(google_maps_api_key="YOUR_GOOGLE_MAPS_API_KEY")
        
        # Karnataka districts and major Indian cities with coordinates
        self.karnataka_districts = {
            # Karnataka Districts (12)
            'Bengaluru': (12.9716, 77.5946),
            'Mysuru': (12.2958, 76.6394),
            'Hubballi': (15.3647, 75.1240),
            'Dharwad': (15.4589, 75.0078),
            'Belagavi': (15.8497, 74.4977),
            'Kalaburagi': (17.3297, 76.8343),
            'Ballari': (15.1394, 76.9214),
            'Shivamogga': (13.9299, 75.5681),
            'Mangaluru': (12.9141, 74.8560),
            'Tumakuru': (13.3392, 77.1006),
            'Bidar': (17.9130, 77.5200),
            'Vijayapura': (16.8302, 75.7100),
            # Major Indian Cities
            'Hyderabad': (17.3850, 78.4867),
            'Mumbai': (19.0760, 72.8777),
            'Delhi': (28.7041, 77.1025),
            'Chennai': (13.0827, 80.2707),
            'Pune': (18.5204, 73.8567)
        }
    
    def get_weather_for_district(self, district_name):
        """Get real weather data from OpenWeatherMap API for Karnataka district"""
        try:
            # Check if API key is configured
            if self.weather_api_key == "YOUR_API_KEY":
                print(f"Warning: Weather API key not configured. Using simulation for {district_name}")
                return self._simulate_weather_detailed()
            
            # Add Karnataka state to query for better accuracy
            url = f"https://api.openweathermap.org/data/2.5/weather?q={district_name},IN&appid={self.weather_api_key}&units=metric"
            print(f"Fetching weather for {district_name} from API...")
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"Weather data received for {district_name}: {data['weather'][0]['main']}, {data['main']['temp']}°C")
                return {
                    'temperature': round(data['main']['temp'], 1),
                    'weather': data['weather'][0]['main'],
                    'humidity': data['main']['humidity'],
                    'wind_speed': round(data['wind']['speed'], 1),
                    'description': data['weather'][0]['description']
                }
            else:
                print(f"Weather API returned status {response.status_code} for {district_name}")
                return self._simulate_weather_detailed()
        except Exception as e:
            print(f"Weather API Error for {district_name}: {e}")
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
        """Get list of all Karnataka districts and major cities"""
        return sorted(self.karnataka_districts.keys())
        
    def get_vehicle_speed(self):
        """Simulate vehicle speed (km/h)"""
        return random.uniform(0, 140)
    
    def get_weather_condition(self):
        """Get weather condition (deprecated - use get_weather instead)"""
        conditions = ['Clear', 'Rain', 'Fog', 'Snow', 'Cloudy']
        weights = [0.5, 0.2, 0.1, 0.1, 0.1]
        return random.choices(conditions, weights=weights)[0]
    
    def get_traffic_density(self, district=None, use_real_api=True):
        """Get traffic density from Google Maps API or fallback to simulation"""
        if use_real_api and district:
            # Get coordinates for district
            coords = self.get_district_coordinates(district)
            if coords:
                lat, lon = coords
                # Get real traffic from Google Maps
                traffic_data = self.gps_tracker.get_real_traffic(lat, lon)
                return traffic_data['density'], traffic_data['level'], traffic_data['color']
        
        # Fallback to time-based simulation
        hour = datetime.now().hour
        major_cities = ['Bengaluru', 'Mysuru', 'Hubballi', 'Mangaluru', 'Belagavi', 'Hyderabad', 'Mumbai', 'Delhi', 'Chennai', 'Pune']
        is_major_city = district in major_cities if district else False
        
        if 8 <= hour <= 10 or 17 <= hour <= 19:
            traffic_level = "High"
            traffic_value = random.uniform(80, 100) if is_major_city else random.uniform(60, 85)
            traffic_color = "red"
        elif 22 <= hour or hour <= 5:
            traffic_level = "Low"
            traffic_value = random.uniform(5, 25) if is_major_city else random.uniform(0, 15)
            traffic_color = "green"
        else:
            traffic_level = "Medium"
            traffic_value = random.uniform(40, 70) if is_major_city else random.uniform(25, 55)
            traffic_color = "yellow"
        
        return traffic_value, traffic_level, traffic_color
    
    def get_road_type(self):
        """Simulate road type"""
        types = ['Highway', 'City', 'Rural']
        return random.choice(types)
    
    def collect_all_data(self, district="Hubballi", use_real_traffic=True):
        """Collect all driving parameters for Karnataka district"""
        print(f"\n=== Collecting data for: {district} ===")
        
        weather_data = self.get_weather_for_district(district)
        traffic_value, traffic_level, traffic_color = self.get_traffic_density(district, use_real_traffic)
        coords = self.get_district_coordinates(district)
        
        # Update GPS location
        gps_location = self.gps_tracker.update_location(coords[0], coords[1])
        
        result = {
            'speed': float(self.get_vehicle_speed()),
            'weather': str(weather_data['weather']),
            'temperature': float(weather_data['temperature']),
            'humidity': int(weather_data['humidity']),
            'wind_speed': float(weather_data['wind_speed']),
            'weather_description': str(weather_data['description']),
            'traffic_density': float(traffic_value),
            'traffic_level': str(traffic_level),
            'traffic_color': str(traffic_color),
            'road_type': str(self.get_road_type()),
            'timestamp': datetime.now().isoformat(),
            'district': str(district),
            'location': str(district if district in ['Hyderabad', 'Mumbai', 'Delhi', 'Chennai', 'Pune'] else f"{district}, Karnataka"),
            'coordinates': [float(coords[0]), float(coords[1])],
            'gps': gps_location
        }
        
        print(f"Data collected: Weather={result['weather']}, Temp={result['temperature']}°C, Humidity={result['humidity']}%, Traffic={result['traffic_level']}")
        print(f"=== End data collection for {district} ===\n")
        
        return result
