"""Lesson AI-5: Write Ritual Roast menu copy with Amazon Bedrock (Converse API).

Usage (from CloudShell, Region eu-west-2):
    python3 bedrock_menu_writer.py --drink "Honey and oat flat white" --ingredients "espresso, oat milk, honey"
    python3 bedrock_menu_writer.py --ask "What's the difference between a cortado and a flat white?"
    python3 bedrock_menu_writer.py --compare --drink "Cinnamon cold brew float" --ingredients "cold brew, vanilla ice cream, cinnamon"

The model is set with the RR_BEDROCK_MODEL_ID environment variable. Both defaults run in-Region in London.
"""
import argparse
import os
import time

import boto3

REGION = "eu-west-2"
NOVA_LITE = "amazon.nova-lite-v1:0"
CLAUDE_OPUS = "anthropic.claude-opus-5-5"
MODEL_ID = os.environ.get("RR_BEDROCK_MODEL_ID", NOVA_LITE)

SYSTEM_PROMPT = (
    "You are the friendly head barista at Ritual Roast Coffee, an independent London coffee roaster. "
    "Write in British English, keep answers short and warm, and never invent allergen or health claims."
)


def ask_bedrock(bedrock, prompt, model_id=MODEL_ID, max_tokens=300, temperature=0.7):
    """Send one prompt with the Converse API. Returns (text, usage)."""
    response = bedrock.converse(
        modelId=model_id,
        system=[{"text": SYSTEM_PROMPT}],
        messages=[{"role": "user", "content": [{"text": prompt}]}],
        inferenceConfig={"maxTokens": max_tokens, "temperature": temperature},
    )
    text = "".join(block.get("text", "") for block in response["output"]["message"]["content"])
    return text.strip(), response["usage"]


def menu_prompt(drink, ingredients):
    return (
        f"Write a two-sentence menu description for our drink '{drink}'. "
        f"Ingredients: {ingredients}. Make it tempting but honest."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--drink")
    parser.add_argument("--ingredients", default="")
    parser.add_argument("--ask", help="Ask the barista a free-form question instead")
    parser.add_argument("--compare", action="store_true", help="Run the prompt on Nova Lite and Claude Opus 5.5")
    args = parser.parse_args()
    if not (args.drink or args.ask):
        parser.error("give --drink or --ask")

    prompt = args.ask or menu_prompt(args.drink, args.ingredients)
    bedrock = boto3.client("bedrock-runtime", region_name=REGION)

    for model_id in ([NOVA_LITE, CLAUDE_OPUS] if args.compare else [MODEL_ID]):
        started = time.perf_counter()
        text, usage = ask_bedrock(bedrock, prompt, model_id=model_id)
        elapsed = time.perf_counter() - started
        print(f"--- {model_id} ({elapsed:.1f}s, {usage['inputTokens']} in / {usage['outputTokens']} out tokens)")
        print(text, "\n")


if __name__ == "__main__":
    main()
