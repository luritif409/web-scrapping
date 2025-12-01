# PowerShell script to set up YouTube API environment variables
# Run this script before using the scraper: . .\setup_env.ps1

Write-Host "Setting up YouTube API environment variables..." -ForegroundColor Cyan

# Set YouTube API Key
$env:YOUTUBE_API_KEY="AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M"
Write-Host "[OK] YOUTUBE_API_KEY set" -ForegroundColor Green

# Disable SSL verification (for corporate networks with SSL inspection)
$env:DISABLE_SSL_VERIFY="1"
Write-Host "[OK] DISABLE_SSL_VERIFY set (SSL certificate verification disabled)" -ForegroundColor Green

Write-Host "`nEnvironment variables configured for this session." -ForegroundColor Yellow
Write-Host "You can now run: python main.py --platform youtube --url 'URL' --limit 200" -ForegroundColor Cyan
Write-Host "`nNote: These variables are only set for the current PowerShell session." -ForegroundColor Gray
Write-Host "To make them permanent, run: [System.Environment]::SetEnvironmentVariable('YOUTUBE_API_KEY', 'AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M', 'User')" -ForegroundColor Gray

