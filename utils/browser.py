"""
Browser automation utility using Playwright.
Provides helper functions for browser setup, scrolling, and content waiting.
"""

from playwright.sync_api import sync_playwright, Browser, Page, TimeoutError as PlaywrightTimeoutError
import time
from typing import Optional


class BrowserHelper:
    """Helper class for browser automation tasks."""
    
    def __init__(self, headless: bool = True):
        """
        Initialize browser helper.
        
        Args:
            headless: Run browser in headless mode (default: True)
        """
        self.headless = headless
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
    
    def start(self):
        """Start Playwright and launch browser."""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            args=['--no-sandbox', '--disable-blink-features=AutomationControlled']
        )
        self.page = self.browser.new_page()
        # Set a realistic user agent
        self.page.set_extra_http_headers({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
    
    def close(self):
        """Close browser and stop Playwright."""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
    
    def navigate(self, url: str, wait_until: str = "networkidle", timeout: int = 30000):
        """
        Navigate to a URL.
        
        Args:
            url: URL to navigate to
            wait_until: Wait condition (load, domcontentloaded, networkidle)
            timeout: Timeout in milliseconds
        """
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        
        try:
            self.page.goto(url, wait_until=wait_until, timeout=timeout)
        except PlaywrightTimeoutError:
            # Continue even if timeout occurs
            pass
    
    def scroll_to_bottom(self, pause: float = 2.0, max_scrolls: int = 10):
        """
        Scroll to bottom of page, loading dynamic content.
        
        Args:
            pause: Time to pause between scrolls (seconds)
            max_scrolls: Maximum number of scroll attempts
        """
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        
        for _ in range(max_scrolls):
            # Get current scroll position
            previous_height = self.page.evaluate("document.body.scrollHeight")
            
            # Scroll to bottom
            self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            
            # Wait for content to load
            time.sleep(pause)
            
            # Check if new content loaded
            new_height = self.page.evaluate("document.body.scrollHeight")
            if new_height == previous_height:
                break
    
    def scroll_incrementally(self, pause: float = 1.5, max_scrolls: int = 20):
        """
        Scroll incrementally to load content gradually.
        
        Args:
            pause: Time to pause between scrolls (seconds)
            max_scrolls: Maximum number of scroll attempts
        """
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        
        scroll_step = 500  # pixels per scroll
        
        for i in range(max_scrolls):
            self.page.evaluate(f"window.scrollBy(0, {scroll_step})")
            time.sleep(pause)
    
    def wait_for_selector(self, selector: str, timeout: int = 10000):
        """
        Wait for a selector to appear on the page.
        
        Args:
            selector: CSS selector to wait for
            timeout: Timeout in milliseconds
            
        Returns:
            True if selector found, False otherwise
        """
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        
        try:
            self.page.wait_for_selector(selector, timeout=timeout)
            return True
        except PlaywrightTimeoutError:
            return False
    
    def get_page_content(self) -> str:
        """
        Get the current page HTML content.
        
        Returns:
            HTML content as string
        """
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        
        return self.page.content()
    
    def execute_script(self, script: str):
        """
        Execute JavaScript on the page.
        
        Args:
            script: JavaScript code to execute
            
        Returns:
            Result of script execution
        """
        if not self.page:
            raise RuntimeError("Browser not started. Call start() first.")
        
        return self.page.evaluate(script)
    
    def __enter__(self):
        """Context manager entry."""
        self.start()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()

