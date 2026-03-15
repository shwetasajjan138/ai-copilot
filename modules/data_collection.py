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

    def get_rest_locations(self, district: str) -> dict:
        """Return curated rest stops and hotels for every supported city."""
        db = {
            'Hubballi': {
                'rest_stops': [
                    {'name': 'Unkal Lake Rest Area',        'distance': '3 km',  'amenities': ['Parking', 'Toilets', 'Food stalls'], 'rating': 4.1},
                    {'name': 'Gokul Road Dhaba Complex',    'distance': '5 km',  'amenities': ['Parking', 'Restaurant', 'Fuel'],    'rating': 4.0},
                    {'name': 'NH 48 Toll Plaza Rest Zone',  'distance': '12 km', 'amenities': ['Parking', 'Toilets', 'Tea stalls'], 'rating': 3.8},
                ],
                'hotels': [
                    {'name': 'Hotel Naveen',        'stars': 3, 'price': '₹1,200/night', 'distance': '2 km',  'phone': '+91-836-2362222'},
                    {'name': 'Hotel Ajanta',        'stars': 3, 'price': '₹1,500/night', 'distance': '3 km',  'phone': '+91-836-2265555'},
                    {'name': 'Clarks Inn Suites',   'stars': 4, 'price': '₹3,200/night', 'distance': '4 km',  'phone': '+91-836-4200100'},
                    {'name': 'Hotel Kailash',       'stars': 2, 'price': '₹800/night',   'distance': '1 km',  'phone': '+91-836-2362100'},
                ],
            },
            'Dharwad': {
                'rest_stops': [
                    {'name': 'Dharwad Bus Stand Rest Area', 'distance': '1 km',  'amenities': ['Parking', 'Toilets', 'Food'],    'rating': 3.9},
                    {'name': 'Nrupatunga Road Dhaba',       'distance': '4 km',  'amenities': ['Parking', 'Restaurant'],         'rating': 4.0},
                    {'name': 'SH 34 Wayside Amenity',       'distance': '8 km',  'amenities': ['Parking', 'Toilets', 'Fuel'],    'rating': 3.7},
                ],
                'hotels': [
                    {'name': 'Hotel Swagath',       'stars': 3, 'price': '₹1,100/night', 'distance': '2 km',  'phone': '+91-836-2447788'},
                    {'name': 'Hotel Nrupatunga',    'stars': 2, 'price': '₹750/night',   'distance': '1 km',  'phone': '+91-836-2441234'},
                    {'name': 'Pai Viceroy',         'stars': 4, 'price': '₹2,800/night', 'distance': '3 km',  'phone': '+91-836-2460000'},
                ],
            },
            'Bengaluru': {
                'rest_stops': [
                    {'name': 'Hebbal Flyover Rest Zone',    'distance': '6 km',  'amenities': ['Parking', 'Food Court', 'ATM'],  'rating': 4.2},
                    {'name': 'Electronic City Rest Area',   'distance': '18 km', 'amenities': ['Parking', 'Toilets', 'Fuel'],   'rating': 4.0},
                    {'name': 'Tumkur Road Dhaba Row',       'distance': '10 km', 'amenities': ['Parking', 'Restaurant', 'Fuel'],'rating': 4.1},
                ],
                'hotels': [
                    {'name': 'The Leela Palace',    'stars': 5, 'price': '₹18,000/night','distance': '8 km',  'phone': '+91-80-25211234'},
                    {'name': 'Taj MG Road',         'stars': 5, 'price': '₹15,000/night','distance': '10 km', 'phone': '+91-80-66604444'},
                    {'name': 'Ibis Bengaluru',      'stars': 3, 'price': '₹3,500/night', 'distance': '5 km',  'phone': '+91-80-67490000'},
                    {'name': 'Hotel Empire',        'stars': 3, 'price': '₹2,200/night', 'distance': '7 km',  'phone': '+91-80-22970000'},
                ],
            },
            'Mysuru': {
                'rest_stops': [
                    {'name': 'Mysore Palace Road Rest',     'distance': '2 km',  'amenities': ['Parking', 'Toilets', 'Food'],   'rating': 4.3},
                    {'name': 'NH 275 Wayside Amenity',      'distance': '15 km', 'amenities': ['Parking', 'Fuel', 'Restaurant'],'rating': 4.0},
                    {'name': 'Chamundi Hill Viewpoint',     'distance': '8 km',  'amenities': ['Parking', 'Toilets', 'Snacks'], 'rating': 4.5},
                ],
                'hotels': [
                    {'name': 'Radisson Blu Mysore',  'stars': 5, 'price': '₹8,000/night', 'distance': '4 km',  'phone': '+91-821-4255555'},
                    {'name': 'Hotel Roopa',          'stars': 3, 'price': '₹1,800/night', 'distance': '2 km',  'phone': '+91-821-2422244'},
                    {'name': 'The Windflower Resort','stars': 4, 'price': '₹5,500/night', 'distance': '6 km',  'phone': '+91-821-2520101'},
                    {'name': 'Hotel Dasaprakash',    'stars': 3, 'price': '₹1,500/night', 'distance': '1 km',  'phone': '+91-821-2442444'},
                ],
            },
            'Mangaluru': {
                'rest_stops': [
                    {'name': 'NH 66 Coastal Rest Stop',     'distance': '5 km',  'amenities': ['Parking', 'Toilets', 'Seafood'], 'rating': 4.4},
                    {'name': 'Panambur Beach Parking',      'distance': '8 km',  'amenities': ['Parking', 'Toilets', 'Food'],    'rating': 4.2},
                    {'name': 'Surathkal Rest Area',         'distance': '12 km', 'amenities': ['Parking', 'Fuel', 'Restaurant'], 'rating': 3.9},
                ],
                'hotels': [
                    {'name': 'Gateway Hotel',        'stars': 5, 'price': '₹7,500/night', 'distance': '3 km',  'phone': '+91-824-6660420'},
                    {'name': 'Hotel Moti Mahal',     'stars': 3, 'price': '₹2,000/night', 'distance': '2 km',  'phone': '+91-824-2441411'},
                    {'name': 'Goldfinch Hotel',      'stars': 4, 'price': '₹4,500/night', 'distance': '5 km',  'phone': '+91-824-2212121'},
                ],
            },
            'Belagavi': {
                'rest_stops': [
                    {'name': 'Belagavi Fort Road Rest',     'distance': '3 km',  'amenities': ['Parking', 'Toilets', 'Food'],   'rating': 3.8},
                    {'name': 'NH 48 Belagavi Bypass',       'distance': '10 km', 'amenities': ['Parking', 'Fuel', 'Dhaba'],     'rating': 4.0},
                ],
                'hotels': [
                    {'name': 'Hotel Sanman',         'stars': 3, 'price': '₹1,400/night', 'distance': '2 km',  'phone': '+91-831-2420777'},
                    {'name': 'Hotel Deluxe',         'stars': 2, 'price': '₹900/night',   'distance': '1 km',  'phone': '+91-831-2421234'},
                    {'name': 'Pai Comforts',         'stars': 3, 'price': '₹2,000/night', 'distance': '4 km',  'phone': '+91-831-2460000'},
                ],
            },
            'Shivamogga': {
                'rest_stops': [
                    {'name': 'Tunga River Rest Point',      'distance': '4 km',  'amenities': ['Parking', 'Toilets', 'Food'],   'rating': 4.1},
                    {'name': 'Jog Falls Road Dhaba',        'distance': '20 km', 'amenities': ['Parking', 'Restaurant', 'Fuel'],'rating': 4.3},
                ],
                'hotels': [
                    {'name': 'Hotel Woodlands',      'stars': 3, 'price': '₹1,300/night', 'distance': '2 km',  'phone': '+91-8182-222333'},
                    {'name': 'Hotel Sagar',          'stars': 2, 'price': '₹800/night',   'distance': '1 km',  'phone': '+91-8182-221111'},
                ],
            },
            'Kalaburagi': {
                'rest_stops': [
                    {'name': 'NH 50 Wayside Amenity',       'distance': '8 km',  'amenities': ['Parking', 'Toilets', 'Fuel'],   'rating': 3.7},
                    {'name': 'Gulbarga Bus Stand Rest',     'distance': '2 km',  'amenities': ['Parking', 'Food', 'Toilets'],   'rating': 3.6},
                ],
                'hotels': [
                    {'name': 'Hotel Pariwar',        'stars': 3, 'price': '₹1,200/night', 'distance': '2 km',  'phone': '+91-8472-222444'},
                    {'name': 'Hotel Aditya',         'stars': 2, 'price': '₹850/night',   'distance': '1 km',  'phone': '+91-8472-221234'},
                ],
            },
            'Ballari': {
                'rest_stops': [
                    {'name': 'Bellary Steel Plant Road',    'distance': '6 km',  'amenities': ['Parking', 'Toilets', 'Dhaba'],  'rating': 3.8},
                    {'name': 'NH 67 Rest Zone',             'distance': '12 km', 'amenities': ['Parking', 'Fuel', 'Food'],      'rating': 3.9},
                ],
                'hotels': [
                    {'name': 'Hotel Vijay Residency', 'stars': 3, 'price': '₹1,100/night','distance': '2 km',  'phone': '+91-8392-222555'},
                    {'name': 'Hotel Shree',           'stars': 2, 'price': '₹750/night',  'distance': '1 km',  'phone': '+91-8392-221000'},
                ],
            },
            'Tumakuru': {
                'rest_stops': [
                    {'name': 'NH 4 Tumkur Rest Area',       'distance': '5 km',  'amenities': ['Parking', 'Toilets', 'Food'],   'rating': 4.0},
                    {'name': 'Sira Road Dhaba',             'distance': '10 km', 'amenities': ['Parking', 'Restaurant', 'Fuel'],'rating': 3.9},
                ],
                'hotels': [
                    {'name': 'Hotel Mayura',         'stars': 3, 'price': '₹1,200/night', 'distance': '2 km',  'phone': '+91-816-2272222'},
                    {'name': 'Hotel Rajahamsa',      'stars': 2, 'price': '₹900/night',   'distance': '1 km',  'phone': '+91-816-2271111'},
                ],
            },
            'Bidar': {
                'rest_stops': [
                    {'name': 'Bidar Fort Road Rest',        'distance': '3 km',  'amenities': ['Parking', 'Toilets', 'Snacks'], 'rating': 3.8},
                    {'name': 'NH 65 Wayside Stop',          'distance': '9 km',  'amenities': ['Parking', 'Fuel', 'Dhaba'],     'rating': 3.7},
                ],
                'hotels': [
                    {'name': 'Hotel Mayura Barid Shahi','stars': 3,'price': '₹1,000/night','distance': '2 km', 'phone': '+91-8482-228888'},
                    {'name': 'Hotel Ashoka',          'stars': 2, 'price': '₹700/night',  'distance': '1 km',  'phone': '+91-8482-221234'},
                ],
            },
            'Vijayapura': {
                'rest_stops': [
                    {'name': 'Gol Gumbaz Road Rest',        'distance': '2 km',  'amenities': ['Parking', 'Toilets', 'Food'],   'rating': 4.0},
                    {'name': 'NH 218 Wayside Amenity',      'distance': '10 km', 'amenities': ['Parking', 'Fuel', 'Restaurant'],'rating': 3.8},
                ],
                'hotels': [
                    {'name': 'Hotel Madhuvan',       'stars': 3, 'price': '₹1,100/night', 'distance': '2 km',  'phone': '+91-8352-255555'},
                    {'name': 'Hotel Pearl',          'stars': 2, 'price': '₹800/night',   'distance': '1 km',  'phone': '+91-8352-251234'},
                ],
            },
            'Hyderabad': {
                'rest_stops': [
                    {'name': 'ORR Rest Plaza Shamshabad',   'distance': '15 km', 'amenities': ['Parking', 'Food Court', 'ATM', 'Fuel'], 'rating': 4.3},
                    {'name': 'Mehdipatnam Rest Area',       'distance': '5 km',  'amenities': ['Parking', 'Toilets', 'Food'],            'rating': 4.0},
                ],
                'hotels': [
                    {'name': 'Taj Falaknuma Palace', 'stars': 5, 'price': '₹35,000/night','distance': '8 km',  'phone': '+91-40-66298585'},
                    {'name': 'Novotel Hyderabad',    'stars': 4, 'price': '₹6,500/night', 'distance': '12 km', 'phone': '+91-40-66191234'},
                    {'name': 'Hotel Minerva Grand',  'stars': 3, 'price': '₹2,500/night', 'distance': '4 km',  'phone': '+91-40-23234567'},
                ],
            },
            'Mumbai': {
                'rest_stops': [
                    {'name': 'Mumbai-Pune Expressway Rest', 'distance': '20 km', 'amenities': ['Parking', 'Food Court', 'ATM', 'Fuel'], 'rating': 4.4},
                    {'name': 'Bandra-Worli Sea Link Rest',  'distance': '8 km',  'amenities': ['Parking', 'Toilets'],                   'rating': 3.9},
                ],
                'hotels': [
                    {'name': 'The Taj Mahal Palace', 'stars': 5, 'price': '₹40,000/night','distance': '10 km', 'phone': '+91-22-66653366'},
                    {'name': 'Trident Nariman Point','stars': 5, 'price': '₹18,000/night','distance': '9 km',  'phone': '+91-22-66321234'},
                    {'name': 'Hotel Residency',      'stars': 3, 'price': '₹3,500/night', 'distance': '5 km',  'phone': '+91-22-22625525'},
                ],
            },
            'Delhi': {
                'rest_stops': [
                    {'name': 'NH 44 Delhi Rest Plaza',      'distance': '18 km', 'amenities': ['Parking', 'Food Court', 'ATM', 'Fuel'], 'rating': 4.2},
                    {'name': 'Dhaula Kuan Rest Area',       'distance': '6 km',  'amenities': ['Parking', 'Toilets', 'Food'],            'rating': 4.0},
                ],
                'hotels': [
                    {'name': 'The Imperial New Delhi',  'stars': 5, 'price': '₹25,000/night','distance': '8 km',  'phone': '+91-11-23341234'},
                    {'name': 'Radisson Blu Delhi',      'stars': 4, 'price': '₹8,000/night', 'distance': '10 km', 'phone': '+91-11-26779191'},
                    {'name': 'Hotel Broadway',          'stars': 3, 'price': '₹3,000/night', 'distance': '5 km',  'phone': '+91-11-43663600'},
                ],
            },
            'Chennai': {
                'rest_stops': [
                    {'name': 'ECR Rest Stop',               'distance': '12 km', 'amenities': ['Parking', 'Food', 'Toilets', 'Fuel'],   'rating': 4.1},
                    {'name': 'NH 48 Chennai Bypass',        'distance': '20 km', 'amenities': ['Parking', 'Restaurant', 'Fuel'],        'rating': 4.0},
                ],
                'hotels': [
                    {'name': 'ITC Grand Chola',      'stars': 5, 'price': '₹20,000/night','distance': '8 km',  'phone': '+91-44-22200000'},
                    {'name': 'Hyatt Regency Chennai','stars': 5, 'price': '₹12,000/night','distance': '6 km',  'phone': '+91-44-61001234'},
                    {'name': 'Hotel Palmgrove',      'stars': 3, 'price': '₹3,200/night', 'distance': '4 km',  'phone': '+91-44-28111234'},
                ],
            },
            'Pune': {
                'rest_stops': [
                    {'name': 'Mumbai-Pune Expressway Rest', 'distance': '15 km', 'amenities': ['Parking', 'Food Court', 'ATM', 'Fuel'], 'rating': 4.5},
                    {'name': 'Katraj Rest Area',            'distance': '8 km',  'amenities': ['Parking', 'Toilets', 'Food'],            'rating': 4.0},
                ],
                'hotels': [
                    {'name': 'JW Marriott Pune',     'stars': 5, 'price': '₹14,000/night','distance': '6 km',  'phone': '+91-20-66831000'},
                    {'name': 'Hotel Sunderban',      'stars': 3, 'price': '₹2,500/night', 'distance': '3 km',  'phone': '+91-20-26122222'},
                    {'name': 'Hotel Shreyas',        'stars': 2, 'price': '₹1,200/night', 'distance': '2 km',  'phone': '+91-20-24451234'},
                ],
            },
        }
        return db.get(district, db.get('Hubballi'))
    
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
