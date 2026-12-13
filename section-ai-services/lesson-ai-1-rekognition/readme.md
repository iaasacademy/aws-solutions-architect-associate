# Lesson AI-1: Tag Ritual Roast photos with Amazon Rekognition

**Scenario:** Ritual Roast's marketing team uploads hundreds of photos of drinks and shops. They want each photo tagged automatically so it can be found later, and they want a warning when an uploaded photo has nothing to do with coffee.

**Service:** Amazon Rekognition `DetectLabels`, an image analysis model that's already trained. You don't have to train anything.

## Part 1: Try it in the console

1. In the London Region, open **Amazon Rekognition > Label detection**.
2. Upload one of the Ritual Roast images, such as `images/oc01.png` from `section16/project16-4/RitualRoast-Version3.zip`.
3. Look at the labels and their confidence scores. Change the confidence threshold and see how the list changes.

## Part 2: Call the API from CloudShell

```bash
# Upload a Ritual Roast photo to the lab bucket
aws s3 cp oc01.png s3://$RR_BUCKET/photos/oc01.png

# Tag it
python3 rekognition_tag_photo.py --bucket $RR_BUCKET --key photos/oc01.png
```

You can also send the image bytes directly without S3:

```bash
python3 rekognition_tag_photo.py --file oc01.png
```

## Architect's notes

* Rekognition reads images **directly from S3** when the caller has `s3:GetObject` permission. That avoids sending large payloads over the network.
* The `MinConfidence` value is a trade-off between precision and recall. It's a common design choice in automated moderation pipelines.
* In **Capstone 3**, this same call runs inside a Lambda function that's triggered by an S3 upload event. That's a classic event-driven serverless pattern.
