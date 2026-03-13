import random

class DecisionAgent:
    def __init__(self):
        self.current_mode = 'Normal'
        self.speed_limit = 120
        
    def generate_recommendations(self, risk_analysis, driving_data, fatigue_data):
        """Generate driving recommendations based on risk analysis"""
        recommendations = []
        actions = []
        
        risk_level = risk_analysis['risk_level']
        risk_factors = risk_analysis['risk_factors']
        weather = driving_data.get('weather', 'Clear')
        traffic_density = driving_data.get('traffic_density', 0)
        traffic_level = driving_data.get('traffic_level', 'Low')
        
        # Weather-based recommendations
        if weather == 'Rain':
            recommendations.append('⚠️ Rain detected. Reduce speed and drive carefully.')
            recommendations.append('🌧️ Turn on headlights and wipers')
            actions.append('reduce_speed')
        elif weather == 'Fog':
            recommendations.append('⚠️ Fog detected. Use fog lights and reduce speed.')
            recommendations.append('🌫️ Maintain safe distance from vehicles ahead')
            actions.append('safe_mode')
        elif weather == 'Snow':
            recommendations.append('⚠️ Snow conditions. Drive very slowly and carefully.')
            actions.append('emergency_slow')
        
        # Traffic-based recommendations
        if traffic_density > 70:
            recommendations.append('⚠️ Heavy traffic ahead. Maintain safe distance.')
            recommendations.append('🚗 Stay alert and avoid sudden lane changes')
            actions.append('increase_distance')
        elif traffic_density > 40:
            recommendations.append('⚡ Moderate traffic. Drive cautiously.')
        
        # Combined weather and traffic
        if weather in ['Rain', 'Fog'] and traffic_density > 70:
            recommendations.append('🛑 CAUTION: Poor weather + Heavy traffic. Extra care needed!')
            actions.append('safe_mode')
        
        # Clear conditions
        if weather == 'Clear' and traffic_density < 40:
            recommendations.append('✅ Driving conditions are safe.')
            recommendations.append('✅ Weather is clear and traffic is light')
        
        # High risk recommendations
        if risk_level == 2:
            if fatigue_data['fatigue_detected']:
                recommendations.append('⚠️ CRITICAL: Pull over and rest immediately')
                actions.append('emergency_stop')
            
            if driving_data['speed'] > 100:
                recommendations.append('⚠️ Reduce speed immediately')
                actions.append('reduce_speed')
            
            recommendations.append('⚠️ Consider alternate route')
            
        # Medium risk recommendations
        elif risk_level == 1:
            if driving_data['speed'] > 80:
                recommendations.append('⚡ Moderate speed recommended')
                actions.append('moderate_speed')
            
            if fatigue_data['alertness_score'] < 60:
                recommendations.append('⚡ Take a break soon')
        
        # Fatigue-specific recommendations
        if fatigue_data['alertness_score'] < 50:
            recommendations.append('😴 Driver fatigue detected. Rest immediately!')
        elif fatigue_data['alertness_score'] < 70:
            recommendations.append('😪 Low alertness. Consider taking a break.')
        
        return {
            'recommendations': recommendations,
            'actions': actions,
            'suggested_speed': self._calculate_safe_speed(driving_data, risk_level, weather, traffic_density),
            'suggested_mode': self._suggest_mode(risk_level, weather, traffic_density)
        }
    
    def _calculate_safe_speed(self, driving_data, risk_level, weather='Clear', traffic_density=0):
        """Calculate safe speed recommendation based on conditions"""
        current_speed = driving_data['speed']
        safe_speed = current_speed
        
        # Base speed reduction by risk level
        if risk_level == 2:
            safe_speed = min(current_speed * 0.6, 60)
        elif risk_level == 1:
            safe_speed = min(current_speed * 0.8, 80)
        
        # Weather-based speed reduction
        if weather == 'Rain':
            safe_speed = min(safe_speed * 0.8, 70)
        elif weather == 'Fog':
            safe_speed = min(safe_speed * 0.6, 50)
        elif weather == 'Snow':
            safe_speed = min(safe_speed * 0.5, 40)
        
        # Traffic-based speed adjustment
        if traffic_density > 70:
            safe_speed = min(safe_speed, 60)
        elif traffic_density > 40:
            safe_speed = min(safe_speed, 80)
        
        return round(safe_speed, 1)
    
    def _suggest_mode(self, risk_level, weather='Clear', traffic_density=0):
        """Suggest driving mode based on conditions"""
        # Critical conditions
        if weather in ['Fog', 'Snow'] or traffic_density > 80:
            return 'Safe Mode'
        
        # High risk
        if risk_level == 2:
            return 'Safe Mode'
        
        # Medium risk or rain
        if risk_level == 1 or weather == 'Rain':
            return 'Eco Mode'
        
        # Normal conditions
        return 'Normal Mode'
    
    def execute_actions(self, actions, current_speed):
        """Simulate automatic vehicle actions"""
        executed = []
        new_speed = current_speed
        new_mode = self.current_mode
        
        for action in actions:
            if action == 'reduce_speed':
                new_speed = current_speed * 0.6
                executed.append(f'Speed reduced to {new_speed:.1f} km/h')
            
            elif action == 'moderate_speed':
                new_speed = min(current_speed * 0.8, 80)
                executed.append(f'Speed moderated to {new_speed:.1f} km/h')
            
            elif action == 'safe_mode':
                new_mode = 'Safe Mode'
                executed.append('Switched to Safe Driving Mode')
            
            elif action == 'emergency_stop':
                executed.append('Emergency protocol activated')
            
            elif action == 'increase_distance':
                executed.append('Increased following distance')
        
        self.current_mode = new_mode
        
        return {
            'executed_actions': executed,
            'new_speed': new_speed,
            'new_mode': new_mode
        }
