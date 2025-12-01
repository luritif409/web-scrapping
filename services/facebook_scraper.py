"""
Facebook comment scraper.
Uses Playwright for dynamic content and scrolling support.
Note: Facebook may require authentication for some posts.
"""

import time
from typing import List, Dict
from bs4 import BeautifulSoup
from utils.browser import BrowserHelper


def scrape(url: str, limit: int = 100) -> List[Dict]:
    """
    Scrape Facebook comments from a post URL.
    
    Args:
        url: Facebook post URL
        limit: Maximum number of comments to retrieve (default: 100)
        
    Returns:
        List of comment dictionaries with keys: text, username, timestamp, platform, url
    """
    comments = []
    
    try:
        with BrowserHelper(headless=True) as browser:
            browser.navigate(url)
            
            # Wait for page to load
            time.sleep(4)
            
            # Facebook comments are loaded dynamically
            # Look for comment section
            browser.wait_for_selector('[data-testid="UFI2Comment/root"]', timeout=20000)
            
            # Scroll to load more comments
            for scroll_round in range(15):  # Multiple scroll rounds
                if len(comments) >= limit:
                    break
                
                # Get current page content
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                # Facebook comment selectors
                comment_elements = soup.find_all('div', {'data-testid': 'UFI2Comment/root'})
                
                # Alternative selectors
                if not comment_elements:
                    comment_elements = soup.find_all('div', class_=lambda x: x and 'comment' in x.lower() if x else False)
                
                current_count = len(comments)
                
                for element in comment_elements:
                    if len(comments) >= limit:
                        break
                    
                    text = ''
                    username = ''
                    timestamp = ''
                    
                    # Extract comment text
                    # Facebook comment text is usually in a span or div
                    text_elem = element.find('div', {'data-testid': 'UFI2Comment/root_text'})
                    if not text_elem:
                        text_elem = element.find('span', {'dir': 'auto'})
                    if not text_elem:
                        text_elem = element.find('div', class_=lambda x: x and 'text' in x.lower() if x else False)
                    
                    if text_elem:
                        text = text_elem.get_text(strip=True)
                    
                    # Extract username
                    username_elem = element.find('a', href=lambda x: x and '/user/' in x if x else False)
                    if not username_elem:
                        username_elem = element.find('a', href=lambda x: x and '/profile.php' in x if x else False)
                    if not username_elem:
                        # Try to find any link that might be the username
                        username_elem = element.find('strong')
                    
                    if username_elem:
                        username = username_elem.get_text(strip=True)
                    
                    # Extract timestamp
                    time_elem = element.find('a', {'data-testid': 'UFI2Comment/timestamp'})
                    if not time_elem:
                        time_elem = element.find('abbr', class_=lambda x: x and 'timestamp' in x.lower() if x else False)
                    
                    if time_elem:
                        timestamp = time_elem.get('title', '') or time_elem.get_text(strip=True)
                    
                    # Only add if we have meaningful text and it's not a duplicate
                    if text and len(text) > 1 and text not in [c['text'] for c in comments]:
                        comment = {
                            'text': text,
                            'username': username,
                            'timestamp': timestamp,
                            'platform': 'facebook',
                            'url': url
                        }
                        comments.append(comment)
                
                # If we found new comments, continue scrolling
                if len(comments) > current_count:
                    browser.scroll_incrementally(pause=2.0, max_scrolls=3)
                    time.sleep(2)
                else:
                    # Try scrolling more
                    browser.scroll_incrementally(pause=2.0, max_scrolls=4)
                    time.sleep(2)
                
                # Break if no progress after several rounds
                if len(comments) == current_count and scroll_round > 5:
                    break
            
            # Final extraction pass
            if len(comments) < limit:
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                comment_elements = soup.find_all('div', {'data-testid': 'UFI2Comment/root'})
                if not comment_elements:
                    comment_elements = soup.find_all('div', class_=lambda x: x and 'comment' in x.lower() if x else False)
                
                for element in comment_elements:
                    if len(comments) >= limit:
                        break
                    
                    text_elem = element.find('span', {'dir': 'auto'})
                    if not text_elem:
                        text_elem = element.find('div', class_=lambda x: x and 'text' in x.lower() if x else False)
                    
                    if text_elem:
                        text = text_elem.get_text(strip=True)
                        if text and len(text) > 1:
                            username_elem = element.find('strong')
                            username = username_elem.get_text(strip=True) if username_elem else ''
                            
                            if not any(c['text'] == text for c in comments):
                                comment = {
                                    'text': text,
                                    'username': username,
                                    'timestamp': '',
                                    'platform': 'facebook',
                                    'url': url
                                }
                                comments.append(comment)
                        
    except Exception as e:
        print(f"Error scraping Facebook comments: {e}")
    
    return comments[:limit]  # Ensure we don't exceed limit

