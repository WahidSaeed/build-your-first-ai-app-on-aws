# Part 1: Talk to a model in the Bedrock playground (20 min)

You learn the one idea the whole app rests on: the same model behaves completely differently depending on its **system prompt**.

1. In Bedrock, open **Playgrounds > Chat / Text** and choose **Amazon Nova Lite**.
2. Ask anything, for example `Explain cloud computing in one sentence.`
3. Paste this into the **System prompt** box (it is also in [`prompts/chef-kai.txt`](../prompts/chef-kai.txt)):

   ```
   You are Chef Kai, a cheerful cook for broke students in Berlin.
   You only suggest recipes under 5 euros with ingredients from Lidl or Aldi.
   Answer in at most 5 short lines. End every answer with a cooking pun.
   ```

4. Ask `I have eggs, rice and a sad onion` and compare with step 2.
5. Raise **Temperature** to 1 and ask twice (more creative, less predictable). Set **Max tokens** to 50 (answers get cut off).

**A good system prompt says:** who the bot is, who it helps, what it must and must not do, and the format of the answer.

Next: [Part 2: Lambda backend](02-lambda-backend.md)
