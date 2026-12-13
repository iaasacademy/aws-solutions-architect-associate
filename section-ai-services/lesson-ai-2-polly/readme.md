# Lesson AI-2: Read the daily specials aloud with Amazon Polly

**Scenario:** Ritual Roast wants an audio version of its daily specials for the in-store speakers and its accessible website.

**Service:** Amazon Polly, which converts text to speech. We use the **neural** engine with a **British English** voice (Amy, Emma, Brian or Arthur).

## Part 1: Try it in the console

1. In the London Region, open **Amazon Polly > Text-to-Speech**.
2. Choose **Neural** as the engine and **English, British** as the language. Then pick a voice.
3. Paste the text from [`daily-specials.txt`](daily-specials.txt) and choose **Listen**.

## Part 2: Call the API from CloudShell

```bash
python3 polly_menu_audio.py --text-file daily-specials.txt --out specials.mp3 --bucket $RR_BUCKET
```

Download `specials.mp3` from CloudShell (**Actions > Download file**) and play it.

**Keep this file.** Lesson AI-3 uses it as a sample recording.

## Architect's notes

* Polly is **stateless**. It returns an audio stream, and you decide where to store it. Storing the output in S3 and serving it through CloudFront is a common, cost-effective pattern.
* Use **SSML** to control pauses, emphasis and pronunciation, for example how "Ritual Roast" should sound.
* Caching generated audio in S3 instead of calling Polly on every request is a simple **cost-optimisation** decision.
