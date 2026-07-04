@echo off
title Thedal - Free Job Search
color 0A

echo ============================================================
echo      STARTING THEDAL - FREE JOB SEARCH
echo ============================================================
echo.
echo Please wait... The server is starting.
echo Your web browser will open automatically in a few seconds!
echo.
echo Note: Keep this window open while you are using the website.
echo To close the website server, just close this black window.
echo ============================================================
echo.

:: Run the python script using the virtual environment
"%~dp0.venv\Scripts\python.exe" "%~dp0Job_bot.py"

pause
