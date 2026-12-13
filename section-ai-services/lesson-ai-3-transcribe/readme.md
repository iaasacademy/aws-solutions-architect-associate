# Lesson AI-3: Turn phone orders into text with Amazon Transcribe

**Scenario:** Ritual Roast takes large office orders by phone. The shops want each call turned into text automatically so baristas can start preparing the order straight away.

**Service:** Amazon Transcribe, which converts speech to text. This lesson uses a **batch** transcription job. Transcribe also supports real-time streaming.

## Part 1: Create a sample "phone call"

We don't have a real recording, so we'll make one with Polly from Lesson AI-2, this time using a different voice:

```bash
python3 ../lesson-ai-2-polly/polly_menu_audio.py \
  --text-file phone-order.txt --out phone-order.mp3 --voice Brian --bucket $RR_BUCKET
```

This uploads the audio to `s3://$RR_BUCKET/audio/phone-order.mp3`.

## Part 2: Try it in the console

1. In the London Region, open **Amazon Transcribe > Transcription jobs > Create job**.
2. For **Language**, choose **English, British**. For **Input**, choose `s3://<your bucket>/audio/phone-order.mp3`.
3. Create the job, wait for **Complete**, and read the transcript preview.

## Part 3: Call the API from CloudShell

```bash
python3 transcribe_phone_order.py --bucket $RR_BUCKET --key audio/phone-order.mp3
```

## Architect's notes

* Batch transcription is **asynchronous**. You start a job and then poll it, or receive an EventBridge event when it completes. In production you wouldn't poll in a loop. Instead, you'd trigger a Lambda function from the `Transcribe Job State Change` event.
* Transcribe reads audio from **S3** and writes the transcript JSON back to S3, so the bucket policy and the caller's IAM permissions both matter.
* Try chaining services. Pass the transcript to **Comprehend** (Lesson AI-4) to extract the items ordered, or to **Bedrock** (Lesson AI-5) to produce a formatted order ticket.
