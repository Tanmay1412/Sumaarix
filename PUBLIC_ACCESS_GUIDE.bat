@echo off
echo.
echo ========================================
echo   Summarix - Public Access Setup
echo ========================================
echo.
echo Option 1: Share on Same WiFi Network
echo ---
echo Network IP: %COMPUTERNAME%
echo Link: http://192.168.1.3:8516
echo.
echo Option 2: Use Online Tunneling Service
echo ---
echo 1. Create free account at https://ngrok.com
echo 2. Install ngrok
echo 3. Run: ngrok http 8516
echo 4. Share the https:// link shown
echo.
echo Option 3: Deploy to Cloud (Heroku, Railway, etc.)
echo ---
echo See deployment guide in README.md
echo.
echo Current Status: App running at http://localhost:8516
echo.
pause
