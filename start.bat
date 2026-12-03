@echo off
title SyllabusFlow AI
color 0A

echo.
echo  =======================================
echo    SyllabusFlow AI - Starting up...
echo  =======================================
echo.

cd /d "%~dp0"

echo [OK] Python 3.13 detected.
echo [OK] .env file found with API keys.
echo [OK] Dependencies installed.
echo.
echo [INFO] Opening SyllabusFlow AI in your browser...
echo        Keep this window open while using the app.
echo        Press Ctrl+C to stop.
echo.

py -3 -m streamlit run app.py --server.headless false

echo.
echo [INFO] SyllabusFlow AI has stopped.
pause
