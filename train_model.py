import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
import pickle
import os

def generate_training_data(n_samples=1000):
    """Generate synthetic training data for risk prediction"""
    np.random.seed(42)
    
    data = []
    for _ in range(n_samples):
        speed = np.random.uniform(0, 140)
        weather = np.random.choice([0, 1, 2, 3, 4], p=[0.5, 0.2, 0.15, 0.1, 0.05])
        traffic = np.random.uniform(0, 100)
        road_type = np.random.choice([0, 1, 2])
        alertness = np.random.uniform(20, 100)
        
        # Calculate risk level based on rules
        risk_score = 0
        
        if speed > 120:
            risk_score += 30
        elif speed > 100:
            risk_score += 15
        
        if weather in [2, 3, 4]:  # Rain, Fog, Snow
            risk_score += 20
        
        if traffic > 70:
            risk_score += 15
        
        if alertness < 50:
            risk_score += 30
        elif alertness < 70:
            risk_score += 15
        
        # Determine risk level
        if risk_score >= 60:
            risk_level = 2  # High
        elif risk_score >= 30:
            risk_level = 1  # Medium
        else:
            risk_level = 0  # Low
        
        data.append([speed, weather, traffic, road_type, alertness, risk_level])
    
    df = pd.DataFrame(data, columns=['speed', 'weather_encoded', 'traffic_density', 
                                      'road_type_encoded', 'alertness_score', 'risk_level'])
    return df

def train_model():
    """Train the risk prediction model"""
    print("Generating training data...")
    df = generate_training_data(1000)
    
    # Save training data
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/training_data.csv', index=False)
    print(f"Training data saved to data/training_data.csv")
    
    # Prepare features and target
    X = df.drop('risk_level', axis=1)
    y = df['risk_level']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train model
    print("\nTraining Random Forest model...")
    model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"\nModel Accuracy: {accuracy:.2%}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Low Risk', 'Medium Risk', 'High Risk']))
    
    # Feature importance
    print("\nFeature Importance:")
    for feature, importance in zip(X.columns, model.feature_importances_):
        print(f"  {feature}: {importance:.3f}")
    
    # Save model
    os.makedirs('models', exist_ok=True)
    with open('models/risk_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("\nModel saved to models/risk_model.pkl")
    
    return model

if __name__ == '__main__':
    train_model()
