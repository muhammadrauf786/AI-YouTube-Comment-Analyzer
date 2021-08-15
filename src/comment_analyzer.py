"""
Day 039 - AI YouTube Comment Analyzer
src/comment_analyzer.py

Uses OpenAI to categorize comments into Praise, Questions, Constructive Feedback, and Spam.
CLI entry point.
"""

import os
import sys
import json
import argparse
from pathlib import Path
import pandas as pd
import openai
from dotenv import load_dotenv

from .yt_api import fetch_youtube_comments

load_dotenv()

def analyze_comments(comments: list) -> dict:
    """Sends a batch of comments to OpenAI to categorize them."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    # Pack comments with numeric identifiers
    comments_block = ""
    for idx, c in enumerate(comments, 1):
        comments_block += f"{idx}. {c}\n"
        
    system_prompt = (
        "You are an Audience Analyst. Read this list of YouTube comments.\n"
        "Categorize each comment into exactly one of these categories:\n"
        "1. Praise\n"
        "2. Questions\n"
        "3. Constructive Feedback\n"
        "4. Spam (e.g. links, bot comments, crypto promotions)\n\n"
        "Return a JSON object containing a single key 'categorized' mapping to an array of objects.\n"
        "Each object must look like:\n"
        "  'comment': string\n"
        "  'category': string ('Praise', 'Questions', 'Feedback', 'Spam')"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": comments_block}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"❌ OpenAI categorization failed: {e}")
        return {"categorized": []}

def main():
    parser = argparse.ArgumentParser(description="AI YouTube Comment Analyzer")
    parser.add_argument("url", help="YouTube Video URL.")
    parser.add_argument("--count", "-c", type=int, default=100, help="Max comments to fetch (default: 100).")
    parser.add_argument("--output", "-o", type=Path, help="Output CSV path (default: comments_analysis.csv).")
    
    args = parser.parse_args()
    
    print(f"🕷️ Fetching comments from video...")
    comments = fetch_youtube_comments(args.url, args.count)
    
    if not comments:
        print("❌ No comments to analyze.")
        sys.exit(1)
        
    print(f"🧠 Analyzing {len(comments)} comments via AI...")
    
    # Process in batches of 50 to fit context windows efficiently
    all_results = []
    batch_size = 50
    for i in range(0, len(comments), batch_size):
        batch = comments[i:i+batch_size]
        res = analyze_comments(batch)
        all_results.extend(res.get("categorized", []))
        
    if not all_results:
        print("❌ Failed to parse categorized comments.")
        sys.exit(1)
        
    df = pd.DataFrame(all_results)
    
    out_path = args.output if args.output else Path("comments_analysis.csv")
    df.to_csv(out_path, index=False)
    
    # Print high-level metrics
    print("\n" + "="*40)
    print("📊 CATEGORY SUMMARY")
    print("="*40)
    print(df["category"].value_code_counts() if hasattr(df["category"], "value_code_counts") else df["category"].value_counts())
    print("="*40)
    
    # Show isolated Questions
    questions_df = df[df["category"] == "Questions"]
    if not questions_df.empty:
        print("\n❓ AUDIENCE QUESTIONS")
        for q in questions_df["comment"].head(5):
            print(f"  - {q}")
            
    print(f"\n🎉 Detailed analysis saved to: {out_path}")

if __name__ == "__main__":
    main()
