"""
TikTok comment scraper.
Uses Playwright for dynamic content and scrolling support.
"""

import time
from typing import List, Dict
from bs4 import BeautifulSoup
from utils.browser import BrowserHelper


def scrape(url: str, limit: int = 100) -> List[Dict]:
    """
    Scrape TikTok comments from a video URL.
    
    Args:
        url: TikTok video URL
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
            
            # TikTok comments are in a scrollable section
            # Look for comment section
            browser.wait_for_selector('[data-e2e="comment-item"]', timeout=20000)
            
            # Scroll to load more comments
            # TikTok loads comments dynamically as you scroll
            for scroll_round in range(15):  # Multiple scroll rounds
                if len(comments) >= limit:
                    break
                
                # Get current page content
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                # TikTok comment selectors
                comment_elements = soup.find_all('div', {'data-e2e': 'comment-item'})
                
                # Also try alternative selectors
                if not comment_elements:
                    comment_elements = soup.find_all('div', class_=lambda x: x and 'comment' in x.lower())
                
                current_count = len(comments)
                
                for element in comment_elements:
                    if len(comments) >= limit:
                        break
                    
                    text = ''
                    username = ''
                    timestamp = ''
                    
                    # Extract comment text
                    # TikTok comment text is usually in a span or p tag
                    text_elem = element.find('span', {'data-e2e': 'comment-level-1'})
                    if not text_elem:
                        text_elem = element.find('p', class_=lambda x: x and 'text' in x.lower() if x else False)
                    if not text_elem:
                        # Try to find any text content
                        text_elem = element.find('span', class_=lambda x: x and 'text' in x.lower() if x else False)
                    
                    if text_elem:
                        text = text_elem.get_text(strip=True)
                    
                    # Extract username
                    username_elem = element.find('a', {'data-e2e': 'comment-username'})
                    if not username_elem:
                        username_elem = element.find('span', {'data-e2e': 'comment-username'})
                    if not username_elem:
                        username_elem = element.find('a', href=lambda x: x and '/@' in x if x else False)
                    
                    if username_elem:
                        username = username_elem.get_text(strip=True)
                    
                    # Extract timestamp
                    time_elem = element.find('span', {'data-e2e': 'comment-time'})
                    if not time_elem:
                        time_elem = element.find('span', class_=lambda x: x and 'time' in x.lower() if x else False)
                    
                    if time_elem:
                        timestamp = time_elem.get_text(strip=True)
                    
                    # Only add if we have meaningful text and it's not a duplicate
                    if text and len(text) > 1 and text not in [c['text'] for c in comments]:
                        comment = {
                            'text': text,
                            'username': username,
                            'timestamp': timestamp,
                            'platform': 'tiktok',
                            'url': url
                        }
                        comments.append(comment)
                
                # If we found new comments, continue scrolling
                if len(comments) > current_count:
                    # Scroll within the comment section
                    browser.execute_script("""
                        const commentSection = document.querySelector('[data-e2e="comment-list"]') || 
                                               document.querySelector('.comment-list') ||
                                               document.body;
                        commentSection.scrollTop += 500;
                    """)
                    time.sleep(2)
                else:
                    # Try scrolling more aggressively
                    browser.scroll_incrementally(pause=1.5, max_scrolls=3)
                    time.sleep(2)
                
                # Break if no progress
                if len(comments) == current_count and scroll_round > 5:
                    break
            
            # Final extraction pass
            if len(comments) < limit:
                content = browser.get_page_content()
                soup = BeautifulSoup(content, 'html.parser')
                
                comment_elements = soup.find_all('div', {'data-e2e': 'comment-item'})
                if not comment_elements:
                    comment_elements = soup.find_all('div', class_=lambda x: x and 'comment' in x.lower() if x else False)
                
                for element in comment_elements:
                    if len(comments) >= limit:
                        break
                    
                    text_elem = element.find('span', {'data-e2e': 'comment-level-1'})
                    if not text_elem:
                        text_elem = element.find('p')
                    
                    if text_elem:
                        text = text_elem.get_text(strip=True)
                        if text and len(text) > 1:
                            username_elem = element.find('a', href=lambda x: x and '/@' in x if x else False)
                            username = username_elem.get_text(strip=True) if username_elem else ''
                            
                            if not any(c['text'] == text for c in comments):
                                comment = {
                                    'text': text,
                                    'username': username,
                                    'timestamp': '',
                                    'platform': 'tiktok',
                                    'url': url
                                }
                                comments.append(comment)
                        
    except Exception as e:
        print(f"Error scraping TikTok comments: {e}")
    
    return comments[:limit]  # Ensure we don't exceed limit

