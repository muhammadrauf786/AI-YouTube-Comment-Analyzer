"""
Day 039 - AI YouTube Comment Analyzer
src/yt_api.py

Fetches YouTube comment threads using google-api-python-client with mock fallback support.
"""

import os
import re
from typing import List, Optional
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from dotenv import load_dotenv

load_dotenv()

def extract_video_id(url: str) -> Optional[str]:
    """Helper to extract YouTube Video ID from a standard URL."""
    pattern = re.compile(
        r'(?:https?://)?(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_\-]{11})'
    )
    match = pattern.search(url)
    return match.group(1) if match else None

def fetch_youtube_comments(video_url: str, max_comments: int = 100) -> List[str]:
    """
    Fetches comments from the YouTube video. 
    Gracefully handles disabled comments (403) and missing API Key.
    """
    video_id = extract_video_id(video_url)
    if not video_id:
        print("❌ Invalid YouTube URL.")
        return []
        
    api_key = os.getenv("YOUTUBE_API_KEY")
    if not api_key:
        print("⚠️ Warning: YOUTUBE_API_KEY not found in environment. Returning mock comments.")
        return [
            "This video was super helpful! Thanks for showing python examples.",
            "Can you explain how to bypass Cloudflare at 5:12?",
            "CHECK OUT THIS FREE CRYPTO SYSTEM -> http://scam.link",
            "I tried this code but got a Playwright TimeoutError. Any ideas?",
            "Nice video, keep up the good work!",
            "Maybe use a parser configuration object instead of string splits next time?",
        ]
        
    try:
        youtube = build("youtube", "v3", developerKey=api_key)
        comments = []
        
        request = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            maxResults=min(max_comments, 100),
            textFormat="plainText"
        )
        
        while request and len(comments) < max_comments:
            response = request.execute()
            for item in response.get("items", []):
                comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
                comments.append(comment)
                
            request = youtube.commentThreads().list_next(request, response)
            
        return comments
        
    except HttpError as e:
        if e.resp.status == 403:
            print("❌ Error: Comments are disabled on this video (HTTP 403).")
        else:
            print(f"❌ YouTube API Error: {e}")
        return []
    except Exception as e:
        print(f"❌ Failed to fetch comments: {e}")
        return []
