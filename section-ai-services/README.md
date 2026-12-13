# AI Services for Solutions Architects (Ritual Roast)

This section comes **before Capstone Project 1**. It introduces the AWS AI services that appear in the SAA-C03 exam guide at a conceptual level, and gives you a short, hands-on lab for each one. Every capstone project later reuses one of these services, so complete this section first.

All labs use **Ritual Roast Coffee**, our fictitious UK coffee company, and run in the **Europe (London) Region, `eu-west-2`**.

| Lesson | Service | What you build for Ritual Roast | Used again in |
|---|---|---|---|
| [AI-1](lesson-ai-1-rekognition) | Amazon Rekognition | Automatically tag photos of drinks and the shop | Capstone 3 |
| [AI-2](lesson-ai-2-polly) | Amazon Polly | Read the daily specials menu aloud in a British voice | |
| [AI-3](lesson-ai-3-transcribe) | Amazon Transcribe | Turn a recorded phone order into text | |
| [AI-4](lesson-ai-4-comprehend) | Amazon Comprehend | Score customer reviews as positive, negative, neutral or mixed | Capstone 1 |
| [AI-5](lesson-ai-5-bedrock) | Amazon Bedrock (Amazon Nova Lite) | Generate menu descriptions and answer barista questions | Capstones 2 and 3 |

## Before you start

1. Sign in to the AWS Management Console and switch the Region selector to **Europe (London)**.
2. Open **AWS CloudShell** from the console toolbar. CloudShell already has Python 3, boto3 and the AWS CLI installed, so there is nothing to set up locally.
3. Create a lab bucket for this section (bucket names must be globally unique):

   ```bash
   export RR_BUCKET=ritual-roast-ai-labs-$RANDOM
   aws s3 mb s3://$RR_BUCKET --region eu-west-2
   echo $RR_BUCKET
   ```

4. Upload this section's folder to CloudShell (**Actions > Upload file**), or clone the repository:

   ```bash
   git clone https://github.com/iaasacademy/aws-solutions-architect-associate.git
   cd aws-solutions-architect-associate/section-ai-services
   ```

5. If you are using an IAM user rather than an administrator, attach the policy in [`ai-services-lab-policy.json`](ai-services-lab-policy.json). Replace `YOUR-BUCKET-NAME` first.

## Architect's notes (exam relevance)

* These are **managed AI services**. You call an API, and AWS runs and scales the models. There are no servers, GPUs or training to manage.
* Access is controlled by **IAM**, just like every other AWS service. Applications should use **IAM roles** (EC2 instance profiles, ECS task roles and Lambda execution roles), never access keys.
* **Data residency:** Rekognition, Polly, Transcribe, Comprehend and Amazon Nova models all run *inside* the London Region. Some Bedrock models, such as Anthropic Claude, are only available from London through **cross-Region inference profiles**, which can process requests in other Regions. That's an architecture decision, and it can come up in exam scenarios.
* **Cost:** Every lab here costs pennies when you use the sample data. Delete the S3 bucket at the end (see the bottom of this page).

## Clean up

```bash
aws s3 rb s3://$RR_BUCKET --force
```
