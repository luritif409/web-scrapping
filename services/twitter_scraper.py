"""
Twitter/X comment scraper.
Uses Playwright for dynamic content.

WARNING: Twitter/X has very strict anti-scraping measures.
This scraper may have limited success due to:
- Rate limiting
- Authentication requirements
- Dynamic content loading
- Platform restrictions

Consider using the official Twitter API for production use.
"""

import time
from typing import List, Dict
from bs4 import BeautifulSoup
from utils.browser import BrowserHelper


def scrape(url: str, limit: int = 100) -> List[Dict]:
    """
    Scrape Twitter/X replies (comments) from a tweet URL.
    
    Args:
        url: Twitter/X tweet URL
        limit: Maximum number of comments/replies to retrieve (default: 100)
        
    Returns:
        List of comment dictionaries with keys: text, username, timestamp, platform, url
        
    Note:
        Twitter/X scraping is very limited. This may return empty results
        due to platform restrictions and anti-scraping measures.
    """
    comments = []
    
    try:
        with BrowserHelper(headless=True) as browser:
            browser.navigate(url)
            
            # Wait for page to load
            time.sleep(5)  # Twitter needs more time
            
            # Twitter/X may show login prompts or rate limit messages
            # Check for common blocking messages
            content = browser.get_page_content()
            if 'rate limit' in content.lower() or 'try again later' in content.lower():
                print("Warning: Twitter/X may be rate limiting requests.")
                return []
            
            # Look for reply section
            # Twitter/X uses various selectors that change frequently
            browser.wait_for_selector('article', timeout=20000)
            
            # Scroll to load replies
            for scroll_round in range(10):  # Fewer rounds due to limitations
                if len(comments) >= limit:
                    break
                
                # Get current page content
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                # Twitter/X reply selectors (these change frequently)
                # Try multiple selectors
                reply_selectors = [
                    'article[data-testid="tweet"]',  # Tweet/reply articles
                    'div[data-testid="tweet"]',  # Alternative
                    'div[role="article"]',  # Generic article role
                ]
                
                reply_elements = []
                for selector in reply_selectors:
                    elements = soup.select(selector)
                    if elements:
                        reply_elements = elements
                        break
                
                current_count = len(comments)
                
                for element in reply_elements:
                    if len(comments) >= limit:
                        break
                    
                    text = ''
                    username = ''
                    timestamp = ''
                    
                    # Extract reply text
                    # Twitter text is usually in a span with specific attributes
                    text_elem = element.find('div', {'data-testid': 'tweetText'})
                    if not text_elem:
                        text_elem = element.find('span', {'lang': True})
                    if not text_elem:
                        # Try to find any text span
                        text_elem = element.find('span', class_=lambda x: x and 'text' in x.lower() if x else False)
                    
                    if text_elem:
                        text = text_elem.get_text(strip=True)
                    
                    # Extract username
                    username_elem = element.find('a', href=lambda x: x and '/@' in x if x else False)
                    if not username_elem:
                        username_elem = element.find('span', class_=lambda x: x and 'username' in x.lower() if x else False)
                    
                    if username_elem:
                        username = username_elem.get_text(strip=True)
                        # Clean username (remove @ if present)
                        username = username.replace('@', '').strip()
                    
                    # Extract timestamp
                    time_elem = element.find('time')
                    if time_elem:
                        timestamp = time_elem.get('datetime', '') or time_elem.get_text(strip=True)
                    
                    # Only add if we have meaningful text and it's not a duplicate
                    # Skip the original tweet (usually first element)
                    if text and len(text) > 3 and text not in [c['text'] for c in comments] and scroll_round > 0:
                        comment = {
                            'text': text,
                            'username': username,
                            'timestamp': timestamp,
                            'platform': 'twitter',
                            'url': url
                        }
                        comments.append(comment)
                
                # If we found new comments, continue scrolling
                if len(comments) > current_count:
                    browser.scroll_incrementally(pause=2.0, max_scrolls=2)
                    time.sleep(3)
                else:
                    browser.scroll_incrementally(pause=2.0, max_scrolls=3)
                    time.sleep(3)
                
                # Break if no progress
                if len(comments) == current_count and scroll_round > 3:
                    break
            
            # Final extraction pass
            if len(comments) < limit:
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                reply_elements = soup.select('article[data-testid="tweet"]')
                if not reply_elements:
                    reply_elements = soup.select('div[role="article"]')
                
                for i, element in enumerate(reply_elements):
                    if len(comments) >= limit:
                        break
                    
                    # Skip first element (original tweet)
                    if i == 0:
                        continue
                    
                    text_elem = element.find('div', {'data-testid': 'tweetText'})
                    if not text_elem:
                        text_elem = element.find('span', {'lang': True})
                    
                    if text_elem:
                        text = text_elem.get_text(strip=True)
                        if text and len(text) > 3:
                            username_elem = element.find('a', href=lambda x: x and '/@' in x if x else False)
                            username = ''
                            if username_elem:
                                username = username_elem.get_text(strip=True).replace('@', '').strip()
                            
                            if not any(c['text'] == text for c in comments):
                                comment = {
                                    'text': text,
                                    'username': username,
                                    'timestamp': '',
                                    'platform': 'twitter',
                                    'url': url
                                }
                                comments.append(comment)
                        
    except Exception as e:
        print(f"Error scraping Twitter/X comments: {e}")
        print("Note: Twitter/X has strict anti-scraping measures. Consider using the official API.")
    
    if len(comments) == 0:
        print("Warning: No comments retrieved from Twitter/X. This platform has strict restrictions.")
        print("Consider using the official Twitter API for reliable access.")
    
    return comments[:limit]  # Ensure we don't exceed limit

