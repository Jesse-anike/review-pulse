# REVIEW PULSE — Customer Feedback Analyzer

ReviewPulse turns customer reviews into a compact product-feedback report. It detects simple positive/negative language, groups common issue themes, and highlights recurring complaints.

## Features
- Rule-based sentiment baseline with a transparent lexicon.
- Theme detection for delivery, quality, price, usability, and support.
- Aggregate sentiment and rating statistics.
- Optional LLM executive summary grounded in supplied reviews.

## Run
```bash
python -m unittest discover -s tests -v
python main.py analyze samples/reviews.jsonl
python main.py summarize samples/reviews.jsonl --ai
```
Input JSONL records contain `review` and optional `rating`. Sentiment is a lightweight signal, not definitive interpretation. Set `AI_API_KEY` for optional summary. Python 3.10+.

Author: Anike-Moses Melie Jesse. MIT License.
