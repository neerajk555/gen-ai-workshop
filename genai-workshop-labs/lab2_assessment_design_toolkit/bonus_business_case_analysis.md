# Bonus — Business Case Analysis

> **Optional.** This exercise isn't part of the core 40-minute lab — it's here for anyone who finishes Parts A–D early, or who wants extra practice specifically relevant to business/management/strategy teaching. Skip it if you're short on time.

**Goal:** Use AI to analyze a business case — generating a summary, discussion questions, and key decision points — directly reusable as classroom material if you teach business, management, or strategy.

**Time:** ~10 minutes (optional, if time allows)

**You will create:** `lab2_assessment_design_toolkit/bonus_business_case_analysis.py`

---

## Before you start

You'll use the sample case at [`data/sample_business_case.md`](../data/sample_business_case.md). If you have your own short case study, feel free to replace the contents of that file with yours, or point your script at a different file (Step 3 shows you how).

---

## Step 1 — Create the file

```
lab2_assessment_design_toolkit/bonus_business_case_analysis.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Point at your case file

```python
# ✏️ EDIT THIS if you want to use your own case file instead of the sample
CASE_FILE_PATH = os.path.join(
    os.path.dirname(__file__), "..", "data", "sample_business_case.md"
)
```

## Step 4 — Add a function to load the case text from disk

This is a new pattern for this lab: instead of typing your source material directly into the script (like you did in Lab 1), you're reading it from a file.

```python
def load_case_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
```

## Step 5 — Add a small helper for printing

```python
def print_section(title, content):
    print("=" * 60)
    print(title)
    print("=" * 60)
    print(content)
    print()
```

## Step 6 — Generate three things from the case, one at a time

Add this main block. Notice each of the three requests is a **separate call** to `ask()` — each with a specific, single task, rather than one large prompt asking for everything at once. This tends to produce more focused, usable output for each piece.

```python
if __name__ == "__main__":
    case_text = load_case_text(CASE_FILE_PATH)

    # 1. Summary
    summary_prompt = (
        f"Summarize the following business case in 3-4 sentences, suitable "
        f"for a student who hasn't read the full case yet:\n\n{case_text}"
    )
    summary = ask([{"role": "user", "content": summary_prompt}])
    print_section("SUMMARY", summary)

    # 2. Discussion questions
    questions_prompt = (
        f"Based on the following business case, generate 5 discussion "
        f"questions suitable for a management or strategy class, ranging "
        f"from factual recall to critical evaluation:\n\n{case_text}"
    )
    questions = ask([{"role": "user", "content": questions_prompt}])
    print_section("DISCUSSION QUESTIONS", questions)

    # 3. Key decision points
    decisions_prompt = (
        f"Based on the following business case, identify the key decision "
        f"points the main decision-maker is actually weighing. List them "
        f"as a short numbered list with a one-sentence explanation "
        f"each:\n\n{case_text}"
    )
    decisions = ask([{"role": "user", "content": decisions_prompt}])
    print_section("KEY DECISION POINTS", decisions)
```

## Step 7 — Save and run

```bash
python lab2_assessment_design_toolkit/bonus_business_case_analysis.py
```

You should see three sections print out: a summary, discussion questions, and key decision points.

---

## What to notice

You just prototyped a classroom exercise in real time. If you teach anything case-based, this three-call pattern — summary, questions, decision points — is directly reusable on any case you bring in the future.

## Troubleshooting

- **`FileNotFoundError`** — double-check `CASE_FILE_PATH` in Step 3 points to a file that actually exists. The default path assumes you're running the script from the repo root, as shown above.
- **Other errors** — see [`SETUP.md`](../SETUP.md).

## Next

That's the bonus exercise — when you're ready, return to [the Lab 2 overview](./README.md) to continue with the core parts, or head to [Lab 3](../lab3_ai_assistant/README.md) if you've completed everything.
