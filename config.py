# AI Co-Pilot Configuration File

# Risk Thresholds
SPEED_HIGH_RISK = 120  # km/h
SPEED_MEDIUM_RISK = 100  # km/h

# Fatigue Detection
EYE_CLOSED_THRESHOLD = 15  # frames
YAWN_THRESHOLD = 20  # frames
ALERTNESS_LOW = 50  # score
ALERTNESS_MEDIUM = 70  # score

# Traffic Density
TRAFFIC_HIGH = 70  # percentage
TRAFFIC_MEDIUM = 40  # percentage

# Weather Risk Levels
WEATHER_HIGH_RISK = ['Fog', 'Snow']
WEATHER_MEDIUM_RISK = ['Rain']

# Dashboard Settings
DEFAULT_REFRESH_RATE = 2  # seconds
MAX_HISTORY_RECORDS = 50

# Model Settings
MODEL_PATH = 'models/risk_model.pkl'
TRAINING_DATA_PATH = 'data/training_data.csv'
TRAINING_SAMPLES = 1000

# Camera Settings
CAMERA_INDEX = 0  # Default webcam
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480

# API Settings
WEATHER_API_KEY = None  # Add your OpenWeatherMap API key here
WEATHER_API_TIMEOUT = 2  # seconds
