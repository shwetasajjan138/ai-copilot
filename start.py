"""
AI Co-Pilot - Universal Startup Script
One script to rule them all!
"""

import subprocess
import sys
import os
import time

def print_banner():
    print("\n" + "="*70)
    print("  🚗 AI Co-Pilot - Universal Startup")
    print("="*70)

def print_menu():
    print("\nHow do you want to access the app?\n")
    print("1. 🏠 Local Computer Only")
    print("   Access: http://localhost:5000")
    print("   Best for: Testing on same computer\n")
    
    print("2. 📱 Same WiFi Network")
    print("   Access: http://YOUR_IP:5000")
    print("   Best for: Phone and computer on same WiFi\n")
    
    print("3. 🌍 ANY WiFi Network (Ngrok)")
    print("   Access: https://abc123.ngrok.io")
    print("   Best for: Different WiFi, share with anyone\n")
    
    print("4. 📡 Mobile Hotspot")
    print("   Access: http://192.168.43.1:5000")
    print("   Best for: Use phone as WiFi router\n")
    
    print("5. 🔧 Troubleshooting Tools")
    print("   Network diagnostics and QR codes\n")
    
    print("6. ❌ Exit\n")

def start_local():
    """Start server for local access only"""
    print("\n" + "="*70)
    print("  Starting Local Server...")
    print("="*70)
    print("\n✅ Server will be accessible at:")
    print("   http://localhost:5000")
    print("   http://127.0.0.1:5000")
    print("\n⚠️  Only accessible from this computer")
    print("\nPress Ctrl+C to stop the server\n")
    print("="*70 + "\n")
    
    try:
        subprocess.run([sys.executable, 'app.py'])
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")

def start_network():
    """Start server for network access"""
    print("\n" + "="*70)
    print("  Starting Network Server...")
    print("="*70)
    
    # Check firewall
    print("\n⚠️  Make sure firewall is configured!")
    print("   Run: setup_firewall.bat (as Administrator)")
    
    choice = input("\nFirewall configured? (y/n): ")
    if choice.lower() != 'y':
        print("\nPlease configure firewall first:")
        print("1. Right-click setup_firewall.bat")
        print("2. Select 'Run as administrator'")
        print("3. Run this script again")
        return
    
    print("\n✅ Starting server...")
    print("\nServer will display access URLs automatically")
    print("Use the IP address shown to access from phone")
    print("\nPress Ctrl+C to stop the server\n")
    print("="*70 + "\n")
    
    try:
        subprocess.run([sys.executable, 'app.py'])
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")

def start_ngrok():
    """Start server with ngrok"""
    print("\n" + "="*70)
    print("  Starting with Ngrok (Public Access)...")
    print("="*70)
    
    # Check if ngrok is installed
    try:
        subprocess.run(['ngrok', 'version'], capture_output=True, check=True)
        print("\n✅ Ngrok is installed")
    except:
        print("\n❌ Ngrok is not installed!")
        print("\nInstallation steps:")
        print("1. Download: https://ngrok.com/download")
        print("2. Extract ZIP to project folder")
        print("3. Sign up: https://dashboard.ngrok.com/signup")
        print("4. Get token: https://dashboard.ngrok.com/get-started/your-authtoken")
        print("5. Run: ngrok config add-authtoken YOUR_TOKEN")
        
        choice = input("\nOpen download page? (y/n): ")
        if choice.lower() == 'y':
            import webbrowser
            webbrowser.open('https://ngrok.com/download')
        return
    
    print("\n📋 Instructions:")
    print("1. Keep this window open")
    print("2. Server will start automatically")
    print("3. Ngrok will create public URL")
    print("4. Access from ANY device, ANY WiFi")
    print("\nStarting in 3 seconds...")
    time.sleep(3)
    
    # Start Flask server in background
    print("\n🚀 Starting Flask server...")
    flask_process = subprocess.Popen(
        [sys.executable, 'app.py'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Wait for server to start
    time.sleep(5)
    
    # Start ngrok
    print("🌍 Starting Ngrok tunnel...")
    try:
        subprocess.run([sys.executable, 'setup_ngrok.py'])
    except KeyboardInterrupt:
        print("\n\n✅ Stopping...")
    finally:
        flask_process.kill()
        print("✅ Server stopped")

def start_hotspot():
    """Guide for mobile hotspot"""
    print("\n" + "="*70)
    print("  Mobile Hotspot Setup")
    print("="*70)
    
    print("\n📱 Step 1: Enable Hotspot on Phone")
    print("\nAndroid:")
    print("  Settings → Network & Internet → Hotspot & Tethering")
    print("  → Wi-Fi Hotspot → Turn On")
    print("\niOS:")
    print("  Settings → Personal Hotspot → Turn On")
    
    print("\n💻 Step 2: Connect Computer to Hotspot")
    print("  Connect to phone's WiFi network")
    print("  Enter the password shown on phone")
    
    input("\nPress Enter when connected...")
    
    print("\n🔍 Step 3: Finding IP Address...")
    try:
        subprocess.run([sys.executable, 'network_test.py'])
    except:
        print("\n⚠️  Could not run network_test.py")
        print("   Try manually: http://192.168.43.1:5000")
    
    print("\n🚀 Step 4: Start Server")
    choice = input("\nStart server now? (y/n): ")
    if choice.lower() == 'y':
        try:
            subprocess.run([sys.executable, 'app.py'])
        except KeyboardInterrupt:
            print("\n\n✅ Server stopped")

def troubleshooting():
    """Troubleshooting tools"""
    print("\n" + "="*70)
    print("  Troubleshooting Tools")
    print("="*70)
    
    print("\n1. 🔍 Network Diagnostics")
    print("2. 📱 Generate QR Code (Local IP)")
    print("3. 🌍 Generate QR Code (Ngrok URL)")
    print("4. 🔥 Configure Firewall")
    print("5. 🔙 Back to Main Menu")
    
    choice = input("\nSelect option (1-5): ")
    
    if choice == '1':
        print("\n🔍 Running network diagnostics...")
        subprocess.run([sys.executable, 'network_test.py'])
    elif choice == '2':
        print("\n📱 Generating QR code for local IP...")
        subprocess.run([sys.executable, 'generate_qr.py'])
    elif choice == '3':
        print("\n🌍 Generating QR code for Ngrok URL...")
        print("⚠️  Make sure Ngrok is running first!")
        input("Press Enter to continue...")
        subprocess.run([sys.executable, 'setup_ngrok.py'])
    elif choice == '4':
        print("\n🔥 Configuring firewall...")
        print("⚠️  This requires Administrator privileges")
        print("\nPlease:")
        print("1. Close this window")
        print("2. Right-click setup_firewall.bat")
        print("3. Select 'Run as administrator'")
        input("\nPress Enter to continue...")
    elif choice == '5':
        return
    else:
        print("\n❌ Invalid option")
    
    input("\nPress Enter to continue...")

def main():
    while True:
        print_banner()
        print_menu()
        
        choice = input("Select option (1-6): ")
        
        if choice == '1':
            start_local()
        elif choice == '2':
            start_network()
        elif choice == '3':
            start_ngrok()
        elif choice == '4':
            start_hotspot()
        elif choice == '5':
            troubleshooting()
        elif choice == '6':
            print("\n👋 Goodbye! Drive safely!\n")
            break
        else:
            print("\n❌ Invalid option. Please select 1-6.")
            time.sleep(2)

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye! Drive safely!\n")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        input("\nPress Enter to exit...")
