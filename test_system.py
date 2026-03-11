"""
Test script to verify all modules are working correctly
"""
import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing imports...")
    try:
        import streamlit
        print("✓ Streamlit")
        import cv2
        print("✓ OpenCV")
        import numpy
        print("✓ NumPy")
        import pandas
        print("✓ Pandas")
        import sklearn
        print("✓ Scikit-learn")
        import scipy
        print("✓ Scipy")
        import plotly
        print("✓ Plotly")
        import requests
        print("✓ Requests")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_modules():
    """Test if custom modules work"""
    print("\nTesting custom modules...")
    try:
        from modules.data_collection import DataCollector
        collector = DataCollector()
        data = collector.collect_all_data()
        print(f"✓ Data Collection: {data['speed']:.1f} km/h")
        
        from modules.driver_monitoring import DriverMonitor
        monitor = DriverMonitor()
        fatigue = monitor._simulate_fatigue()
        print(f"✓ Driver Monitoring: Alertness {fatigue['alertness_score']:.0f}%")
        
        from modules.risk_analysis import RiskAnalyzer
        analyzer = RiskAnalyzer()
        risk = analyzer.analyze_risk(data, fatigue)
        print(f"✓ Risk Analysis: Risk level {risk['risk_level']}")
        
        from modules.decision_agent import DecisionAgent
        agent = DecisionAgent()
        recommendations = agent.generate_recommendations(risk, data, fatigue)
        print(f"✓ Decision Agent: {len(recommendations['recommendations'])} recommendations")
        
        return True
    except Exception as e:
        print(f"✗ Module error: {e}")
        return False

def test_directories():
    """Test if required directories exist"""
    print("\nTesting directory structure...")
    dirs = ['modules', 'models', 'data']
    all_exist = True
    for d in dirs:
        exists = os.path.exists(d)
        print(f"{'✓' if exists else '✗'} {d}/")
        all_exist = all_exist and exists
    return all_exist

def test_model():
    """Test if model exists or can be created"""
    print("\nTesting AI model...")
    if os.path.exists('models/risk_model.pkl'):
        print("✓ Model file exists")
        return True
    else:
        print("⚠ Model not found. Run 'python train_model.py' to create it.")
        return False

def main():
    print("=" * 50)
    print("AI Co-Pilot: System Test")
    print("=" * 50)
    print()
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Directories", test_directories()))
    results.append(("Modules", test_modules()))
    results.append(("Model", test_model()))
    
    print("\n" + "=" * 50)
    print("Test Summary")
    print("=" * 50)
    
    for name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{name}: {status}")
    
    all_passed = all(r[1] for r in results[:-1])  # Exclude model test
    
    print("\n" + "=" * 50)
    if all_passed:
        print("✓ All critical tests passed!")
        print("\nNext steps:")
        print("1. Run 'python train_model.py' to train the AI model")
        print("2. Run 'streamlit run app.py' to start the dashboard")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        print("\nTry running: pip install -r requirements.txt")
    print("=" * 50)

if __name__ == '__main__':
    main()
