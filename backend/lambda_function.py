import base64
import json
import os

import boto3

bedrock = boto3.client("bedrock-runtime")

# The model: Amazon Nova Lite through the EU inference profile.
MODEL_ID = "eu.amazon.nova-lite-v1:0"

# The app's personality. Change this in Part 4.
# (scripts/deploy.sh can also set it from a file in prompts/ via the
# SYSTEM_PROMPT environment variable, which wins over the text below.)
SYSTEM_PROMPT = os.environ.get("SYSTEM_PROMPT") or """You are Chef Kai, a cheerful cook for broke students in Berlin.
You only suggest recipes under 5 euros with ingredients from Lidl or Aldi.
Answer in at most 5 short lines. End every answer with a cooking pun."""


def reply(status, data):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(data),
    }


def lambda_handler(event, context):
    raw = event.get("body") or "{}"
    if event.get("isBase64Encoded"):
        raw = base64.b64decode(raw).decode("utf-8")

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return reply(400, {"error": "Send JSON like {\"message\": \"hi\"}"})

    message = str(data.get("message", "")).strip()
    if not message:
        return reply(400, {"error": "message is empty"})

    # Earlier turns of the chat, sent by the web page so the model remembers them.
    # Each item looks like {"role": "user" or "assistant", "text": "..."}.
    messages = []
    for turn in data.get("history", [])[-10:]:
        role, text = turn.get("role"), str(turn.get("text", ""))[:2000]
        if role in ("user", "assistant") and text:
            messages.append({"role": role, "content": [{"text": text}]})
    while messages and messages[0]["role"] != "user":
        messages.pop(0)  # Bedrock wants the chat to start with the user
    messages.append({"role": "user", "content": [{"text": message[:2000]}]})

    response = bedrock.converse(
        modelId=MODEL_ID,
        system=[{"text": SYSTEM_PROMPT}],
        messages=messages,
        inferenceConfig={"maxTokens": 500, "temperature": 0.7},
    )
    answer = response["output"]["message"]["content"][0]["text"]
    return reply(200, {"reply": answer})
