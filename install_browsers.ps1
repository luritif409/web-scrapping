# PowerShell script to help install Playwright browsers
# Run this script if you're having trouble with browser installation

Write-Host "Playwright Browser Installation Helper" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Check if Playwright is installed
try {
    $playwrightVersion = python -m playwright --version 2>&1
    Write-Host "Playwright found: $playwrightVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Playwright not found. Please install it first:" -ForegroundColor Red
    Write-Host "  pip install playwright" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "Attempting to install Chromium browser..." -ForegroundColor Yellow
Write-Host ""

# Try different installation methods
$methods = @(
    @{
        Name = "Standard installation"
        Command = "python -m playwright install chromium"
    },
    @{
        Name = "Force reinstall"
        Command = "python -m playwright install --force chromium"
    },
    @{
        Name = "Install with system dependencies"
        Command = "python -m playwright install-deps chromium"
    }
)

foreach ($method in $methods) {
    Write-Host "Trying: $($method.Name)..." -ForegroundColor Cyan
    try {
        Invoke-Expression $method.Command
        if ($LASTEXITCODE -eq 0) {
            Write-Host "Success! Browser installed using: $($method.Name)" -ForegroundColor Green
            exit 0
        }
    } catch {
        Write-Host "Failed: $($_.Exception.Message)" -ForegroundColor Red
    }
    Write-Host ""
}

Write-Host "All automatic methods failed. Try manual solutions:" -ForegroundColor Yellow
Write-Host "1. Check your internet connection" -ForegroundColor White
Write-Host "2. Disable antivirus/firewall temporarily" -ForegroundColor White
Write-Host "3. Set proxy if behind firewall:" -ForegroundColor White
Write-Host "   `$env:HTTPS_PROXY='http://proxy:port'" -ForegroundColor Gray
Write-Host "4. See README.md for more troubleshooting steps" -ForegroundColor White

