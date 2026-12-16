# Part 3: Add a web page (15 min)

You end this part with a full AI app in your browser.

## 3.1 Give the function a URL

1. In your function: **Configuration > Function URL > Create function URL**.
2. Auth type: **NONE**.
3. **Additional settings** > tick **Configure cross-origin resource sharing (CORS)**: allow origin `*`, allow headers `content-type`, allow methods `POST`. Save.
4. Copy the **Function URL** (it ends in `.lambda-url.eu-central-1.on.aws/`).

> The URL is public: anyone with it can use your app, and you pay for their messages. Share it only for your demo and delete it when you are done ([Part 5](05-clean-up.md)).

## 3.2 Open the page

1. Open [`frontend/app.html`](../frontend/app.html) in any text editor.
2. Put your Function URL in `API_URL`.
3. Save, then double-click `app.html` to open it in your browser.
4. Send a message.

Your browser, Lambda and Bedrock are now working together: a real serverless AI app. The page also sends the earlier messages, so the app remembers the conversation.

Next: [Part 4: Build your own app](04-build-your-own.md)
