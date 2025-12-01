"""Test script to verify all imports work correctly."""

import sys
from pathlib import Path

# Add current directory to path (same as main.py does)
sys.path.insert(0, str(Path(__file__).parent))

print("Testing imports...")

try:
    from services.youtube_scraper import scrape as scrape_youtube
    print("[OK] YouTube scraper imported")
except Exception as e:
    print(f"[ERROR] YouTube scraper: {e}")

try:
    from services.instagram_scraper import scrape as scrape_instagram
    print("[OK] Instagram scraper imported")
except Exception as e:
    print(f"[ERROR] Instagram scraper: {e}")

try:
    from services.tiktok_scraper import scrape as scrape_tiktok
    print("[OK] TikTok scraper imported")
except Exception as e:
    print(f"[ERROR] TikTok scraper: {e}")

try:
    from services.facebook_scraper import scrape as scrape_facebook
    print("[OK] Facebook scraper imported")
except Exception as e:
    print(f"[ERROR] Facebook scraper: {e}")

try:
    from services.twitter_scraper import scrape as scrape_twitter
    print("[OK] Twitter scraper imported")
except Exception as e:
    print(f"[ERROR] Twitter scraper: {e}")

try:
    from utils.browser import BrowserHelper
    print("[OK] BrowserHelper imported")
except Exception as e:
    print(f"[ERROR] BrowserHelper: {e}")

print("\nAll imports tested!")

