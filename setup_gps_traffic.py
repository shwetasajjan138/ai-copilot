"""
Setup Script for GPS & Traffic API Integration
Run this to configure your API keys
"""

import os
import re

def setup_api_keys():
    print("=" * 60)
    print("🚗 AI Co-Pilot - GPS & Traffic API Setup")
    print("=" * 60)
    print()
    
    # Get Google Maps API Key
    print("📍 Google Maps API Key Setup")
    print("-" * 60)
    print("Get your key from: https://console.cloud.google.com/")
    print("Enable: Directions API, Distance Matrix API")
    print()
    
    google_key = input("Enter your Google Maps API key (or press Enter to skip): ").strip()
    
    if google_key:
        # Update gps_tracker.py
        update_file(
            'modules/gps_tracker.py',
            'YOUR_GOOGLE_MAPS_API_KEY',
            google_key,
            'Google Maps API key'
        )
        
        # Update data_collection.py
        update_file(
            'modules/data_collection.py',
            'YOUR_GOOGLE_MAPS_API_KEY',
            google_key,
            'Google Maps API key'
        )
    
    print()
    print("=" * 60)
    print("✅ Setup Complete!")
    print("=" * 60)
    print()
    print("Next Steps:")
    print("1. Run: python app.py")
    print("2. Open: http://127.0.0.1:5000/dashboard")
    print("3. Allow GPS access when prompted")
    print("4. Check GPS accuracy badge (bottom-right)")
    print()
    print("📖 Read GPS_TRAFFIC_INTEGRATION.md for full documentation")
    print()

def update_file(filepath, old_text, new_text, description):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if old_text in content:
            content = content.replace(old_text, new_text)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            
            print(f"✅ Updated {description} in {filepath}")
        else:
            print(f"⚠️  Could not find placeholder in {filepath}")
    
    except Exception as e:
        print(f"❌ Error updating {filepath}: {e}")

if __name__ == '__main__':
    setup_api_keys()
