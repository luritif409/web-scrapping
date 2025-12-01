@echo off
REM Batch script to run YouTube scraper with API key and SSL fix
REM Usage: run_youtube.bat "https://www.youtube.com/watch?v=VIDEO_ID" 200

REM Set YouTube API Key
set YOUTUBE_API_KEY=AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M

REM Disable SSL verification (for corporate networks with SSL inspection)
set DISABLE_SSL_VERIFY=1

echo YouTube API configured. Running scraper...

REM Run the scraper
if "%1"=="" (
    echo Usage: run_youtube.bat URL [LIMIT]
    echo Example: run_youtube.bat "https://www.youtube.com/watch?v=PLaEetC6-2A" 200
    exit /b 1
)

if "%2"=="" (
    python main.py --platform youtube --url "%1"
) else (
    python main.py --platform youtube --url "%1" --limit %2
)

