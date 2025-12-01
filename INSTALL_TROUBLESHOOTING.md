# Playwright Browser Installation - SSL Certificate Issue

## Problem
Error: `self-signed certificate in certificate chain`

This happens when:
- Corporate proxy/firewall intercepts SSL connections
- Antivirus software intercepts SSL
- System certificate store issues

## Solutions

### Solution 1: Disable SSL Verification (Quick Fix)

**⚠️ Warning: Only use this if you trust your network**

Set environment variable to disable SSL verification:

**Windows PowerShell:**
```powershell
$env:NODE_TLS_REJECT_UNAUTHORIZED="0"
python -m playwright install chromium
```

**Windows CMD:**
```cmd
set NODE_TLS_REJECT_UNAUTHORIZED=0
python -m playwright install chromium
```

**After installation, unset the variable:**
```powershell
Remove-Item Env:\NODE_TLS_REJECT_UNAUTHORIZED
```

### Solution 2: Use Corporate Proxy Certificate

If you're behind a corporate proxy:

1. Export your corporate certificate (ask IT department)
2. Add it to Node.js certificate store
3. Or set `NODE_EXTRA_CA_CERTS` environment variable:

```powershell
$env:NODE_EXTRA_CA_CERTS="C:\path\to\corporate-cert.pem"
python -m playwright install chromium
```

### Solution 3: Temporarily Disable Antivirus/Firewall

1. Temporarily disable antivirus SSL scanning
2. Temporarily disable Windows Firewall
3. Install browsers
4. Re-enable security software

### Solution 4: Manual Download (Recommended)

1. **Download Chromium manually:**
   - Go to: https://github.com/microsoft/playwright/releases
   - Find the version you need (check error message)
   - Download: `chromium-win64.zip` for your Playwright version

2. **Extract and set path:**
   ```powershell
   # Create directory
   New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.cache\ms-playwright"
   
   # Extract the zip to: $env:USERPROFILE\.cache\ms-playwright\chromium-XXXX
   # Where XXXX is the build number (e.g., chromium-1194)
   ```

3. **Or use custom path:**
   ```powershell
   $env:PLAYWRIGHT_BROWSERS_PATH="C:\playwright-browsers"
   # Extract chromium to: C:\playwright-browsers\chromium-XXXX
   python -m playwright install chromium
   ```

### Solution 5: Use Alternative Browser Path

Download from alternative source and set custom path:

```powershell
# Set custom browser path
$env:PLAYWRIGHT_BROWSERS_PATH="C:\playwright-browsers"

# Manually download and extract Chromium to:
# C:\playwright-browsers\chromium-1194\chrome-win\chrome.exe
```

### Solution 6: Fix System Certificates

**Update Windows certificates:**
```powershell
# Run as Administrator
certutil -generateSSTFromWU roots.sst
```

**Or update Node.js certificates:**
```powershell
npm config set strict-ssl false
# Then try installation again
```

### Solution 7: Use Different Network

- Try from a different network (mobile hotspot)
- Use VPN if corporate network blocks downloads
- Try from home network instead of corporate network

## Quick Test After Installation

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto("https://example.com")
    print("Success! Browser is working.")
    browser.close()
```

## Alternative: Use Selenium Instead

If Playwright continues to fail, you can modify the code to use Selenium:

1. Install Selenium:
   ```bash
   pip install selenium webdriver-manager
   ```

2. The browser.py utility can be modified to use Selenium instead of Playwright.

