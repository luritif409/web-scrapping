"""
Main CLI entry point for social media comment scraper.
Supports scraping comments from YouTube, Instagram, TikTok, Facebook, and Twitter/X.
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List, Dict

# Fix encoding for Windows console
if sys.platform == 'win32':
    import io
    if sys.stdout.encoding != 'utf-8':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    if sys.stderr.encoding != 'utf-8':
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from services.youtube_scraper import scrape as scrape_youtube
from services.instagram_scraper import scrape as scrape_instagram
from services.tiktok_scraper import scrape as scrape_tiktok
from services.facebook_scraper import scrape as scrape_facebook
from services.twitter_scraper import scrape as scrape_twitter


def save_results(comments: List[Dict], output_path: str = "data/results.json"):
    """
    Save scraped comments to JSON file.
    
    Args:
        comments: List of comment dictionaries
        output_path: Path to output JSON file
    """
    # Ensure data directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Load existing results if file exists
    existing_comments = []
    if os.path.exists(output_path):
        try:
            with open(output_path, 'r', encoding='utf-8') as f:
                existing_comments = json.load(f)
        except (json.JSONDecodeError, IOError):
            existing_comments = []
    
    # Merge with new comments (avoid duplicates)
    existing_texts = {c.get('text', '') for c in existing_comments}
    new_comments = [c for c in comments if c.get('text', '') not in existing_texts]
    
    # Combine and save
    all_comments = existing_comments + new_comments
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(all_comments, f, indent=2, ensure_ascii=False)
    
    print(f"\n[OK] Saved {len(new_comments)} new comments to {output_path}")
    print(f"  Total comments in file: {len(all_comments)}")


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description='Scrape comments from social media platforms',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --platform youtube --url "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --limit 200
  python main.py --platform instagram --url "https://www.instagram.com/p/ABC123/" --limit 100
  python main.py --platform tiktok --url "https://www.tiktok.com/@user/video/123" --limit 50
        """
    )
    
    parser.add_argument(
        '--platform',
        type=str,
        required=True,
        choices=['youtube', 'instagram', 'tiktok', 'facebook', 'twitter'],
        help='Social media platform to scrape from'
    )
    
    parser.add_argument(
        '--url',
        type=str,
        required=True,
        help='URL of the post/video to scrape comments from'
    )
    
    parser.add_argument(
        '--limit',
        type=int,
        default=100,
        help='Maximum number of comments to retrieve (default: 100)'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        default='data/results.json',
        help='Output JSON file path (default: data/results.json)'
    )
    
    args = parser.parse_args()
    
    # Map platform to scraper function
    scrapers = {
        'youtube': scrape_youtube,
        'instagram': scrape_instagram,
        'tiktok': scrape_tiktok,
        'facebook': scrape_facebook,
        'twitter': scrape_twitter
    }
    
    scraper_func = scrapers[args.platform]
    
    print(f"\n{'='*60}")
    print(f"Scraping {args.platform.upper()} comments")
    print(f"URL: {args.url}")
    print(f"Limit: {args.limit}")
    print(f"{'='*60}\n")
    
    try:
        # Scrape comments
        comments = scraper_func(args.url, args.limit)
        
        if not comments:
            print(f"\n[WARNING] No comments found for {args.platform}")
            print("This could be due to:")
            print("  - Platform restrictions/anti-scraping measures")
            print("  - Authentication requirements")
            print("  - Invalid URL or post with no comments")
            print("  - Rate limiting")
            return
        
        print(f"\n[OK] Successfully scraped {len(comments)} comments")
        
        # Display sample comments
        print("\nSample comments:")
        print("-" * 60)
        for i, comment in enumerate(comments[:3], 1):
            print(f"\n{i}. @{comment.get('username', 'Unknown')}")
            print(f"   {comment.get('text', '')[:100]}...")
            if comment.get('timestamp'):
                print(f"   Time: {comment.get('timestamp')}")
        
        if len(comments) > 3:
            print(f"\n... and {len(comments) - 3} more comments")
        
        # Save results
        save_results(comments, args.output)
        
    except KeyboardInterrupt:
        print("\n\n[WARNING] Scraping interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Error during scraping: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()

