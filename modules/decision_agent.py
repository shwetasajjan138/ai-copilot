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
        
        # High risk recommendations
        if risk_level == 2:
            if fatigue_data['fatigue_detected']:
                recommendations.append('⚠️ CRITICAL: Pull over and rest immediately')
                actions.append('emergency_stop')
            
            if driving_data['speed'] > 100:
                recommendations.append('⚠️ Reduce speed immediately')
                actions.append('reduce_speed')
            
            if driving_data['weather'] in ['Fog', 'Snow', 'Rain']:
                recommendations.append('⚠️ Switch to safe driving mode')
                actions.append('safe_mode')
            
            recommendations.append('⚠️ Consider alternate route')
            
        # Medium risk recommendations
        elif risk_level == 1:
            if driving_data['speed'] > 80:
                recommendations.append('⚡ Moderate speed recommended')
                actions.append('moderate_speed')
            
            if fatigue_data['alertness_score'] < 60:
                recommendations.append('⚡ Take a break soon')
            
            if driving_data['traffic_density'] > 70:
                recommendations.append('⚡ Maintain safe distance')
                actions.append('increase_distance')
        
        # Low risk - general tips
        else:
            recommendations.append('✓ Driving conditions are good')
            recommendations.append('✓ Maintain current speed and alertness')
        
        # Specific factor-based recommendations
        for factor in risk_factors:
            if 'weather' in factor.lower() and 'Rain' in factor:
                recommendations.append('🌧️ Turn on headlights and wipers')
            elif 'traffic' in factor.lower():
                recommendations.append('🚗 Stay alert in heavy traffic')
        
        return {
            'recommendations': recommendations,
            'actions': actions,
            'suggested_speed': self._calculate_safe_speed(driving_data, risk_level),
            'suggested_mode': self._suggest_mode(risk_level)
        }
    
    def _calculate_safe_speed(self, driving_data, risk_level):
        """Calculate safe speed recommendation"""
        current_speed = driving_data['speed']
        
        if risk_level == 2:
            return min(current_speed * 0.6, 60)
        elif risk_level == 1:
            return min(current_speed * 0.8, 80)
        else:
            return min(current_speed, 120)
    
    def _suggest_mode(self, risk_level):
        """Suggest driving mode"""
        if risk_level == 2:
            return 'Safe Mode'
        elif risk_level == 1:
            return 'Eco Mode'
        else:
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
