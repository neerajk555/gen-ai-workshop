# Exercise 4 — Critique Your Own Assignment

**Goal:** Use AI to critique one of your real assignments for ambiguity and "AI-solvability" — before you formally redesign anything in Lab 2.

**Time:** ~7 minutes

**You will create:** `lab1_prompt_engineering/exercise4_assignment_critique.py`

> A heads-up: this exercise can be a little uncomfortable if the critique is blunt. That's the point — better to find out now than from a room full of submissions that all look the same.

---

## Before you start

Have one of your real assignment prompts ready to paste in. No assignment handy? Open [`data/sample_assignment.md`](../data/sample_assignment.md) and copy its text instead.

---

## Step 1 — Create the file

```
lab1_prompt_engineering/exercise4_assignment_critique.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Paste in your assignment

```python
# ✏️ EDIT THIS — paste your own assignment prompt here
ASSIGNMENT_TEXT = """
Write a 1,500-word essay discussing the impact of social media on society.
Your essay should cover both positive and negative effects, and should
reference at least three academic sources. Structure your essay with an
introduction, body paragraphs covering different impacts, and a conclusion
summarizing your position.
"""
```

Replace everything between the triple quotes with your own assignment text (or the sample).

## Step 4 — Give the AI a role suited to this task

This time we'll use a **system message** — a special instruction that sets the AI's role/behavior for the whole conversation, separate from your actual question.

```python
SYSTEM_PROMPT = (
    "You are an expert in academic assessment design, specializing in helping "
    "instructors understand how AI-solvable their assignments are. Be direct "
    "and specific — vague reassurance is not helpful here."
)
```

## Step 5 — Write the critique request

```python
PROMPT = f"""Here is an assignment prompt I give to my students:

---
{ASSIGNMENT_TEXT}
---

Please critique this assignment with three things:
1. Is it ambiguous in any way that could hurt grading consistency?
2. Could a student fully complete this assignment using an AI tool, with
   minimal engagement with the actual course material? Be specific about
   which parts are the most AI-solvable and why.
3. Suggest one concrete change that would make this assignment more
   resistant to being solved entirely by AI.
"""
```

## Step 6 — Send both the system message and the prompt

Notice this is different from earlier exercises — we're now sending **two** messages: a `system` message and a `user` message.

```python
if __name__ == "__main__":
    print("=" * 60)
    print("MODEL RESPONSE:")
    print("=" * 60)
    result = ask(
        [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": PROMPT},
        ]
    )
    print(result)
```

## Step 7 — Save and run

```bash
python lab1_prompt_engineering/exercise4_assignment_critique.py
```

---

## What to notice

Read the critique carefully. If it flagged your assignment as highly AI-solvable, hold onto that — you'll use this exact diagnosis directly in **Lab 2, Part B and C**, where you'll stress-test and then redesign an assignment properly.

## Troubleshooting

Same as previous exercises — see [`SETUP.md`](../SETUP.md) if you hit a connection error.

## Lab 1 complete

Nice work — you've now practiced all five parts of R-C-T-F-E, iteration, and system messages. Move on to [`../lab2_assessment_design_toolkit/README.md`](../lab2_assessment_design_toolkit/README.md) for Lab 2.
