# Part D — Redesign Your Assessment

**Goal:** Use your Part C notes to redesign your assignment using one of four AI-resistance strategies.

**Time:** ~7 minutes

**You will create:** `lab2_assessment_design_toolkit/part_d_redesign_helper.py`

---

## Before you start

Complete Part C first — you'll need both your assignment prompt and your notes on what made it vulnerable.

---

## Step 1 — Create the file

```
lab2_assessment_design_toolkit/part_d_redesign_helper.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Bring in your assignment and your Part C notes

```python
# ✏️ EDIT THIS — reuse your assignment from Part C
ASSIGNMENT_PROMPT = """
Write a 1,500-word essay discussing the impact of social media on society.
Your essay should cover both positive and negative effects, and should
reference at least three academic sources. Structure your essay with an
introduction, body paragraphs covering different impacts, and a conclusion
summarizing your position.
"""

# ✏️ EDIT THIS — what did you notice in Part C that made it vulnerable?
VULNERABILITY_NOTES = (
    "The prompt is completely generic and requires no engagement with "
    "anything specific to my class — any AI tool can produce a competent "
    "essay on this exact topic without reading any of our course material."
)
```

Replace `VULNERABILITY_NOTES` with your own honest notes from Part C — the more specific, the better the redesign suggestion will be.

## Step 4 — Choose one redesign strategy

Add this dictionary, which maps four strategy names to a description the AI will use:

```python
# ✏️ EDIT THIS — choose one of: "process_based", "in_class", "personalized", "oral_defense"
STRATEGY = "personalized"

STRATEGY_DESCRIPTIONS = {
    "process_based": (
        "Process-based grading: redesign this so grading is based on drafts, "
        "outlines, and revision history, not just the final submitted product."
    ),
    "in_class": (
        "In-class components: redesign this so a meaningful portion of the "
        "work must happen live, in the classroom, without a laptop or AI access."
    ),
    "personalized": (
        "Personalized prompts: redesign this so the question is tied tightly "
        "to something only this specific class has access to — a particular "
        "in-class discussion, a unique dataset, or a case built specifically "
        "for this course rather than a generic public topic."
    ),
    "oral_defense": (
        "Oral defense: redesign this so students must give a short verbal "
        "walkthrough defending and explaining their own submitted work."
    ),
}
```

Set `STRATEGY` to whichever of the four best fits your assignment and discipline. You don't need to try all four in one pass — you can always come back and change it later.

## Step 5 — Build the redesign request

```python
if __name__ == "__main__":
    if STRATEGY not in STRATEGY_DESCRIPTIONS:
        raise ValueError(
            f"STRATEGY must be one of {list(STRATEGY_DESCRIPTIONS.keys())}, "
            f"got '{STRATEGY}'"
        )

    strategy_instruction = STRATEGY_DESCRIPTIONS[STRATEGY]

    prompt = f"""You are an expert in academic assessment design.

Here is my current assignment:
---
{ASSIGNMENT_PROMPT}
---

Here's what I noticed makes it vulnerable to being fully solved by AI:
---
{VULNERABILITY_NOTES}
---

Please redesign this assignment using this specific strategy:
{strategy_instruction}

Give me:
1. The revised assignment prompt, written out in full, ready to hand to students
2. A short explanation (2-3 sentences) of why this version is more resistant to being fully AI-solved
"""

    print("=" * 60)
    print(f"STRATEGY: {STRATEGY}")
    print("=" * 60)
    print()
    print("=" * 60)
    print("REDESIGNED ASSIGNMENT:")
    print("=" * 60)

    result = ask([{"role": "user", "content": prompt}])
    print(result)
```

**Notice the `if STRATEGY not in STRATEGY_DESCRIPTIONS` check** — this is a small safety check that gives you a clear error message if you typo the strategy name, instead of a confusing crash somewhere else.

## Step 6 — Save and run

```bash
python lab2_assessment_design_toolkit/part_d_redesign_helper.py
```

---

## What to notice

Read the redesigned assignment critically — don't accept it as final. Edit it further to fit your actual course, tone, and grading capacity. The AI's version is a strong first draft, not a finished product.

## Troubleshooting

Same as previous exercises — see [`SETUP.md`](../SETUP.md).

## Lab 2 complete

Move on to [`../lab3_ai_assistant/README.md`](../lab3_ai_assistant/README.md) for the final lab of the day.
