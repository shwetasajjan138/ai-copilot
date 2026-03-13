import requests
from datetime import datetime

class GPSTracker:
    def __init__(self, google_maps_api_key=None):
        self.api_key = google_maps_api_key or "YOUR_GOOGLE_MAPS_API_KEY"
        self.current_location = None
        self.last_update = None
        
    def get_current_location(self):
        """Get current GPS location (simulated or real)"""
        # In production, this would use actual GPS hardware
        # For now, returns last known location or default
        if self.current_location:
            return self.current_location
        return {'lat': 15.3647, 'lon': 75.1240, 'accuracy': 10}
    
    def update_location(self, lat, lon, accuracy=10):
        """Update current GPS location"""
        self.current_location = {
            'lat': lat,
            'lon': lon,
            'accuracy': accuracy,
            'timestamp': datetime.now().isoformat()
        }
        self.last_update = datetime.now()
        return self.current_location
    
    def get_real_traffic(self, origin_lat, origin_lon, dest_lat=None, dest_lon=None):
        """Get real traffic data from Google Maps API"""
        try:
            # If no destination, check traffic around origin
            if dest_lat is None or dest_lon is None:
                # Use nearby point (5km away) as destination
                dest_lat = origin_lat + 0.045
                dest_lon = origin_lon + 0.045
            
            url = "https://maps.googleapis.com/maps/api/directions/json"
            params = {
                'origin': f"{origin_lat},{origin_lon}",
                'destination': f"{dest_lat},{dest_lon}",
                'departure_time': 'now',
                'traffic_model': 'best_guess',
                'key': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                
                if data['status'] == 'OK' and len(data['routes']) > 0:
                    route = data['routes'][0]['legs'][0]
                    
                    # Extract traffic info
                    duration = route['duration']['value']  # seconds
                    duration_in_traffic = route.get('duration_in_traffic', {}).get('value', duration)
                    
                    # Calculate traffic delay percentage
                    delay_ratio = (duration_in_traffic - duration) / duration if duration > 0 else 0
                    traffic_density = min(100, max(0, 50 + (delay_ratio * 100)))
                    
                    # Determine traffic level
                    if traffic_density < 40:
                        level = "Low"
                        color = "green"
                    elif traffic_density < 70:
                        level = "Medium"
                        color = "yellow"
                    else:
                        level = "High"
                        color = "red"
                    
                    return {
                        'density': round(traffic_density, 1),
                        'level': level,
                        'color': color,
                        'duration': duration,
                        'duration_in_traffic': duration_in_traffic,
                        'delay_minutes': round((duration_in_traffic - duration) / 60, 1),
                        'source': 'google_maps'
                    }
            
            return self._fallback_traffic()
            
        except Exception as e:
            print(f"Google Maps API Error: {e}")
            return self._fallback_traffic()
    
    def _fallback_traffic(self):
        """Fallback traffic data when API fails"""
        from datetime import datetime
        import random
        
        hour = datetime.now().hour
        
        if 8 <= hour <= 10 or 17 <= hour <= 19:
            density = random.uniform(70, 95)
            level = "High"
            color = "red"
        elif 22 <= hour or hour <= 5:
            density = random.uniform(5, 25)
            level = "Low"
            color = "green"
        else:
            density = random.uniform(35, 65)
            level = "Medium"
            color = "yellow"
        
        return {
            'density': round(density, 1),
            'level': level,
            'color': color,
            'source': 'simulated'
        }
    
    def get_route_info(self, origin_lat, origin_lon, dest_lat, dest_lon):
        """Get route information with traffic"""
        try:
            url = "https://maps.googleapis.com/maps/api/directions/json"
            params = {
                'origin': f"{origin_lat},{origin_lon}",
                'destination': f"{dest_lat},{dest_lon}",
                'departure_time': 'now',
                'alternatives': 'true',
                'traffic_model': 'best_guess',
                'key': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                
                if data['status'] == 'OK':
                    routes = []
                    for route in data['routes']:
                        leg = route['legs'][0]
                        routes.append({
                            'distance': leg['distance']['text'],
                            'duration': leg['duration']['text'],
                            'duration_in_traffic': leg.get('duration_in_traffic', {}).get('text', leg['duration']['text']),
                            'summary': route['summary']
                        })
                    return routes
            
            return []
            
        except Exception as e:
            print(f"Route API Error: {e}")
            return []
