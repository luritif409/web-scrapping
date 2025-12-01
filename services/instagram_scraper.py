"""
Instagram comment scraper.
Uses Playwright for dynamic content and infinite scroll support.
Note: Instagram may require authentication for some posts.
"""

import time
from typing import List, Dict
from bs4 import BeautifulSoup
from utils.browser import BrowserHelper


def scrape(url: str, limit: int = 100) -> List[Dict]:
    """
    Scrape Instagram comments from a post URL.
    
    Args:
        url: Instagram post URL
        limit: Maximum number of comments to retrieve (default: 100)
        
    Returns:
        List of comment dictionaries with keys: text, username, timestamp, platform, url
    """
    comments = []
    
    try:
        with BrowserHelper(headless=True) as browser:
            browser.navigate(url)
            
            # Wait for page to load
            time.sleep(3)
            
            # Instagram comments are loaded dynamically, need to scroll
            # Look for "View all comments" or comment section
            browser.wait_for_selector('article', timeout=15000)
            
            # Scroll to load comments section
            browser.execute_script("window.scrollTo(0, document.body.scrollHeight / 2);")
            time.sleep(2)
            
            # Try to click "View all comments" if it exists
            try:
                browser.execute_script("""
                    const buttons = document.querySelectorAll('button');
                    for (let btn of buttons) {
                        if (btn.textContent.includes('View all') || btn.textContent.includes('comments')) {
                            btn.click();
                            break;
                        }
                    }
                """)
                time.sleep(2)
            except:
                pass
            
            # Scroll incrementally to load more comments
            for scroll_round in range(10):  # Multiple scroll rounds
                if len(comments) >= limit:
                    break
                
                # Get current comments count
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                # Instagram comment selectors (may vary)
                # Try multiple selectors as Instagram changes their structure
                comment_selectors = [
                    'ul[role="list"] > li',  # Comment list items
                    'article ul li',  # Alternative selector
                    'div[role="dialog"] ul li',  # Modal comments
                    'span[dir="auto"]'  # Comment text spans
                ]
                
                found_comments = []
                for selector in comment_selectors:
                    elements = soup.select(selector)
                    if elements:
                        found_comments = elements
                        break
                
                # Extract comments
                current_count = len(comments)
                for element in found_comments:
                    if len(comments) >= limit:
                        break
                    
                    # Try to find comment text
                    text = ''
                    username = ''
                    timestamp = ''
                    
                    # Look for text content
                    text_elem = element.find('span', {'dir': 'auto'})
                    if text_elem:
                        text = text_elem.get_text(strip=True)
                    
                    # Look for username (usually in an <a> tag)
                    username_elem = element.find('a', href=lambda x: x and '/p/' not in x and '/reel/' not in x)
                    if username_elem:
                        username = username_elem.get_text(strip=True)
                    
                    # Look for timestamp
                    time_elem = element.find('time')
                    if time_elem and time_elem.get('datetime'):
                        timestamp = time_elem['datetime']
                    
                    # Only add if we have meaningful text
                    if text and len(text) > 3 and text not in [c['text'] for c in comments]:
                        comment = {
                            'text': text,
                            'username': username,
                            'timestamp': timestamp,
                            'platform': 'instagram',
                            'url': url
                        }
                        comments.append(comment)
                
                # If no new comments found, try scrolling more
                if len(comments) == current_count:
                    browser.scroll_incrementally(pause=1.5, max_scrolls=2)
                    time.sleep(2)
                else:
                    # New comments found, scroll more
                    browser.scroll_incrementally(pause=1.5, max_scrolls=3)
                    time.sleep(2)
                
                # Break if we've reached the limit
                if len(comments) >= limit:
                    break
            
            # Final extraction pass
            if len(comments) < limit:
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                # Try to extract all visible comments
                for selector in comment_selectors:
                    elements = soup.select(selector)
                    for element in elements:
                        if len(comments) >= limit:
                            break
                        
                        text_elem = element.find('span', {'dir': 'auto'})
                        if text_elem:
                            text = text_elem.get_text(strip=True)
                            if text and len(text) > 3:
                                username_elem = element.find('a')
                                username = username_elem.get_text(strip=True) if username_elem else ''
                                
                                time_elem = element.find('time')
                                timestamp = time_elem['datetime'] if time_elem and time_elem.get('datetime') else ''
                                
                                # Check for duplicates
                                if not any(c['text'] == text for c in comments):
                                    comment = {
                                        'text': text,
                                        'username': username,
                                        'timestamp': timestamp,
                                        'platform': 'instagram',
                                        'url': url
                                    }
                                    comments.append(comment)
                    
                    if len(comments) >= limit:
                        break
                        
    except Exception as e:
        print(f"Error scraping Instagram comments: {e}")
    
    return comments[:limit]  # Ensure we don't exceed limit

