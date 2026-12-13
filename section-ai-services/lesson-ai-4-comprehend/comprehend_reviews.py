"""Lesson AI-4: Score Ritual Roast customer reviews with Amazon Comprehend.

Usage (from CloudShell, Region eu-west-2):
    python3 comprehend_reviews.py --reviews-file customer-reviews.txt
"""
import argparse
from collections import Counter

import boto3

REGION = "eu-west-2"
BATCH_LIMIT = 25  # BatchDetectSentiment accepts up to 25 documents per call


def score_reviews(comprehend, reviews, language="en"):
    """Return [{review, sentiment, confidence, key_phrases}] for each review."""
    results = []
    for start in range(0, len(reviews), BATCH_LIMIT):
        batch = reviews[start:start + BATCH_LIMIT]
        sentiment = comprehend.batch_detect_sentiment(TextList=batch, LanguageCode=language)
        phrases = comprehend.batch_detect_key_phrases(TextList=batch, LanguageCode=language)
        phrases_by_index = {r["Index"]: r["KeyPhrases"] for r in phrases["ResultList"]}
        for item in sentiment["ResultList"]:
            label = item["Sentiment"]
            results.append({
                "review": batch[item["Index"]],
                "sentiment": label,
                "confidence": round(item["SentimentScore"][label.capitalize()] * 100, 1),
                "key_phrases": [p["Text"] for p in phrases_by_index.get(item["Index"], [])],
            })
        for error in sentiment["ErrorList"]:
            print(f"  Could not score review {start + error['Index']}: {error['ErrorMessage']}")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--reviews-file", required=True, help="One review per line")
    args = parser.parse_args()

    with open(args.reviews_file, encoding="utf-8") as f:
        reviews = [line.strip() for line in f if line.strip()]

    comprehend = boto3.client("comprehend", region_name=REGION)
    results = score_reviews(comprehend, reviews)

    for r in results:
        print(f"[{r['sentiment']:>8} {r['confidence']:5.1f}%] {r['review']}")
        print(f"           key phrases: {', '.join(r['key_phrases'])}")

    totals = Counter(r["sentiment"] for r in results)
    print("\nRitual Roast review summary:", dict(totals))


if __name__ == "__main__":
    main()
