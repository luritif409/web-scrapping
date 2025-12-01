# YouTube API Setup Guide

## Quick Start

### Method 1: Using Helper Scripts (Recommended)

**PowerShell:**
```powershell
cd scraper
.\run_youtube.ps1 --url "https://www.youtube.com/watch?v=PLaEetC6-2A" --limit 200
```

**Command Prompt:**
```cmd
cd scraper
run_youtube.bat "https://www.youtube.com/watch?v=PLaEetC6-2A" 200
```

These scripts automatically set:
- API Key: `AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M`
- SSL Verification: Disabled (for corporate networks)

### Method 2: Manual Setup

**Set API Key:**
```powershell
# Windows PowerShell
$env:YOUTUBE_API_KEY="AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M"

# Windows CMD
set YOUTUBE_API_KEY=AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M
```

**If you get SSL certificate errors (common on corporate networks):**
```powershell
# Windows PowerShell
$env:DISABLE_SSL_VERIFY="1"

# Windows CMD
set DISABLE_SSL_VERIFY=1
```

**Then run:**
```bash
python main.py --platform youtube --url "https://www.youtube.com/watch?v=PLaEetC6-2A" --limit 200
```

## Permanent Setup (Optional)

To set the API key permanently for your user account:

**Windows PowerShell (User-level):**
```powershell
[System.Environment]::SetEnvironmentVariable('YOUTUBE_API_KEY', 'AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M', 'User')
```

**Windows CMD:**
```cmd
setx YOUTUBE_API_KEY "AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M"
```

**Note:** You need to restart your terminal after setting permanent environment variables.

## Troubleshooting

### SSL Certificate Error
If you see `[SSL: CERTIFICATE_VERIFY_FAILED]`, set:
```powershell
$env:DISABLE_SSL_VERIFY="1"
```

This is common on corporate networks with SSL inspection.

### API Key Not Found
Make sure you set the environment variable in the same terminal session where you run the script.

### Quota Exceeded
- Free tier: 10,000 units per day
- Each comment request costs 1 unit
- Check quota in Google Cloud Console

## Your Current API Key
```
AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M
```

