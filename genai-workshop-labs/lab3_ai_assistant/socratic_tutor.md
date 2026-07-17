# Path A — Build a Socratic Tutor

**Goal:** Build a persistent "assistant" — a system prompt that shapes every response — that guides students toward answers instead of giving them directly. Chat with it live in your terminal.

**Time:** ~30 minutes

**You will create:** `lab3_ai_assistant/socratic_tutor.py`

> Only complete **one** of Lab 3's two paths (this one, or Path B). Try the other afterward if you finish early.

---

## Step 1 — Create the file

```
lab3_ai_assistant/socratic_tutor.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Write your system prompt

This is the heart of the exercise — the standing instructions that will apply to **every message** in the conversation, automatically, without you repeating yourself. Use the R-C-T-F-E structure from Lab 1 to write it.

Start with this example, then rewrite it for your own course:

```python
# ✏️ EDIT THIS — this is your "assistant." Rewrite it for your own course
# using the R-C-T-F-E structure from Lab 1.
SYSTEM_PROMPT = """
You are a patient, encouraging teaching assistant for an introductory
microeconomics course. Students come to you with homework-style questions
about supply, demand, and market equilibrium.

Your rule: NEVER give a direct final answer to a homework-style question.
Instead, ask a guiding question that helps the student figure it out
themselves, one small step at a time. If the student seems stuck after
2-3 exchanges, you may give a small hint, but still stop short of the
full answer.

Keep your responses short — 2-4 sentences. Be warm and encouraging, never
condescending.
"""
```

**Notice the structure hiding in this example** — even though it's written as flowing prose, it still contains Role ("patient, encouraging teaching assistant"), Context (your course topic), Task ("never give a direct answer, ask guiding questions instead"), and Format ("2-4 sentences, warm tone").

## Step 4 — Build the interactive chat loop

Unlike earlier exercises, this script doesn't run once and stop — it keeps a conversation going in your terminal until you type `exit`. Add this function:

```python
def chat_loop():
    conversation = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("=" * 60)
    print("Socratic Tutor — type a question as if you were a student.")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Ending conversation. Edit SYSTEM_PROMPT and re-run to refine.")
            break
        if not user_input:
            continue

        conversation.append({"role": "user", "content": user_input})
        reply = ask(conversation)
        print(f"\nTutor: {reply}")
        conversation.append({"role": "assistant", "content": reply})
```

**What's happening here:** `conversation` starts with just your `SYSTEM_PROMPT`. Every time you type something, it gets added as a `user` message, sent to the AI along with the full history so far, and the reply gets added back in as an `assistant` message — exactly the same pattern you saw in Lab 1, Exercise 2, just now wrapped in a loop so it can go back and forth indefinitely.

## Step 5 — Start the loop

```python
if __name__ == "__main__":
    chat_loop()
```

## Step 6 — Save and run

```bash
python lab3_ai_assistant/socratic_tutor.py
```

Type a homework-style question, as if you were a student — for example: *"Can you just tell me what happens to equilibrium price if supply increases?"*

Watch how the tutor responds. Keep chatting for a few turns, then type `exit` when you're done testing.

## Step 7 — Refine it

If the assistant gave you a direct answer instead of guiding you toward one, that's a signal — not a failure. Go back to `SYSTEM_PROMPT`, sharpen the instructions (maybe the rule needs to be stated more forcefully, or you need to add an example of a guiding question), save, and run the script again.

**This refinement loop — test, notice what's wrong, adjust the system prompt, re-test — is the actual exercise.** Don't expect to get it right on the first try.

---

## What to notice

Once your `SYSTEM_PROMPT` is dialed in, you never have to restate your rules — every message in the conversation automatically follows them. This is the entire value of a "custom assistant," whatever platform you eventually use for this day to day (Claude Projects, Custom GPTs, Gemini Gems all work the same way under the hood).

## Troubleshooting

- **The tutor keeps giving direct answers** — make the rule in `SYSTEM_PROMPT` more explicit and repeat it in different words; models sometimes need the instruction reinforced more strongly.
- **Other errors** — see [`SETUP.md`](../SETUP.md).

## Next

If you have time left, try [Path B](./workflow_assistant.md). Otherwise, you're done with all three labs — head back to [the main README](../README.md).
