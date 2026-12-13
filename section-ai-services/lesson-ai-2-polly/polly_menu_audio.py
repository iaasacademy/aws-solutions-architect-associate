"""Lesson AI-2: Read the Ritual Roast daily specials aloud with Amazon Polly.

Usage (from CloudShell, Region eu-west-2):
    python3 polly_menu_audio.py --text-file daily-specials.txt --out specials.mp3
    python3 polly_menu_audio.py --text-file daily-specials.txt --out specials.mp3 --bucket $RR_BUCKET
"""
import argparse

import boto3

REGION = "eu-west-2"
DEFAULT_VOICE = "Amy"  # British English neural voice. Also try Emma, Brian or Arthur.


def synthesize(polly, text, voice_id=DEFAULT_VOICE, engine="neural"):
    """Return MP3 bytes for the given text."""
    response = polly.synthesize_speech(
        Text=text,
        OutputFormat="mp3",
        VoiceId=voice_id,
        Engine=engine,
        LanguageCode="en-GB",
    )
    return response["AudioStream"].read()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--text-file", required=True)
    parser.add_argument("--out", default="specials.mp3")
    parser.add_argument("--voice", default=DEFAULT_VOICE)
    parser.add_argument("--bucket", help="Optional: also upload the MP3 to this bucket under audio/")
    args = parser.parse_args()

    with open(args.text_file, encoding="utf-8") as f:
        text = f.read().strip()

    polly = boto3.client("polly", region_name=REGION)
    audio = synthesize(polly, text, voice_id=args.voice)
    with open(args.out, "wb") as f:
        f.write(audio)
    print(f"Saved {len(audio):,} bytes of audio to {args.out} (voice: {args.voice})")

    if args.bucket:
        key = f"audio/{args.out}"
        boto3.client("s3", region_name=REGION).put_object(
            Bucket=args.bucket, Key=key, Body=audio, ContentType="audio/mpeg"
        )
        print(f"Uploaded to s3://{args.bucket}/{key}")


if __name__ == "__main__":
    main()
