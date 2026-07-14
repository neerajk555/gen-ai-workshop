# Path B — Build a Workflow Assistant

**Goal:** Build a persistent assistant scoped to one repeatable task you do often — e.g., summarizing papers for a literature review, or drafting grading rubrics. Chat with it live in your terminal.

**Time:** ~30 minutes

**You will create:** `lab3_ai_assistant/workflow_assistant.py`

> Only complete **one** of Lab 3's two paths (this one, or Path A — the Socratic Tutor). Try the other afterward if you finish early.

---

## Step 1 — Create the file

```
lab3_ai_assistant/workflow_assistant.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Write your system prompt

Same core idea as Path A, but scoped to a specific, repeatable research or admin task instead of a teaching interaction. Use R-C-T-F-E again. Start with this example (summarizing papers for a literature review), then rewrite it for your own task:

```python
# ✏️ EDIT THIS — this is your "assistant." Rewrite it for your own repeatable
# task using the R-C-T-F-E structure from Lab 1. The example below is for
# summarizing academic papers for a literature review.
SYSTEM_PROMPT = """
You are a research assistant helping a faculty member build a literature
review. Every time you are given a paper's title, abstract, or full text,
respond with a summary in EXACTLY this format:

**Citation:** [author, year, title — if known, otherwise say "not provided"]
**Key finding:** [1-2 sentences]
**Methodology:** [1 sentence]
**Relevance to my research:** [1 sentence — flag if unclear from the input]

Keep every section brief. If the input doesn't contain enough information
for a section, say so explicitly rather than guessing.
"""
```

**Notice the strict output format specified in the Task/Format instructions** — this matters more for a workflow assistant than a tutor, because the whole point is consistency every time you use it. If you want your rubric-drafting assistant to always produce a markdown table, say so explicitly here.

## Step 4 — Build the interactive chat loop

Identical pattern to Path A:

```python
def chat_loop():
    conversation = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("=" * 60)
    print("Workflow Assistant — paste in a paper abstract, a rubric request,")
    print("or whatever your chosen task is. Type 'exit' to quit.")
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
        print(f"\nAssistant: {reply}")
        conversation.append({"role": "assistant", "content": reply})
```

## Step 5 — Start the loop

```python
if __name__ == "__main__":
    chat_loop()
```

## Step 6 — Save and run

```bash
python lab3_ai_assistant/workflow_assistant.py
```

Test it with two or three realistic inputs for your chosen task — for example, paste in an abstract from a paper you've actually read, and see if the summary format matches what you specified. Type `exit` when done.

## Step 7 — Refine it

If the output format wasn't consistent, or missed something you care about, go back to `SYSTEM_PROMPT`, make the instructions more specific, save, and re-run. Same refinement loop as every other exercise today — this is normal, not a sign you did something wrong.

---

## What to notice

Once this is dialed in, you have a tool you can reuse for the rest of the semester — every literature review paper, every rubric — without ever re-explaining your format preferences again.

## Troubleshooting

- **Output format is inconsistent between messages** — make the format instructions in `SYSTEM_PROMPT` more rigid and explicit (e.g., spell out the exact structure, as in the example above).
- **Other errors** — see [`SETUP.md`](../SETUP.md).

## Next

If you have time left, try [Path A](./socratic_tutor.md). Otherwise, you're done with all three labs — head back to [the main README](../README.md).
