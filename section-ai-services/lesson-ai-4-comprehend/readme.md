# Lesson AI-4: Score customer reviews with Amazon Comprehend

**Scenario:** Ritual Roast collects customer feedback from every shop. The operations team wants every review scored automatically as positive, negative, neutral or mixed, so they can follow up on unhappy customers quickly.

**Service:** Amazon Comprehend, which does natural language processing (NLP). We use **sentiment analysis** and **key phrase extraction**.

## Part 1: Try it in the console

1. In the London Region, open **Amazon Comprehend > Real-time analysis**.
2. Paste one line from [`customer-reviews.txt`](customer-reviews.txt) and choose **Analyze**.
3. Look at the **Sentiment** and **Key phrases** tabs. Try the "mixed" review about the cold brew float.

## Part 2: Call the API from CloudShell

```bash
python3 comprehend_reviews.py --reviews-file customer-reviews.txt
```

## Architect's notes

* `BatchDetectSentiment` scores up to **25 documents per call**. Batching cuts the number of API calls and helps you stay within throttling limits.
* For large archives, such as a year of reviews stored in S3, use an **asynchronous analysis job** instead of real-time calls.
* In **Capstone 1**, the Ritual Roast web app on EC2 calls Comprehend each time a customer submits feedback. It authenticates with the **EC2 instance profile** (an IAM role), so there are no access keys on the server.
