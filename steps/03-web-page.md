# Part 3: Add a web page (15 min)

You end this part with a full AI app in your browser.

## 3.1 Give the function a URL

1. In your function: **Configuration > Function URL > Create function URL**.
2. Auth type: **NONE**.
3. **Additional settings** > tick **Configure cross-origin resource sharing (CORS)**: allow origin `*`, allow headers `content-type`, allow methods `POST`. Save.
4. Copy the **Function URL** (it ends in `.lambda-url.eu-central-1.on.aws/`).
5. Check **Configuration > Permissions > Resource-based policy statements**. Creating the URL with auth type NONE adds the statements that let anyone call it. They should match [`backend/function-url-policy.json`](../backend/function-url-policy.json) (with your account ID and function name): `lambda:InvokeFunctionUrl` and `lambda:InvokeFunction` for principal `*`. If one is missing, the URL answers `Forbidden`: click **Add permissions** there and add it.

> The URL is public: anyone with it can use your app, and you pay for their messages. Share it only for your demo and delete it when you are done ([Part 5](05-clean-up.md)).

## 3.2 Open the page

1. Open [`frontend/app.html`](../frontend/app.html) in any text editor.
2. Put your Function URL in `API_URL`.
3. Save, then double-click `app.html` to open it in your browser.
4. Send a message.

Your browser, Lambda and Bedrock are now working together: a real serverless AI app. The page also sends the earlier messages, so the app remembers the conversation.

## 3.3 Bonus: put the page online with Amazon S3

Want a link you can open on your phone or send to a friend? Host `app.html` in an S3 bucket. With the AWS CLI:

```bash
BUCKET=my-ai-app-$RANDOM   # bucket names must be unique worldwide
aws s3api create-bucket --bucket $BUCKET --region eu-central-1 \
  --create-bucket-configuration LocationConstraint=eu-central-1
aws s3api put-public-access-block --bucket $BUCKET --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=false,RestrictPublicBuckets=false
aws s3api put-bucket-policy --bucket $BUCKET --policy \
  '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Principal":"*","Action":"s3:GetObject","Resource":"arn:aws:s3:::'$BUCKET'/*"}]}'
aws s3 cp frontend/app.html s3://$BUCKET/index.html --content-type "text/html; charset=utf-8"
echo "https://$BUCKET.s3.eu-central-1.amazonaws.com/index.html"
```

Open the printed `https://` link. The bucket is public: put only the page in it, nothing private.

To delete it later: `aws s3 rb s3://$BUCKET --force`

Next: [Part 4: Build your own app](04-build-your-own.md)
