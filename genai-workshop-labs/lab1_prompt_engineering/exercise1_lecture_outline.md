# Exercise 1 — Generate a Lecture Outline

**Goal:** Practice the R-C-T-F-E prompting framework by writing a script that generates a lecture outline from your own course material.

**Time:** ~10 minutes

**You will create:** `lab1_prompt_engineering/exercise1_lecture_outline.py`

---

## Before you start

Make sure you've completed [`SETUP.md`](../SETUP.md) and successfully run `check_connection.py`. If that hasn't printed `✅ Connected!` yet, stop and fix that first — nothing below will work without it.

Have ready: a course topic, your students' level, and a few learning objectives. If you didn't bring your own, open [`data/sample_syllabus_topic.md`](../data/sample_syllabus_topic.md) and use that instead.

---

## Step 1 — Create the file

In VS Code, inside the `lab1_prompt_engineering/` folder, create a new file named exactly:

```
exercise1_lecture_outline.py
```

## Step 2 — Import what you need

At the top of the file, type:

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

**What this does:** `azure_client.py` lives in the repo's root folder and contains the `ask()` function that actually talks to Azure OpenAI — you don't need to write that part yourself. The `sys.path.insert(...)` line just tells Python where to find it, regardless of which folder you run the script from.

## Step 3 — Describe your course

Below your imports, add three variables describing what you're teaching. This is the **Context** part of R-C-T-F-E.

```python
# ✏️ EDIT THIS — replace with your own course details
COURSE_TOPIC = "Supply and demand in a microeconomics course"
STUDENT_LEVEL = "Second-year undergraduate, has completed one prior economics course"
LEARNING_OBJECTIVES = """
1. Explain the law of demand and the law of supply in plain language
2. Read and interpret a basic supply-and-demand graph
3. Identify market equilibrium and explain how it's reached
4. Predict the effect of a shift in supply or demand on equilibrium price and quantity
"""
```

Replace the placeholder text with your own topic, level, and 3–4 learning objectives. Keep the triple-quote (`"""`) formatting for `LEARNING_OBJECTIVES` — it lets you write multiple lines.

## Step 4 — Build the prompt using R-C-T-F-E

This is the core of the exercise. Add this function:

```python
def build_prompt():
    """This function demonstrates the R-C-T-F-E prompt structure."""
    role = "You are an experienced curriculum designer and university lecturer."
    context = f"You are helping a professor prepare a lecture for the following audience: {STUDENT_LEVEL}."
    task = (
        f"Generate a 10-minute lecture outline on the topic: '{COURSE_TOPIC}'. "
        f"The lecture should address these learning objectives:\n{LEARNING_OBJECTIVES}"
    )
    format_instructions = (
        "Format your response as a bulleted outline with clear section headers. "
        "Keep it concise — this is a 10-minute lecture, not a full class."
    )

    # R-C-T-F-E combined into one prompt
    full_prompt = f"{role}\n\n{context}\n\n{task}\n\n{format_instructions}"
    return full_prompt
```

**Map this to what you learned in the theory block:**

| Variable | R-C-T-F-E element |
|---|---|
| `role` | **R**ole |
| `context` | **C**ontext |
| `task` | **T**ask |
| `format_instructions` | **F**ormat |
| *(not used yet — you'll add Examples in Exercise 3)* | **E**xamples |

## Step 5 — Send the prompt and print the result

Add this at the bottom of the file:

```python
if __name__ == "__main__":
    prompt = build_prompt()
    print("=" * 60)
    print("PROMPT SENT TO THE MODEL:")
    print("=" * 60)
    print(prompt)
    print()
    print("=" * 60)
    print("MODEL RESPONSE:")
    print("=" * 60)

    result = ask([{"role": "user", "content": prompt}])
    print(result)
```

## Step 6 — Save and run it

Save the file (`Ctrl+S` / `Cmd+S`), then in your terminal:

```bash
python lab1_prompt_engineering/exercise1_lecture_outline.py
```

You should see your full prompt printed first, followed by the AI's generated lecture outline.

---

## What to notice

Read back through the prompt that got printed — that's exactly what R-C-T-F-E looks like assembled into plain text. Notice how each piece (role, context, task, format) is a distinct sentence or two, not one long run-on request.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'azure_client'`** — check that you saved the file inside `lab1_prompt_engineering/`, not the repo root, and that the `sys.path.insert(...)` line from Step 2 is exactly as shown.
- **`EnvironmentError: Missing required environment variable(s)`** — see the Troubleshooting section in [`SETUP.md`](../SETUP.md).
- **Output looks generic / not specific to your course** — check that you actually replaced the placeholder text in Step 3 and saved the file before running.

## Next

Move on to [`exercise2_iterate_prompt.md`](./exercise2_iterate_prompt.md).
