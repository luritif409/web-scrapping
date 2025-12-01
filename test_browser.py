"""Quick test to verify Playwright browser installation."""

import sys
from playwright.sync_api import sync_playwright

# Fix encoding for Windows console
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

try:
    print("Testing Playwright Chromium installation...")
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('https://example.com')
    title = page.title()
    print("[OK] Playwright Chromium is working correctly!")
    print(f"  Successfully loaded: {title}")
    browser.close()
    p.stop()
    print("\n[OK] All tests passed! You're ready to use the scraper.")
except Exception as e:
    print(f"[ERROR] {e}")
    print("Please check your Playwright installation.")

