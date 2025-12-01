@echo off
REM Batch script to set up YouTube API environment variables
REM Run this script before using the scraper: setup_env.bat

echo Setting up YouTube API environment variables...

REM Set YouTube API Key
set YOUTUBE_API_KEY=AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M
echo [OK] YOUTUBE_API_KEY set

REM Disable SSL verification (for corporate networks with SSL inspection)
set DISABLE_SSL_VERIFY=1
echo [OK] DISABLE_SSL_VERIFY set (SSL certificate verification disabled)

echo.
echo Environment variables configured for this session.
echo You can now run: python main.py --platform youtube --url "URL" --limit 200
echo.
echo Note: These variables are only set for the current CMD session.
echo To make them permanent, run: setx YOUTUBE_API_KEY "AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M"

