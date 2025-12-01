# PowerShell script to run YouTube scraper with API key and SSL fix
# Usage: .\run_youtube.ps1 --url "https://www.youtube.com/watch?v=VIDEO_ID" --limit 200

# Set YouTube API Key
$env:YOUTUBE_API_KEY="AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M"

# Disable SSL verification (for corporate networks with SSL inspection)
$env:DISABLE_SSL_VERIFY="1"

Write-Host "YouTube API configured. Running scraper..." -ForegroundColor Cyan

# Run the scraper
python main.py --platform youtube $args

