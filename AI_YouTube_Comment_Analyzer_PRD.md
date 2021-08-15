# Product Requirements Document (PRD)

**Project Title:** Day 039 - AI YouTube Comment Analyzer
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** YouTubers, Marketing Agencies, Brand Managers.

## 1. Executive Summary & Objective
The "AI YouTube Comment Analyzer" fetches the top comments from a specific YouTube video URL and uses an LLM to gauge audience reaction. Rather than just determining positive/negative sentiment, it categorizes comments into specific buckets: "Questions", "Constructive Feedback", "Spam", and "Praise", outputting a clean report for creators.

## 2. Core Features & Capabilities
- **API Extraction:** Uses the `google-api-python-client` to fetch the top 500 comments and replies from a video.
- **AI Categorization:** Groups the comments into actionable buckets (e.g., extracting all genuine viewer questions so the creator can answer them in a Q&A video).
- **Spam Filtering:** Identifies and separates crypto-scam comments or generic bot spam.
- **CSV Export:** Optionally exports the categorized data into a CSV for easy viewing in Excel.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Procedural script with chunked API processing.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `google-api-python-client`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_039_AI_YouTube_Comment_Analyzer/
├── Day_039_AI_YouTube_Comment_Analyzer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── yt_api.py
│   └── comment_analyzer.py
└── tests/
    ├── __init__.py
    └── test_yt.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Creator Economy" style. Highlights how this saves hours of manual comment reading. "White-Hat Educational Disclaimer" included.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup YouTube Comment Analyzer project`.
  - **Commit 2:** Message: `Add Google API client for fetching comment threads`.
  - **Commit 3:** Message: `Implement LLM categorization and CSV export`.

## 5. Security & Edge Cases
- **Disabled Comments:** The script must gracefully handle HTTP 403 errors if comments are disabled on the target video, providing a user-friendly error message.
- **Quota Limits:** The YouTube Data API has strict daily quotas. The script should minimize calls by using pagination efficiently and storing intermediate results in a local JSON cache.
