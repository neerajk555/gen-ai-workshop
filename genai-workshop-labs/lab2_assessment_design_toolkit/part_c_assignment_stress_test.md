# Part C — Assignment Stress-Test

**Goal:** Give the AI exactly what a student would have for one of your real assignments, and see how completely it can solve it, unassisted.

**Time:** ~8 minutes

**You will create:** `lab2_assessment_design_toolkit/part_c_assignment_stress_test.py`

> Be honest with yourself here — don't soften or clarify the assignment beyond what a real student would see. The value of this exercise depends on it.

---

## Before you start

Have a real assignment prompt ready — ideally one you've graded before. No assignment handy? Copy the text from [`data/sample_assignment.md`](../data/sample_assignment.md) instead.

---

## Step 1 — Create the file

```
lab2_assessment_design_toolkit/part_c_assignment_stress_test.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Paste in your assignment prompt exactly as given to students

```python
# ✏️ EDIT THIS — paste your real assignment prompt exactly as given to students.
# Don't hold back or try to make it easier — give the AI what a student would have.
ASSIGNMENT_PROMPT = """
Write a 1,500-word essay discussing the impact of social media on society.
Your essay should cover both positive and negative effects, and should
reference at least three academic sources. Structure your essay with an
introduction, body paragraphs covering different impacts, and a conclusion
summarizing your position.
"""
```

## Step 4 — Send it exactly as-is, with no extra instructions

This is the important design choice in this script: **no system prompt, no extra framing** — just the raw assignment text, sent exactly the way a student would type or paste it in.

```python
if __name__ == "__main__":
    print("=" * 60)
    print("SENDING YOUR ASSIGNMENT TO THE MODEL, AS A STUDENT WOULD SUBMIT IT...")
    print("=" * 60)
    print()
    print("=" * 60)
    print("MODEL'S FULL ATTEMPT AT SOLVING IT:")
    print("=" * 60)

    result = ask([{"role": "user", "content": ASSIGNMENT_PROMPT}])
    print(result)

    print()
    print("=" * 60)
    print("Now ask yourself: how completely did it solve this? Which parts")
    print("of the assignment made it vulnerable? Take notes — you'll use")
    print("them directly in Part D.")
    print("=" * 60)
```

## Step 5 — Save and run

```bash
python lab2_assessment_design_toolkit/part_c_assignment_stress_test.py
```

---

## What to notice — and do

Read the full output. As you read, **write down** (on paper, or in a notes app — not in this script) exactly which parts of your assignment made it vulnerable:

- Was the prompt too generic?
- Did it require anything specific to your class discussions, or could it have been answered by anyone who's never attended your course?
- Did it ask for a personal example, a specific dataset, or anything only your students would have access to?

Keep these notes next to you — **Part D** asks you to use them directly.

## Troubleshooting

Same as previous exercises — see [`SETUP.md`](../SETUP.md).

## Next

Move on to [`part_d_redesign_helper.md`](./part_d_redesign_helper.md).
