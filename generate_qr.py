"""
QR Code Generator for AI Co-Pilot
Generates QR code for easy mobile access
"""

import socket
import sys

def get_network_ip():
    """Get the network IP address"""
    try:
        # Method 1: Connect to external server
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        pass
    
    try:
        # Method 2: Hostname
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        if not ip.startswith('127.'):
            return ip
    except:
        pass
    
    return None

def generate_qr_code():
    """Generate QR code for the app URL"""
    try:
        import qrcode
    except ImportError:
        print("Installing qrcode library...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "qrcode[pil]"])
        import qrcode
    
    ip = get_network_ip()
    
    if not ip:
        print("ERROR: Could not detect network IP address")
        print("Make sure you're connected to WiFi")
        return
    
    url = f"http://{ip}:5000"
    
    print("\n" + "="*60)
    print("  AI Co-Pilot - QR Code Generator")
    print("="*60)
    print(f"\nGenerating QR code for: {url}\n")
    
    # Generate QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    # Save as image
    img = qr.make_image(fill_color="black", back_color="white")
    img.save('ai_copilot_qr.png')
    
    print("SUCCESS! QR code saved as: ai_copilot_qr.png")
    print("\nHow to use:")
    print("1. Open ai_copilot_qr.png")
    print("2. Scan with your phone camera")
    print("3. Tap the notification to open the app")
    print("\nOR manually enter in phone browser:")
    print(f"   {url}")
    print("\n" + "="*60 + "\n")
    
    # Try to open the image
    try:
        import os
        if sys.platform == 'win32':
            os.startfile('ai_copilot_qr.png')
        elif sys.platform == 'darwin':
            os.system('open ai_copilot_qr.png')
        else:
            os.system('xdg-open ai_copilot_qr.png')
        print("QR code opened in default image viewer\n")
    except:
        print("Please open ai_copilot_qr.png manually\n")

if __name__ == '__main__':
    try:
        generate_qr_code()
    except Exception as e:
        print(f"\nError: {e}")
    
    input("Press Enter to exit...")
