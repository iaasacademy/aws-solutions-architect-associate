"""Lesson AI-1: Tag a Ritual Roast photo with Amazon Rekognition.

Usage (from CloudShell, Region eu-west-2):
    python3 rekognition_tag_photo.py --bucket $RR_BUCKET --key photos/oc01.png
    python3 rekognition_tag_photo.py --file oc01.png
"""
import argparse
import json

import boto3

REGION = "eu-west-2"


def detect_labels(rekognition, image, max_labels=10, min_confidence=80.0):
    """Return a list of {name, confidence, categories} for the image."""
    response = rekognition.detect_labels(
        Image=image,
        MaxLabels=max_labels,
        MinConfidence=min_confidence,
    )
    return [
        {
            "name": label["Name"],
            "confidence": round(label["Confidence"], 1),
            "categories": [c["Name"] for c in label.get("Categories", [])],
        }
        for label in response["Labels"]
    ]


def build_image(bucket=None, key=None, file=None):
    if file:
        with open(file, "rb") as f:
            return {"Bytes": f.read()}
    return {"S3Object": {"Bucket": bucket, "Name": key}}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--file", help="Local image file (JPEG or PNG, max 5 MB)")
    source.add_argument("--key", help="Object key of an image in S3")
    parser.add_argument("--bucket", help="S3 bucket (required with --key)")
    parser.add_argument("--min-confidence", type=float, default=80.0)
    args = parser.parse_args()
    if args.key and not args.bucket:
        parser.error("--bucket is required with --key")

    rekognition = boto3.client("rekognition", region_name=REGION)
    labels = detect_labels(
        rekognition,
        build_image(args.bucket, args.key, args.file),
        min_confidence=args.min_confidence,
    )
    print(json.dumps(labels, indent=2))

    coffee_words = {"Coffee", "Coffee Cup", "Latte", "Espresso", "Cappuccino", "Beverage", "Cafe"}
    if coffee_words & {label["name"] for label in labels}:
        print("\nRitual Roast verdict: this looks like a coffee photo. Ready for the menu!")
    else:
        print("\nRitual Roast verdict: no coffee detected. Check the photo before publishing.")


if __name__ == "__main__":
    main()
