# Lesson AI-5: Write menu copy and answer questions with Amazon Bedrock

**Scenario:** Ritual Roast launches new seasonal drinks every month. The team wants a generative AI assistant that drafts menu descriptions and answers customers' coffee questions in the Ritual Roast voice.

**Service:** Amazon Bedrock, which gives you foundation models through one API. We use the **Converse API**, which has the same request shape for every model, so changing the model means changing one ID.

| Model | Model ID | Runs in London? | When to use it |
|---|---|---|---|
| Amazon Nova Lite | `amazon.nova-lite-v1:0` | Yes, in-Region | Default for these labs. It's fast and very low cost. |
| Anthropic Claude Opus 5.5 | `anthropic.claude-opus-5-5` | Yes, in-Region | Higher-quality answers at a higher price per token. |

## Part 1: Try it in the console

1. In the London Region, open **Amazon Bedrock > Chat / Text playground**.
2. Select **Amazon Nova Lite** and ask: *"Write a two-sentence menu description for a honey and oat flat white."*
3. Switch to **Claude Opus 5.5** and ask the same question. Compare the quality, speed and token counts.

> Anthropic models may ask you to submit a short use-case form the first time you use them in an account.

## Part 2: Call the API from CloudShell

```bash
# Menu copy with the default model (Nova Lite)
python3 bedrock_menu_writer.py --drink "Honey and oat flat white" --ingredients "espresso, oat milk, honey"

# Ask the barista a question
python3 bedrock_menu_writer.py --ask "What's the difference between a cortado and a flat white?"

# Same prompt on both models, side by side
python3 bedrock_menu_writer.py --compare --drink "Cinnamon cold brew float" --ingredients "cold brew, vanilla ice cream, cinnamon"

# Switch every call to Claude Opus 5.5
export RR_BEDROCK_MODEL_ID=anthropic.claude-opus-5-5
```

## Architect's notes

* **Model choice is an architecture decision.** Weigh quality, latency, cost per token and data residency, just as you'd weigh instance types.
* **Data residency:** Both models above process requests inside `eu-west-2`. Bedrock also offers **cross-Region inference profiles**, with IDs that start `eu.` or `global.`. They route requests to other Regions for extra capacity, and that may not suit every compliance requirement.
* **Security:** Bedrock doesn't use your prompts to train models. Access is controlled with IAM (`bedrock:InvokeModel` on the model ARN). In the capstones, the call is made by an **ECS task role** in Capstone 2 and a **Lambda execution role** in Capstone 3.
