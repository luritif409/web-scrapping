@echo off
REM Batch script to help install Playwright browsers on Windows
REM Run this script if you're having trouble with browser installation

echo Playwright Browser Installation Helper
echo =====================================
echo.

REM Check if Playwright is installed
python -m playwright --version >nul 2>&1
if errorlevel 1 (
    echo Error: Playwright not found. Please install it first:
    echo   pip install playwright
    exit /b 1
)

echo.
echo Attempting to install Chromium browser...
echo.

REM Try standard installation
echo Trying: Standard installation...
python -m playwright install chromium
if errorlevel 0 (
    echo Success! Browser installed.
    exit /b 0
)

echo.
echo Trying: Force reinstall...
python -m playwright install --force chromium
if errorlevel 0 (
    echo Success! Browser installed.
    exit /b 0
)

echo.
echo Trying: Install system dependencies...
python -m playwright install-deps chromium
if errorlevel 0 (
    python -m playwright install chromium
    if errorlevel 0 (
        echo Success! Browser installed.
        exit /b 0
    )
)

echo.
echo All automatic methods failed. Try manual solutions:
echo 1. Check your internet connection
echo 2. Disable antivirus/firewall temporarily
echo 3. Set proxy if behind firewall:
echo    set HTTPS_PROXY=http://proxy:port
echo 4. See README.md for more troubleshooting steps
pause

