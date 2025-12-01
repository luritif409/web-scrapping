# Social Media Comment Scraper

A comprehensive Python project for scraping comments from multiple social media platforms including YouTube, Instagram, TikTok, Facebook, and Twitter/X.

## Features

- **Multi-platform support**: YouTube, Instagram, TikTok, Facebook, Twitter/X
- **Smart scraping**: Uses official APIs when available (YouTube), falls back to browser automation
- **Dynamic content handling**: Uses Playwright for infinite scroll and dynamic content
- **CLI interface**: Easy-to-use command-line interface
- **JSON output**: Saves results in structured JSON format

## Project Structure

```
scraper/
├── main.py                 # CLI entry point
├── requirements.txt        # Python dependencies
├── services/              # Platform-specific scrapers
│   ├── youtube_scraper.py
│   ├── instagram_scraper.py
│   ├── tiktok_scraper.py
│   ├── facebook_scraper.py
│   └── twitter_scraper.py
├── utils/                 # Utility modules
│   └── browser.py        # Browser automation helper
└── data/                  # Output directory
    └── results.json      # Scraped comments (created after first run)
```

## Installation

### 1. Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### 2. Install Dependencies

```bash
# Navigate to the scraper directory
cd scraper

# Install Python packages
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

**Troubleshooting Playwright Browser Installation:**

If you encounter download errors when installing Playwright browsers, try these solutions:

**Option 1: Retry with verbose output**
```bash
playwright install chromium --verbose
```

**Option 2: Install with system dependencies (Windows)**
```bash
# Make sure you have admin rights, then:
playwright install-deps chromium
playwright install chromium
```

**Option 3: Use environment variable for proxy (if behind firewall)**
```bash
# Windows PowerShell
$env:HTTPS_PROXY="http://your-proxy:port"
$env:HTTP_PROXY="http://your-proxy:port"
playwright install chromium

# Windows CMD
set HTTPS_PROXY=http://your-proxy:port
set HTTP_PROXY=http://your-proxy:port
playwright install chromium
```

**Option 4: Manual download and set path**
```bash
# Set custom browser path
$env:PLAYWRIGHT_BROWSERS_PATH="C:\playwright-browsers"
playwright install chromium
```

**Option 5: Install with specific version**
```bash
# Sometimes installing a specific version works better
playwright install chromium@latest
```

**Option 6: Clear cache and retry**
```bash
# Clear Playwright cache
playwright install --force chromium
```

If all else fails, you can temporarily use Selenium instead (see Alternative Installation section below).

### 3. YouTube API Setup (REQUIRED for YouTube)

**YouTube scraper REQUIRES YouTube Data API v3** - it does not use Playwright fallback.

To use the YouTube scraper, you MUST set up the YouTube Data API:

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the YouTube Data API v3
4. Create credentials (API Key)
5. Set the API key as an environment variable:

```bash
# Windows (PowerShell)
$env:YOUTUBE_API_KEY="your_api_key_here"

# Windows (CMD)
set YOUTUBE_API_KEY=your_api_key_here

# Linux/Mac
export YOUTUBE_API_KEY="your_api_key_here"
```

Or create a `.env` file in the scraper directory:

```
YOUTUBE_API_KEY=your_api_key_here
```

## Quick Start (YouTube)

**Cara Termudah - Gunakan Helper Script:**

```powershell
# PowerShell
cd scraper
.\run_youtube.ps1 --url "https://www.youtube.com/watch?v=PLaEetC6-2A" --limit 200
```

```cmd
# Command Prompt
cd scraper
run_youtube.bat "https://www.youtube.com/watch?v=PLaEetC6-2A" 200
```

**Setup Environment Variables (Sekali Saja):**

```powershell
# PowerShell - Temporary (untuk sesi ini saja)
. .\setup_env.ps1

# PowerShell - Permanent (setelah ini restart terminal)
.\setup_permanent.ps1
```

```cmd
# Command Prompt - Temporary
setup_env.bat

