import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

class RiskAnalyzer:
    def __init__(self, model_path='models/risk_model.pkl'):
        self.model_path = model_path
        self.model = self._load_model()
        self.feature_names = ['speed', 'weather_encoded', 'traffic_density', 
                              'road_type_encoded', 'alertness_score']
        
    def _load_model(self):
        """Load trained model or create new one"""
        if os.path.exists(self.model_path):
            with open(self.model_path, 'rb') as f:
                return pickle.load(f)
        return None
    
    def _encode_weather(self, weather):
        """Encode weather condition"""
        weather_map = {'Clear': 0, 'Cloudy': 1, 'Rain': 2, 'Fog': 3, 'Snow': 4}
        return weather_map.get(weather, 0)
    
    def _encode_road_type(self, road_type):
        """Encode road type"""
        road_map = {'Highway': 0, 'City': 1, 'Rural': 2}
        return road_map.get(road_type, 0)
    
    def prepare_features(self, driving_data, fatigue_data):
        """Prepare features for prediction"""
        features = {
            'speed': driving_data['speed'],
            'weather_encoded': self._encode_weather(driving_data['weather']),
            'traffic_density': driving_data['traffic_density'],
            'road_type_encoded': self._encode_road_type(driving_data['road_type']),
            'alertness_score': fatigue_data['alertness_score']
        }
        return np.array([list(features.values())])
    
    def analyze_risk(self, driving_data, fatigue_data):
        """Analyze risk level"""
        if self.model is None:
            return self._rule_based_risk(driving_data, fatigue_data)
        
        features = self.prepare_features(driving_data, fatigue_data)
        risk_level = self.model.predict(features)[0]
        risk_probability = self.model.predict_proba(features)[0]
        
        return {
            'risk_level': risk_level,
            'risk_score': max(risk_probability) * 100,
            'risk_factors': self._identify_risk_factors(driving_data, fatigue_data)
        }
    
    def _rule_based_risk(self, driving_data, fatigue_data):
        """Rule-based risk assessment when model not available"""
        risk_score = 0
        risk_factors = []
        
        # Speed risk
        if driving_data['speed'] > 120:
            risk_score += 30
            risk_factors.append('Excessive speed')
        elif driving_data['speed'] > 100:
            risk_score += 15
        
        # Weather risk
        if driving_data['weather'] in ['Rain', 'Fog', 'Snow']:
            risk_score += 20
            risk_factors.append(f'Poor weather: {driving_data["weather"]}')
        
        # Traffic risk
        if driving_data['traffic_density'] > 70:
            risk_score += 15
            risk_factors.append('High traffic density')
        
        # Fatigue risk
        if fatigue_data['fatigue_detected']:
            risk_score += 35
            risk_factors.append('Driver fatigue detected')
        elif fatigue_data['alertness_score'] < 50:
            risk_score += 20
            risk_factors.append('Low alertness')
        
        # Determine risk level
        if risk_score >= 60:
            risk_level = 2  # High
        elif risk_score >= 30:
            risk_level = 1  # Medium
        else:
            risk_level = 0  # Low
        
        return {
            'risk_level': risk_level,
            'risk_score': min(risk_score, 100),
            'risk_factors': risk_factors
        }
    
    def _identify_risk_factors(self, driving_data, fatigue_data):
        """Identify specific risk factors"""
        factors = []
        
        if driving_data['speed'] > 100:
            factors.append('High speed')
        if driving_data['weather'] in ['Rain', 'Fog', 'Snow']:
            factors.append(f'Adverse weather: {driving_data["weather"]}')
        if driving_data['traffic_density'] > 70:
            factors.append('Heavy traffic')
        if fatigue_data['fatigue_detected']:
            factors.append('Driver fatigue')
        
        return factors
