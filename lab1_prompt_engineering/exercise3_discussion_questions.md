# Exercise 3 — Discussion Questions at Different Bloom's Taxonomy Levels

**Goal:** Learn the "Examples" part of R-C-T-F-E by seeing, directly, how giving the model a sample of your desired format changes the quality of its output.

**Time:** ~8 minutes

**You will create:** `lab1_prompt_engineering/exercise3_discussion_questions.py`

---

## Step 1 — Create the file

```
lab1_prompt_engineering/exercise3_discussion_questions.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Set your topic

```python
# ✏️ EDIT THIS
COURSE_TOPIC = "Supply and demand in a microeconomics course"
```

## Step 4 — Add an example (the "E" in R-C-T-F-E)

This is the part of the exercise that matters most. An **example** shows the model exactly the format and difficulty level you want — for a *different* topic, so it generalizes the pattern rather than copying content.

```python
# This is the "Examples" (the E in R-C-T-F-E) — a sample of the format we want.
# Try commenting this whole block out later to see the difference in output quality.
EXAMPLE = """
Here is an example of the format and style I want, for a DIFFERENT topic (inflation):
- Recall: "What is the definition of inflation?"
- Analysis: "Why might inflation rise even when wages are also rising?"
- Evaluation: "Is a small amount of inflation good or bad for an economy? Defend your answer."
"""
```

## Step 5 — Build the full prompt

```python
PROMPT = f"""You are an experienced university instructor writing discussion questions.

Generate 6 discussion questions about the topic: "{COURSE_TOPIC}"

Organize them into three levels of Bloom's Taxonomy, two questions per level:
- Recall (testing basic factual knowledge)
- Analysis (testing ability to break down and examine relationships)
- Evaluation (testing ability to judge, defend a position, or critique)

{EXAMPLE}

Format your response with clear headers for each level.
"""
```

## Step 6 — Send it and print the result

```python
if __name__ == "__main__":
    print("=" * 60)
    print("MODEL RESPONSE:")
    print("=" * 60)
    result = ask([{"role": "user", "content": PROMPT}])
    print(result)
```

## Step 7 — Save and run

```bash
python lab1_prompt_engineering/exercise3_discussion_questions.py
```

## Step 8 — Now try it *without* the example

Go back to your `EXAMPLE` variable and comment out its contents (or set it to an empty string: `EXAMPLE = ""`). Save, and run the script again:

```bash
python lab1_prompt_engineering/exercise3_discussion_questions.py
```

Compare this output to your first run.

---

## What to notice

Most people find the version *with* the example produces more consistently leveled, appropriately-difficult questions, while the version *without* it can be hit-or-miss on how well it actually distinguishes Recall from Analysis from Evaluation. This is why few-shot prompting (prompting with examples) is often described as the single highest-leverage thing you can add to a prompt.

## Troubleshooting

Same as previous exercises — see [`SETUP.md`](../SETUP.md) if you hit a connection error.

## Next

Move on to [`exercise4_assignment_critique.md`](./exercise4_assignment_critique.md).
