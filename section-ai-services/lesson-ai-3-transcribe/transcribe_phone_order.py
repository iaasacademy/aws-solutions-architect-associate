"""Lesson AI-3: Turn a recorded Ritual Roast phone order into text with Amazon Transcribe.

Usage (from CloudShell, Region eu-west-2):
    python3 transcribe_phone_order.py --bucket $RR_BUCKET --key audio/phone-order.mp3
"""
import argparse
import json
import time
import uuid

import boto3

REGION = "eu-west-2"


def start_job(transcribe, bucket, key, job_name, language="en-GB"):
    media_format = key.rsplit(".", 1)[-1].lower()
    transcribe.start_transcription_job(
        TranscriptionJobName=job_name,
        Media={"MediaFileUri": f"s3://{bucket}/{key}"},
        MediaFormat=media_format,
        LanguageCode=language,
        OutputBucketName=bucket,
        OutputKey=f"transcripts/{job_name}.json",
    )


def wait_for_job(transcribe, job_name, poll_seconds=5, timeout_seconds=600):
    """Poll until the job finishes. Returns the final job description."""
    deadline = time.monotonic() + timeout_seconds
    while True:
        job = transcribe.get_transcription_job(TranscriptionJobName=job_name)["TranscriptionJob"]
        status = job["TranscriptionJobStatus"]
        if status in ("COMPLETED", "FAILED"):
            return job
        if time.monotonic() > deadline:
            raise TimeoutError(f"Transcription job {job_name} still {status} after {timeout_seconds}s")
        print(f"  {job_name}: {status}...")
        time.sleep(poll_seconds)


def read_transcript(s3, bucket, job_name):
    body = s3.get_object(Bucket=bucket, Key=f"transcripts/{job_name}.json")["Body"].read()
    return json.loads(body)["results"]["transcripts"][0]["transcript"]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--bucket", required=True)
    parser.add_argument("--key", required=True, help="Audio object key, e.g. audio/phone-order.mp3")
    args = parser.parse_args()

    transcribe = boto3.client("transcribe", region_name=REGION)
    s3 = boto3.client("s3", region_name=REGION)
    job_name = f"ritual-roast-order-{uuid.uuid4().hex[:8]}"

    print(f"Starting transcription job {job_name}")
    start_job(transcribe, args.bucket, args.key, job_name)
    job = wait_for_job(transcribe, job_name)
    if job["TranscriptionJobStatus"] == "FAILED":
        raise SystemExit(f"Job failed: {job.get('FailureReason')}")

    print("\nTranscript:\n")
    print(read_transcript(s3, args.bucket, job_name))


if __name__ == "__main__":
    main()
