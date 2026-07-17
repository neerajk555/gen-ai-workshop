# Exercise 2 — Iterate the Prompt

**Goal:** Practice the refinement loop — sending a follow-up request in the same conversation and observing how the AI adjusts based on specific feedback.

**Time:** ~10 minutes

**You will create:** `lab1_prompt_engineering/exercise2_iterate_prompt.py`

---

## Before you start

Complete Exercise 1 first — this exercise reuses the same idea, one level up.

---

## Step 1 — Create the file

Create a new file:

```
lab1_prompt_engineering/exercise2_iterate_prompt.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Set up your original request

```python
# ✏️ EDIT THIS — reuse your Exercise 1 topic, or try a new one
COURSE_TOPIC = "Supply and demand in a microeconomics course"
STUDENT_LEVEL = "Second-year undergraduate, has completed one prior economics course"

ORIGINAL_REQUEST = (
    f"You are an experienced curriculum designer. Generate a 10-minute lecture "
    f"outline on '{COURSE_TOPIC}' for the following audience: {STUDENT_LEVEL}. "
    f"Format as a bulleted outline."
)
```

## Step 4 — Write two specific refinement requests

This is the part you'll edit most carefully. Vague feedback like "make it better" produces a vague change. Specific feedback produces a specific, useful change.

```python
# ✏️ EDIT THIS — write two specific refinement requests
REFINEMENT_1 = "Make this simpler — assume even less prior knowledge than I described."
REFINEMENT_2 = "Add one short in-class discussion activity partway through the lecture."
```

Feel free to replace these with refinements that actually matter for your own lecture outline.

## Step 5 — Add a small helper for printing

To keep the output readable, add this:

```python
def print_section(title, content):
    print("=" * 60)
    print(title)
    print("=" * 60)
    print(content)
    print()
```

## Step 6 — Build the multi-turn conversation

This is the key concept of the exercise: to iterate, you don't just send a new prompt — you send the **entire conversation so far**, including the AI's previous reply, so it has full context of what it already said.

```python
if __name__ == "__main__":
    # Turn 1: original request
    conversation = [{"role": "user", "content": ORIGINAL_REQUEST}]
    response_1 = ask(conversation)
    print_section("VERSION 1 (original request)", response_1)

    # Turn 2: first refinement — note we add the assistant's reply AND the
    # new user message, so the model has full context of the conversation
    conversation.append({"role": "assistant", "content": response_1})
    conversation.append({"role": "user", "content": REFINEMENT_1})
    response_2 = ask(conversation)
    print_section(f"VERSION 2 (after: '{REFINEMENT_1}')", response_2)

    # Turn 3: second refinement
    conversation.append({"role": "assistant", "content": response_2})
    conversation.append({"role": "user", "content": REFINEMENT_2})
    response_3 = ask(conversation)
    print_section(f"VERSION 3 (after: '{REFINEMENT_2}')", response_3)

    print("Compare the three versions above. Notice how specific feedback")
    print("produces a more targeted change than vague feedback would.")
```

**Notice the pattern:** every time you get a reply, you append it to `conversation` as `"role": "assistant"` *before* appending your next message as `"role": "user"`. Skipping this step is the single most common mistake people make when trying to build multi-turn AI conversations — without it, the model has no memory of what it just said.

## Step 7 — Save and run

```bash
python lab1_prompt_engineering/exercise2_iterate_prompt.py
```

You'll see three versions print out, one after another.

---

## What to notice

Compare Version 1, 2, and 3 side by side in your terminal. This refining loop — ask, read, refine, re-ask — **is** the actual skill of prompting. Nobody writes the perfect prompt on the first try, and that's normal, not a failure.

## Troubleshooting

- **The AI's response in Version 2 or 3 seems to ignore your refinement** — double check you appended `response_1` / `response_2` to `conversation` *before* appending the next refinement message. If the order is wrong, the model loses context.
- **Same errors as Exercise 1** — see that exercise's Troubleshooting section or [`SETUP.md`](../SETUP.md).

## Next

Move on to [`exercise3_discussion_questions.md`](./exercise3_discussion_questions.md).
