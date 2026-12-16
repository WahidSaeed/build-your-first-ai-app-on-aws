# Build your first AI app on AWS

A hands-on workshop: in about 2 hours you build a working AI chat app with **Amazon Bedrock** and **AWS Lambda**, then turn it into your own app.

The trick is that the app's personality lives in one **system prompt**. Change the prompt and the page, and the same app becomes a recipe bot, a quiz master or a CV coach.

```mermaid
flowchart LR
    A["Web page<br/>frontend/app.html"] -- "message + chat history" --> B["AWS Lambda<br/>backend/lambda_function.py<br/>(holds the system prompt)"]
    B -- "converse()" --> C["Amazon Bedrock<br/>Amazon Nova Lite"]
    C -- "answer" --> B
    B -- "reply" --> A
```

**Try the finished app:** [Chef Kai live demo](https://sbgl-chef-kai-demo-18bf86.s3.eu-central-1.amazonaws.com/index.html) (online during the 16 Dec 2026 workshop; taken down afterwards).

**Level:** beginner. No AI experience needed. **Cost:** a few cents at most. **Region:** Europe (Frankfurt) `eu-central-1`.

## Get the code

```bash
git clone https://github.com/WahidSaeed/build-your-first-ai-app-on-aws.git
cd build-your-first-ai-app-on-aws
```

No git? Use **Code > Download ZIP** on GitHub.

## Follow the steps

Do them in order. Each one takes 15 to 40 minutes and ends with something that works.

| Part | What you do | Time |
| --- | --- | --- |
| [0. Setup](steps/00-setup.md) | Sign in, pick Frankfurt, set a budget alert | 15 min |
| [1. Bedrock playground](steps/01-bedrock-playground.md) | Talk to a model and write your first system prompt | 20 min |
| [2. Lambda backend](steps/02-lambda-backend.md) | A function that asks the model with your prompt | 30 min |
| [3. Web page](steps/03-web-page.md) | A page you type into: the full app | 15 min |
| [4. Build your own](steps/04-build-your-own.md) | Make it yours with a new prompt and page | 40 min |
| [5. Clean up](steps/05-clean-up.md) | Delete everything so nothing costs money | 2 min |

## Shortcut: deploy with one command

If you have the [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) set up, the scripts do Parts 2 and 3.1 for you:

```bash
./scripts/deploy.sh                           # Chef Kai
./scripts/deploy.sh prompts/quiz-master.txt   # or any prompt file
```

It prints your Function URL: paste it into `API_URL` in `frontend/app.html` and open that file in your browser. When you are done:

```bash
./scripts/cleanup.sh
```

Both scripts use the function name `ai-app` in `eu-central-1`. Change them with `FUNCTION_NAME=my-app AWS_REGION=eu-central-1 ./scripts/deploy.sh`.

## What's in the repo

```
backend/
  lambda_function.py   the Lambda function (Python 3.13)
  iam-policy.json      lets the function call Bedrock
  function-url-policy.json  lets anyone call the public Function URL
  test-event.json      a test event for the Lambda console
frontend/
  app.html             the web page (one file, no build step)
prompts/               ready system prompts: Chef Kai + 8 idea starters
scripts/
  deploy.sh            deploy everything with the AWS CLI
  cleanup.sh           delete everything again
steps/                 the step-by-step guide
```

## Troubleshooting

| You see | Cause | Fix |
| --- | --- | --- |
| `AccessDeniedException` | The role cannot call Bedrock | Add [`iam-policy.json`](backend/iam-policy.json) as an inline policy (step 2.4) |
| `Task timed out after 3.00 seconds` | Default timeout | Set Timeout to 30 s (step 2.3) |
| `ValidationException` about the model | Wrong region or model ID | Use `eu-central-1` and `MODEL_ID = "eu.amazon.nova-lite-v1:0"` |
| "You don't have access to the model" | Model not enabled | Bedrock > Model access > enable Amazon Nova Lite |
| Page says "Could not reach the app" | CORS not set or wrong URL | Check the CORS settings in step 3.1 and paste the full URL with `https://` |
| `Forbidden` from the URL | Auth type is AWS_IAM, or a public permission is missing | Recreate the Function URL with auth type NONE, and check the function's resource-based policy matches [`function-url-policy.json`](backend/function-url-policy.json) |
| Your change does nothing | Code not deployed | Choose **Deploy** after every edit |
| `ThrottlingException` | Too many requests at once | Wait 10 seconds and try again |

## Safety

The Function URL is public: anyone who has it can use your app, and you pay for their messages. Share it only for demos, and run [Part 5](steps/05-clean-up.md) when you are finished.

---

Made for a hands-on workshop of the AWS Student Builder Group at Gisma University of Applied Sciences, Berlin (16 Dec 2026). Community material, not an official AWS project.
