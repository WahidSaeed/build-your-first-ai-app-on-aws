# Part 2: Build the backend with AWS Lambda (30 min)

You end this part with a Lambda function that takes a message, asks Nova Lite with your system prompt, and returns the answer.

## 2.1 Create the function

1. Search **Lambda** > **Create function** > **Author from scratch**.
2. Name: `ai-app`. Runtime: **Python 3.13**. Keep the default role ("Create a new role with basic Lambda permissions").
3. Choose **Create function**.

## 2.2 Paste the code

Replace everything in `lambda_function.py` in the console editor with [`backend/lambda_function.py`](../backend/lambda_function.py), then choose **Deploy**.

What the code does:

- `MODEL_ID` picks the model (Nova Lite through the EU inference profile).
- `SYSTEM_PROMPT` is the app's personality. You change it in Part 4.
- `bedrock.converse(...)` sends the system prompt, the earlier chat and the new message to the model.

## 2.3 Give it more time

**Configuration > General configuration > Edit**: set **Timeout** to `30` seconds. The default 3 seconds is too short for an AI answer.

## 2.4 Allow it to call Bedrock

1. **Configuration > Permissions**, click the role name. IAM opens.
2. **Add permissions > Create inline policy > JSON**, paste [`backend/iam-policy.json`](../backend/iam-policy.json), name it `bedrock-invoke`, create it.

## 2.5 Test it

Open the **Test** tab, create an event named `hello` with [`backend/test-event.json`](../backend/test-event.json), choose **Test**.

You should see `statusCode: 200` and Chef Kai's answer in `body`.

| You see | Fix |
| --- | --- |
| `AccessDeniedException` | Step 2.4 is missing |
| `Task timed out after 3.00 seconds` | Step 2.3 is missing |
| Your change does nothing | Choose **Deploy** after every edit |

Next: [Part 3: Web page](03-web-page.md)
