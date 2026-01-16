@echo off
REM Public Access Setup for Summarix
echo.
echo ========================================
echo   Summarix - PUBLIC ACCESS GUIDE
echo ========================================
echo.
echo OPTION 1: Same WiFi (Local Network)
echo ---
echo URL: http://192.168.1.3:8520
echo (Share this with friends on same WiFi)
echo.
echo OPTION 2: Different WiFi/Internet (BEST)
echo ---
echo Download Cloudflare Warp:
echo https://1.1.1.1/
echo.
echo OR use LocalTunnel (Free):
echo 1. npm install -g localtunnel
echo 2. lt --port 8520 --subdomain summarix-yourname
echo 3. Share the URL: https://summarix-yourname.loca.lt
echo.
echo OPTION 3: Use Python SimpleHTTPServer (Temporary)
echo ---
echo Share your public IP with port 8520
echo Public IP: https://www.whatismyipaddress.com/
echo URL: http://YOUR_PUBLIC_IP:8520
echo.
echo NOTE: Make sure Ollama server is running!
echo.
pause
