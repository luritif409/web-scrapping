@echo off
REM Batch script to PERMANENTLY set YouTube API environment variables
REM Run this script to set variables permanently for your user account
REM WARNING: This will set the variables permanently

echo Setting up PERMANENT YouTube API environment variables...
echo This will set the variables for your user account permanently.
echo.

set /p confirm="Continue? (Y/N): "
if /i not "%confirm%"=="Y" (
    echo Cancelled.
    exit /b
)

REM Set YouTube API Key permanently (User-level)
setx YOUTUBE_API_KEY "AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M"
if errorlevel 1 (
    echo [ERROR] Failed to set YOUTUBE_API_KEY
    exit /b 1
)
echo [OK] YOUTUBE_API_KEY set permanently

REM Set SSL verification disable permanently (User-level)
setx DISABLE_SSL_VERIFY "1"
if errorlevel 1 (
    echo [ERROR] Failed to set DISABLE_SSL_VERIFY
    exit /b 1
)
echo [OK] DISABLE_SSL_VERIFY set permanently

echo.
echo [SUCCESS] Environment variables set permanently!
echo Please restart your terminal/CMD for changes to take effect.
echo After restarting, you can run: python main.py --platform youtube --url "URL" --limit 200