# Command Prompt - Permanent
setup_permanent.bat
```

Lihat `QUICK_START.md` untuk panduan lengkap.

## Usage

### Basic Usage

```bash
python main.py --platform <platform> --url "<url>" --limit <number>
```

### Examples

#### YouTube
```bash
python main.py --platform youtube --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --limit 200
```

#### Instagram
```bash
python main.py --platform instagram --url "https://www.instagram.com/p/ABC123/" --limit 100
```

#### TikTok
```bash
python main.py --platform tiktok --url "https://www.tiktok.com/@user/video/1234567890" --limit 50
```

#### Facebook
```bash
python main.py --platform facebook --url "https://www.facebook.com/username/posts/123456" --limit 100
```

#### Twitter/X
```bash
python main.py --platform twitter --url "https://twitter.com/username/status/1234567890" --limit 50
```

### Command-Line Arguments

- `--platform` (required): Platform to scrape from
  - Options: `youtube`, `instagram`, `tiktok`, `facebook`, `twitter`
- `--url` (required): URL of the post/video to scrape comments from
- `--limit` (optional): Maximum number of comments to retrieve (default: 100)
- `--output` (optional): Output JSON file path (default: `data/results.json`)

## Output Format

Results are saved to `data/results.json` in the following format:

```json
[
  {
    "text": "Comment text here",
    "username": "username123",
    "timestamp": "2024-01-01T12:00:00Z",
    "platform": "youtube",
    "url": "https://www.youtube.com/watch?v=..."
  },
  ...
]
```

## Platform-Specific Notes

### YouTube
- **Method**: YouTube Data API v3 ONLY (no Playwright fallback)
- **Requirement**: YOUTUBE_API_KEY environment variable MUST be set
- **Reliability**: High (official API)
- **Note**: If API key is not set, scraper will show clear error message with setup instructions

### Instagram
- **Authentication**: May require login for some posts
- **Rate limiting**: Instagram has strict rate limits
- **Reliability**: Moderate (platform restrictions)

### TikTok
- **Dynamic loading**: Comments load as you scroll
- **Rate limiting**: May encounter rate limits
- **Reliability**: Moderate

### Facebook
- **Authentication**: Often requires login
- **Privacy settings**: Private posts cannot be scraped
- **Reliability**: Low to moderate (strict restrictions)

### Twitter/X
- **Very limited**: Twitter/X has strict anti-scraping measures
- **Recommendation**: Use official Twitter API for production
- **Reliability**: Low (platform actively blocks scraping)

## Troubleshooting

### Playwright Browser Installation Failed

If you get "Failed to download Chromium" error, try these solutions in order:

**Solution 1: Retry with verbose output**
```bash
playwright install chromium --verbose
```

**Solution 2: Install system dependencies first (Windows)**
```bash
# Run PowerShell as Administrator
playwright install-deps chromium
playwright install chromium
```

**Solution 3: Clear cache and force reinstall**
```bash
playwright install --force chromium
```

**Solution 4: Set proxy if behind firewall**
```bash
# Windows PowerShell
$env:HTTPS_PROXY="http://proxy-server:port"
$env:HTTP_PROXY="http://proxy-server:port"
playwright install chromium
```

**Solution 5: Use custom browser path**
```bash
# Set custom path for browsers
$env:PLAYWRIGHT_BROWSERS_PATH="C:\playwright-browsers"
playwright install chromium
```

**Solution 6: Install specific version**
```bash
# Try installing a specific version
python -m playwright install chromium@141.0.7390.37
```

**Solution 7: Manual download (last resort)**
1. Download Chromium manually from: https://playwright.dev/python/docs/browsers
2. Extract to a folder (e.g., `C:\playwright-browsers`)
3. Set environment variable: `PLAYWRIGHT_BROWSERS_PATH=C:\playwright-browsers`

**Solution 8: SSL Certificate Issue (Common on Corporate Networks)**

If you see "self-signed certificate in certificate chain" error:

```bash
# Temporarily disable SSL verification (use with caution)
$env:NODE_TLS_REJECT_UNAUTHORIZED="0"
playwright install chromium
Remove-Item Env:\NODE_TLS_REJECT_UNAUTHORIZED  # Re-enable after install
```

Or see `INSTALL_TROUBLESHOOTING.md` for detailed SSL certificate solutions.

**Solution 9: Check antivirus/firewall**
- Temporarily disable antivirus/firewall
- Add Playwright to antivirus exceptions
- Check Windows Defender settings
- Disable SSL scanning in antivirus temporarily

### Playwright Browser Not Found
```bash
playwright install chromium
```

### No Comments Retrieved
- Check if the URL is correct and accessible
- Some platforms require authentication
- Rate limiting may be in effect (wait and try again)
- Platform may have blocked the request

### Import Errors
Make sure you're running from the correct directory:
```bash
cd scraper
python main.py ...
```

### YouTube API Errors

**"ERROR: YOUTUBE_API_KEY environment variable is not set"**
- Set the API key using one of the methods shown in the error message
- Make sure to restart your terminal/command prompt after setting the variable
- Verify the variable is set: `echo $env:YOUTUBE_API_KEY` (PowerShell) or `echo %YOUTUBE_API_KEY%` (CMD)

**"ERROR: YouTube API quota exceeded"**
- Check your quota in Google Cloud Console
- Free tier: 10,000 units per day
- Each commentThreads.list request costs 1 unit
- Wait until quota resets (daily) or request quota increase

**"ERROR: YouTube API access forbidden"**
- Verify your API key is correct and active
- Check if YouTube Data API v3 is enabled in your Google Cloud project
- Ensure your API key has the necessary permissions
- Check if API key restrictions are blocking your IP/application

**"No comments retrieved"**
- Video may have comments disabled
- Video may be private or deleted
- Check if video exists and is public
- Try a different video to test if API is working

**"ERROR: google-api-python-client is not installed"**
- Install with: `pip install google-api-python-client`
- Make sure you're in the correct virtual environment

## Limitations

1. **Platform Restrictions**: Social media platforms actively work to prevent scraping
2. **Rate Limiting**: All platforms implement rate limiting
3. **Authentication**: Some platforms require login for access
4. **Dynamic Content**: Selectors may break when platforms update their HTML structure
5. **Legal/Ethical**: Always respect platform Terms of Service and use responsibly

## Legal Disclaimer

This tool is for educational and research purposes only. Always:
- Respect platform Terms of Service
- Follow robots.txt guidelines
- Don't scrape private or protected content
- Use official APIs when available
- Be mindful of rate limits and server load

## License

This project is provided as-is for educational purposes.

## Contributing

Feel free to submit issues or pull requests for improvements.

## Support

For issues or questions, please check:
1. Platform-specific notes above
2. Troubleshooting section
3. Error messages in the console output

