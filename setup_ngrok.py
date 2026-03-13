"""
Ngrok Setup for AI Co-Pilot
Provides public internet access from any WiFi network
"""

import subprocess
import sys
import os
import time
import json
import requests

def check_ngrok_installed():
    """Check if ngrok is installed"""
    try:
        result = subprocess.run(['ngrok', 'version'], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def install_ngrok():
    """Guide user to install ngrok"""
    print("\n" + "="*70)
    print("  NGROK NOT FOUND")
    print("="*70)
    print("\nNgrok is required for public internet access.")
    print("\nInstallation Steps:")
    print("\n1. Download ngrok:")
    print("   https://ngrok.com/download")
    print("\n2. Extract the ZIP file")
    print("\n3. Move ngrok.exe to one of these locations:")
    print("   - Same folder as this script")
    print("   - C:\\Windows\\System32")
    print("   - Add to PATH environment variable")
    print("\n4. Sign up for free account:")
    print("   https://dashboard.ngrok.com/signup")
    print("\n5. Get your authtoken:")
    print("   https://dashboard.ngrok.com/get-started/your-authtoken")
    print("\n6. Run: ngrok config add-authtoken YOUR_TOKEN")
    print("\n" + "="*70 + "\n")
    
    choice = input("Open ngrok download page? (y/n): ")
    if choice.lower() == 'y':
        import webbrowser
        webbrowser.open('https://ngrok.com/download')
    
    sys.exit(1)

def start_ngrok(port=5000):
    """Start ngrok tunnel"""
    print("\n" + "="*70)
    print("  Starting Ngrok Tunnel...")
    print("="*70)
    print(f"\nCreating public URL for port {port}...")
    
    # Start ngrok in background
    process = subprocess.Popen(
        ['ngrok', 'http', str(port), '--log=stdout'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # Wait for ngrok to start
    print("Waiting for ngrok to initialize...")
    time.sleep(3)
    
    # Get public URL from ngrok API
    try:
        response = requests.get('http://localhost:4040/api/tunnels')
        data = response.json()
        
        if 'tunnels' in data and len(data['tunnels']) > 0:
            public_url = data['tunnels'][0]['public_url']
            https_url = public_url.replace('http://', 'https://')
            
            print("\n" + "="*70)
            print("  SUCCESS! Ngrok Tunnel Active")
            print("="*70)
            print(f"\n🌍 PUBLIC URL (works from ANY WiFi):")
            print(f"   {https_url}")
            print(f"\n📱 Access from ANY device, ANYWHERE:")
            print(f"   1. Open browser on phone/tablet/computer")
            print(f"   2. Enter: {https_url}")
            print(f"   3. Works on ANY WiFi network!")
            print(f"\n✅ HTTPS enabled (camera will work)")
            print(f"✅ No firewall configuration needed")
            print(f"✅ No same WiFi requirement")
            print(f"✅ Share with anyone, anywhere")
            print("\n⚠️  Keep this window open while using the app")
            print("   Press Ctrl+C to stop the tunnel")
            print("\n" + "="*70 + "\n")
            
            return process, https_url
        else:
            print("\n❌ ERROR: Could not get ngrok URL")
            print("Check if ngrok authtoken is configured:")
            print("   ngrok config add-authtoken YOUR_TOKEN")
            process.kill()
            return None, None
            
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("\nMake sure:")
        print("1. Ngrok is properly installed")
        print("2. Authtoken is configured")
        print("3. Port 5000 is not already in use")
        process.kill()
        return None, None

def generate_qr_for_url(url):
    """Generate QR code for the public URL"""
    try:
        import qrcode
    except ImportError:
        print("\nInstalling qrcode library...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "qrcode[pil]"])
        import qrcode
    
    print("\nGenerating QR code...")
    
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    img.save('ngrok_qr.png')
    
    print("✅ QR code saved as: ngrok_qr.png")
    print("   Scan with phone to access instantly!")
    
    # Try to open the image
    try:
        if sys.platform == 'win32':
            os.startfile('ngrok_qr.png')
        elif sys.platform == 'darwin':
            os.system('open ngrok_qr.png')
        else:
            os.system('xdg-open ngrok_qr.png')
    except:
        pass

def main():
    print("\n" + "="*70)
    print("  AI Co-Pilot - Public Internet Access Setup")
    print("="*70)
    print("\nThis tool creates a public URL that works from ANY WiFi network")
    print("Perfect for:")
    print("  • Accessing from different WiFi networks")
    print("  • Sharing with friends/family")
    print("  • Testing on mobile data")
    print("  • Remote access")
    
    # Check if ngrok is installed
    if not check_ngrok_installed():
        install_ngrok()
    
    print("\n✅ Ngrok is installed")
    
    # Check if Flask app is running
    print("\nChecking if AI Co-Pilot server is running...")
    try:
        response = requests.get('http://localhost:5000', timeout=2)
        print("✅ Server is running on port 5000")
    except:
        print("\n⚠️  WARNING: Server is not running on port 5000")
        print("\nPlease start the server first:")
        print("   python app.py")
        print("\nThen run this script again.")
        input("\nPress Enter to exit...")
        sys.exit(1)
    
    # Start ngrok
    process, public_url = start_ngrok(5000)
    
    if process and public_url:
        # Generate QR code
        try:
            generate_qr_for_url(public_url)
        except Exception as e:
            print(f"\nCouldn't generate QR code: {e}")
        
        # Keep running
        try:
            print("\nNgrok tunnel is active. Press Ctrl+C to stop...\n")
            process.wait()
        except KeyboardInterrupt:
            print("\n\nStopping ngrok tunnel...")
            process.kill()
            print("✅ Tunnel stopped")
    
    print("\n" + "="*70 + "\n")

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    input("\nPress Enter to exit...")
