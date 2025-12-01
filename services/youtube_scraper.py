"""
YouTube comment scraper.
Uses YouTube Data API v3 exclusively.
Requires YOUTUBE_API_KEY environment variable to be set.
"""

import os
import re
from typing import List, Dict, Optional

try:
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
    import httplib2
    API_AVAILABLE = True
except ImportError:
    API_AVAILABLE = False
    httplib2 = None


def extract_video_id(url: str) -> Optional[str]:
    """
    Extract video ID from YouTube URL.
    
    Args:
        url: YouTube URL
        
    Returns:
        Video ID or None if not found
    """
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([a-zA-Z0-9_-]{11})',
        r'youtube\.com\/watch\?.*v=([a-zA-Z0-9_-]{11})'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None


def scrape_with_api(video_id: str, limit: int = 100) -> List[Dict]:
    """
    Scrape comments using YouTube Data API v3.
    
    Args:
        video_id: YouTube video ID
        limit: Maximum number of comments to retrieve
        
    Returns:
        List of comment dictionaries
    """
    api_key = os.getenv('YOUTUBE_API_KEY')
    if not api_key:
        return []
    
    if not API_AVAILABLE:
        return []
    
    comments = []
    
    try:
        # Handle SSL certificate issues (common on corporate networks)
        # Check if SSL verification should be disabled
        disable_ssl = os.getenv('DISABLE_SSL_VERIFY', '').lower() in ('1', 'true', 'yes')
        
        if disable_ssl and httplib2:
            # Create http object with SSL verification disabled
            http = httplib2.Http(disable_ssl_certificate_validation=True)
            youtube = build('youtube', 'v3', developerKey=api_key, http=http)
        else:
            youtube = build('youtube', 'v3', developerKey=api_key)
        
        # Get video comments
        request = youtube.commentThreads().list(
            part='snippet',
            videoId=video_id,
            maxResults=min(limit, 100),  # API max is 100 per request
            order='relevance'
        )
        
        response = request.execute()
        
        while response and len(comments) < limit:
            for item in response.get('items', []):
                if len(comments) >= limit:
                    break
                
                comment_data = item['snippet']['topLevelComment']['snippet']
                
                comment = {
                    'text': comment_data.get('textDisplay', ''),
                    'username': comment_data.get('authorDisplayName', ''),
                    'timestamp': comment_data.get('publishedAt', ''),
                    'platform': 'youtube',
                    'url': f'https://www.youtube.com/watch?v={video_id}'
                }
                comments.append(comment)
            
            # Check if there are more pages
            if len(comments) < limit and 'nextPageToken' in response:
                request = youtube.commentThreads().list(
                    part='snippet',
                    videoId=video_id,
                    maxResults=min(limit - len(comments), 100),
                    pageToken=response['nextPageToken'],
                    order='relevance'
                )
                response = request.execute()
            else:
                break
                
    except HttpError as e:
        error_details = e.error_details[0] if e.error_details else {}
        reason = error_details.get('reason', 'unknown')
        
        if reason == 'quotaExceeded':
            print("ERROR: YouTube API quota exceeded.")
            print("Please check your quota in Google Cloud Console or wait until quota resets.")
        elif reason == 'forbidden':
            print("ERROR: YouTube API access forbidden.")
            print("Please check if:")
            print("  - Your API key is valid")
            print("  - YouTube Data API v3 is enabled in your project")
            print("  - Your API key has the necessary permissions")
        elif reason == 'videoNotFound':
            print("ERROR: Video not found.")
            print("The video ID may be invalid or the video may be private/deleted.")
        else:
            print(f"ERROR: YouTube API error: {e}")
            print(f"Reason: {reason}")
        return []
    except Exception as e:
        print(f"ERROR: Unexpected error using YouTube API: {e}")
        import traceback
        traceback.print_exc()
        return []
    
    return comments


def scrape(url: str, limit: int = 100) -> List[Dict]:
    """
    Scrape YouTube comments from a video URL using YouTube Data API v3.
    
    Requires YOUTUBE_API_KEY environment variable to be set.
    
    Args:
        url: YouTube video URL
        limit: Maximum number of comments to retrieve (default: 100)
        
    Returns:
        List of comment dictionaries with keys: text, username, timestamp, platform, url
    """
    # Check if API is available
    if not API_AVAILABLE:
        print("ERROR: google-api-python-client is not installed.")
        print("Please install it with: pip install google-api-python-client")
        return []
    
    # Check if API key is set
    api_key = os.getenv('YOUTUBE_API_KEY')
    if not api_key:
        print("ERROR: YOUTUBE_API_KEY environment variable is not set.")
        print("Please set it using one of these methods:")
        print("  Windows PowerShell: $env:YOUTUBE_API_KEY='your_api_key_here'")
        print("  Windows CMD: set YOUTUBE_API_KEY=your_api_key_here")
        print("  Linux/Mac: export YOUTUBE_API_KEY='your_api_key_here'")
        print("\nTo get an API key:")
        print("  1. Go to https://console.cloud.google.com/")
        print("  2. Create a project or select existing one")
        print("  3. Enable YouTube Data API v3")
        print("  4. Create credentials (API Key)")
        return []
    
    # Extract video ID
    video_id = extract_video_id(url)
    if not video_id:
        print(f"ERROR: Could not extract video ID from URL: {url}")
        print("Please provide a valid YouTube URL (e.g., https://www.youtube.com/watch?v=VIDEO_ID)")
        return []
    
    print("Using YouTube Data API v3...")
    comments = scrape_with_api(video_id, limit)
    
    if not comments:
        print("\nNo comments retrieved. Possible reasons:")
        print("  - Video has comments disabled")
        print("  - API quota exceeded (check Google Cloud Console)")
        print("  - Invalid API key")
        print("  - Video doesn't exist or is private")
    
    return comments

