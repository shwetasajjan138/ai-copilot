"""
Network Troubleshooting Tool for AI Co-Pilot
Helps diagnose connection issues
"""

import socket
import subprocess
import platform
import sys

def get_all_ips():
    """Get all network IP addresses"""
    ips = []
    
    # Method 1: Primary IP
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        ips.append(('Hostname IP', local_ip))
    except:
        pass
    
    # Method 2: Connect to external server
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        network_ip = s.getsockname()[0]
        s.close()
        ips.append(('Network IP', network_ip))
    except:
        pass
    
    # Method 3: All interfaces (Windows)
    if platform.system() == 'Windows':
        try:
            result = subprocess.run(['ipconfig'], capture_output=True, text=True)
            lines = result.stdout.split('\n')
            for i, line in enumerate(lines):
                if 'IPv4 Address' in line:
                    ip = line.split(':')[-1].strip()
                    if ip and not ip.startswith('169.254'):  # Skip APIPA addresses
                        adapter_name = 'Unknown'
                        # Look backwards for adapter name
                        for j in range(i-1, max(0, i-10), -1):
                            if 'adapter' in lines[j].lower():
                                adapter_name = lines[j].strip().rstrip(':')
                                break
                        ips.append((adapter_name, ip))
        except:
            pass
    
    return ips

def check_port_open(port=5000):
    """Check if port is available"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result == 0
    except:
        return False

def check_firewall():
    """Check Windows Firewall status"""
    if platform.system() != 'Windows':
        return None
    
    try:
        result = subprocess.run(
            ['netsh', 'advfirewall', 'firewall', 'show', 'rule', 'name=all'],
            capture_output=True,
            text=True
        )
        
        has_python_rule = 'AI Co-Pilot' in result.stdout or 'Python' in result.stdout
        return has_python_rule
    except:
        return None

def main():
    print("\n" + "="*70)
    print("  AI Co-Pilot - Network Troubleshooting Tool")
    print("="*70 + "\n")
    
    # Get all IPs
    print("1. NETWORK IP ADDRESSES")
    print("-" * 70)
    ips = get_all_ips()
    
    if not ips:
        print("   ERROR: Could not detect any IP addresses!")
        print("   Make sure you're connected to a network.\n")
    else:
        print("   Your device IP addresses:\n")
        for name, ip in ips:
            print(f"   {name:30} {ip}")
        
        print("\n   Access URLs from mobile device:\n")
        seen_ips = set()
        for name, ip in ips:
            if ip not in seen_ips and not ip.startswith('127.'):
                print(f"   http://{ip}:5000")
                seen_ips.add(ip)
    
    # Check port
    print("\n2. PORT STATUS")
    print("-" * 70)
    port_open = check_port_open()
    if port_open:
        print("   Port 5000: OPEN (Server is running)")
    else:
        print("   Port 5000: CLOSED (Server is NOT running)")
        print("   Run 'python app.py' to start the server")
    
    # Check firewall
    print("\n3. FIREWALL STATUS")
    print("-" * 70)
    firewall_status = check_firewall()
    if firewall_status is None:
        print("   Could not check firewall status")
    elif firewall_status:
        print("   Firewall: CONFIGURED (Python rules found)")
    else:
        print("   Firewall: NOT CONFIGURED")
        print("   Run 'setup_firewall.bat' as Administrator to configure")
    
    # Network info
    print("\n4. NETWORK INFORMATION")
    print("-" * 70)
    print(f"   Operating System: {platform.system()} {platform.release()}")
    print(f"   Hostname: {socket.gethostname()}")
    
    # Recommendations
    print("\n5. TROUBLESHOOTING STEPS")
    print("-" * 70)
    print("   If you can't connect from your phone:\n")
    print("   1. Make sure phone and computer are on SAME WiFi network")
    print("   2. Disable VPN on both devices")
    print("   3. Run setup_firewall.bat as Administrator")
    print("   4. Try disabling Windows Firewall temporarily")
    print("   5. Check router settings (AP Isolation should be OFF)")
    print("   6. Try using mobile hotspot from phone")
    
    # QR Code suggestion
    print("\n6. EASY ACCESS")
    print("-" * 70)
    if ips:
        primary_ip = next((ip for name, ip in ips if not ip.startswith('127.')), None)
        if primary_ip:
            url = f"http://{primary_ip}:5000"
            print(f"   Primary URL: {url}")
            print(f"\n   Generate QR code:")
            print(f"   python -m pip install qrcode[pil]")
            print(f"   python -c \"import qrcode; qrcode.make('{url}').save('qr.png')\"")
            print(f"   Then scan qr.png with your phone camera")
    
    print("\n" + "="*70 + "\n")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to exit...")
