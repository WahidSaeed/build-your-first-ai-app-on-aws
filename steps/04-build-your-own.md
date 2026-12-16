# Part 4: Build your own app (40 min, teams of 2 to 3)

Turn Chef Kai into your own app. You change three things:

1. **The system prompt**: `SYSTEM_PROMPT` in the Lambda code (then **Deploy**).
2. **The page text**: the title, intro line and placeholder in `app.html`.
3. **The colours**, if you like (the `<style>` block in `app.html`).

## The 40 minutes

| Time | Do |
| --- | --- |
| 5 min | Pick an idea. One sentence: "It helps [who] to [do what]." |
| 10 min | Write the system prompt. Test it in the Bedrock playground first; it is faster. |
| 15 min | Build: paste the prompt, Deploy, change the page. |
| 10 min | Rehearse: pick your 2 best messages for the demo. |

## Idea starters

Each one has a ready system prompt in [`prompts/`](../prompts) to start from.

| Idea | What it does | Prompt |
| --- | --- | --- |
| Anmeldung buddy | Explains German bureaucracy in plain English | [anmeldung-buddy.txt](../prompts/anmeldung-buddy.txt) |
| Quiz master | 5 questions on your topic, one at a time, then a score | [quiz-master.txt](../prompts/quiz-master.txt) |
| CV fixer | Turns a weak CV line into a strong one | [cv-fixer.txt](../prompts/cv-fixer.txt) |
| Roast my code | Kindly funny code review with one real fix | [roast-my-code.txt](../prompts/roast-my-code.txt) |
| Deutsch partner | Chats in simple German and corrects you | [deutsch-partner.txt](../prompts/deutsch-partner.txt) |
| Excuse generator | Creative, harmless excuses for being late | [excuse-generator.txt](../prompts/excuse-generator.txt) |
| Study planner | Exam date and topics in, daily plan out | [study-planner.txt](../prompts/study-planner.txt) |
| Pitch judge | Rates a startup idea and asks one hard question | [pitch-judge.txt](../prompts/pitch-judge.txt) |

## Level up

- Ask for a fixed answer format in the prompt (a table, a score out of 10) and style the page to match.
- Add a dropdown to the page that sends a `mode` field, and switch between two system prompts in Lambda.
- Swap `MODEL_ID` for another Bedrock model available in Frankfurt and compare answers.

## Rules for the demo

- Show it live, from your own app.
- No personal data of real people in prompts or demos.
- Your app must refuse harmful or hateful requests: add that line to your prompt.

## Demo format (2 minutes per team)

1. 15 s: who you are and the one-sentence idea.
2. 75 s: live demo with your 2 best messages.
3. 30 s: show your system prompt and what you changed to make it work.

Next: [Part 5: Clean up](05-clean-up.md)
