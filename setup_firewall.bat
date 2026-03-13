@echo off
echo ========================================
echo AI Co-Pilot - Firewall Configuration
echo ========================================
echo.
echo This script will add firewall rules to allow network access
echo.

REM Check for admin privileges
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script requires Administrator privileges
    echo.
    echo Please right-click this file and select "Run as administrator"
    echo.
    pause
    exit /b 1
)

echo Adding firewall rule for Python (port 5000)...
echo.

REM Remove existing rules (if any)
netsh advfirewall firewall delete rule name="AI Co-Pilot - Python" >nul 2>&1

REM Add inbound rule for port 5000
netsh advfirewall firewall add rule name="AI Co-Pilot - Python" dir=in action=allow protocol=TCP localport=5000

REM Add inbound rule for Python executable
netsh advfirewall firewall add rule name="AI Co-Pilot - Python App" dir=in action=allow program="%SystemRoot%\System32\python.exe"
netsh advfirewall firewall add rule name="AI Co-Pilot - Python App 2" dir=in action=allow program="C:\Program Files\Python310\python.exe"

echo.
echo ========================================
echo SUCCESS! Firewall configured
echo ========================================
echo.
echo You can now access the app from other devices on your network
echo.
pause
