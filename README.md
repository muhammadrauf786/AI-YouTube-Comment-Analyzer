# AI YouTube Comment Analyzer: Audience Buckets, Honest Limits

A small Python sketch that fetches top level comments from a YouTube video through the official Data API, sorts them with a language model into Praise, Questions, Feedback and Spam in batches of fifty, then writes a CSV, prints category counts and surfaces the first five questions.

Write-up with honest limits: https://muhammadrauf.com/ai-youtube-comment-analyzer-questions-praise-spam/

## Honest scope

- Credit: official API, plain text comments, batches of fifty, temperature 0.1, JSON mode, actionable buckets, question list surfaced, missing model key exits.
- Six invented viewers for any video. Without a YouTube key the same six hardcoded comments return whatever the video and count, verified at count 2 and count 500, and the CSV has no mock marker, source, video or date. No local cache despite the plan, every run refetches and re-bills.
- Address forms: Shorts, live and parameter-first watch addresses are rejected, verified. A twelve character identifier is truncated to eleven, verified, and a lookalike host containing the YouTube name is accepted, verified.
- Top level only, and nobody is anybody. Replies are never fetched despite the plan. Author, date, likes, reply count, comment identity and ordering are discarded, so no row links back to YouTube and counts describe the sample, not the audience.
- Pagination overshoots, errors erase. Asking for 150 returned 200, verified, final page never sliced. A malformed second page discarded the good first page, verified. Any 403 is reported as comments disabled, quota included, verified. No retry, partial result or cost guard.
- Batches of fifty, denominator optional. Reply count, order, text and categories are never reconciled: altered text, category Banana and an extra field accepted verbatim, verified. Missing category crashes the summary after the CSV is written, verified. A failed batch silently deletes fifty viewers. Feedback is named two ways in the prompt. Comment text is unfenced and embedded newlines break prompt numbering, verified, so public comments can steer their own labels.
- Thin CSV: comment and category only, no provenance or counts reconciliation, silent overwrite, output folder not created, spreadsheet formula text unsanitised, questions not deduplicated into themes. Tests cover address extraction only and need the full YouTube client installed. README and licence were empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-YouTube-Comment-Analyzer.git
cd AI-YouTube-Comment-Analyzer
pip install -r requirements.txt
# Create a .env file with YOUTUBE_API_KEY and OPENAI_API_KEY, then:
python -m src.comment_analyzer "https://www.youtube.com/watch?v=VIDEO_ID" --count 100 --output comments_analysis.csv
```

## Testing

Checked 28 December 2026. All three Python files compile. Behaviour verified by direct execution with stubbed dependencies and real pandas handling, covering address forms, mock fallback at two counts, pagination overshoot, zero and negative counts, malformed second page, 403 handling, unvalidated reply, prompt numbering, provider failure, client construction crash and missing category summary crash. Existing test suite not run, pytest, YouTube client, model library and dotenv not installed. No live video fetch or model call made.

## Build order

1. Label or remove the mock fallback, stamp source, video, date and counts into output.
2. Proper address parsing: Shorts, live, parameter order, exact identifier, anchored hosts.
3. Keep comment identity, author, date, likes and reply count, fetch replies, record ordering.
4. Slice pagination, bound counts with cost estimate, keep partial results, distinguish quota from disabled, cache fetches.
5. Reconcile batches by identifier, allowed categories only, original text from data, failed batches in the denominator.
6. Fence comment text, cap length, deduplicate questions into themes, sanitise CSV, create folders, no silent overwrite.
7. Test mock, overshoot, malformed pages and bad replies offline.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep provenance, reconciliation and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
