# PowerShell script to PERMANENTLY set YouTube API environment variables
# Run this script as Administrator or with user-level permissions
# WARNING: This will set the variables permanently for your user account

Write-Host "Setting up PERMANENT YouTube API environment variables..." -ForegroundColor Cyan
Write-Host "This will set the variables for your user account permanently." -ForegroundColor Yellow
Write-Host ""

$confirm = Read-Host "Continue? (Y/N)"
if ($confirm -ne 'Y' -and $confirm -ne 'y') {
    Write-Host "Cancelled." -ForegroundColor Red
    exit
}

try {
    # Set YouTube API Key permanently (User-level)
    [System.Environment]::SetEnvironmentVariable('YOUTUBE_API_KEY', 'AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M', 'User')
    Write-Host "[OK] YOUTUBE_API_KEY set permanently" -ForegroundColor Green
    
    # Set SSL verification disable permanently (User-level)
    [System.Environment]::SetEnvironmentVariable('DISABLE_SSL_VERIFY', '1', 'User')
    Write-Host "[OK] DISABLE_SSL_VERIFY set permanently" -ForegroundColor Green
    
    Write-Host "`n[SUCCESS] Environment variables set permanently!" -ForegroundColor Green
    Write-Host "Please restart your terminal/PowerShell for changes to take effect." -ForegroundColor Yellow
    Write-Host "After restarting, you can run: python main.py --platform youtube --url 'URL' --limit 200" -ForegroundColor Cyan
} catch {
    Write-Host "[ERROR] Failed to set environment variables: $_" -ForegroundColor Red
    Write-Host "You may need to run PowerShell as Administrator." -ForegroundColor Yellow
}

