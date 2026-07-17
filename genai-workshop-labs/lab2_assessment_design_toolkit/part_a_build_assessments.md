# Part A — Build Better Assessments

**Goal:** Use AI as a constructive tool for building assessments — generating a rubric, a quiz, and checking an existing exam's Bloom's Taxonomy balance — before we get into stress-testing and redesign later in this lab.

**Time:** ~15 minutes

**You will create:** `lab2_assessment_design_toolkit/part_a_build_assessments.py`

> This is the positive counterpart to the rest of this lab. Parts C and D are about defending assignments against AI misuse — this part is about using AI to make your assessments better in the first place. Good assessment design and AI-resistant design turn out to be closely related.

---

## Before you start

Have ready: a set of learning objectives or a topic you'd want to quiz students on, and (optionally) an existing exam or question set you could paste in for the Bloom's check. No exam handy? Skip that part of the exercise, or use a few questions from [`data/sample_syllabus_topic.md`](../data/sample_syllabus_topic.md) as a stand-in.

---

## Step 1 — Create the file

```
lab2_assessment_design_toolkit/part_a_build_assessments.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Describe your course and assessment target

```python
# ✏️ EDIT THIS
COURSE_TOPIC = "Supply and demand in a microeconomics course"
COURSE_LEVEL = "Second-year undergraduate"
ASSIGNMENT_TYPE = "a 1,500-word argumentative essay"
```

## Step 4 — Generate a rubric

```python
def build_rubric_prompt():
    return (
        f"You are an assessment design specialist. Generate a 4-criterion "
        f"grading rubric for {ASSIGNMENT_TYPE}, for a {COURSE_LEVEL} course "
        f"on '{COURSE_TOPIC}'. Format as a table with columns: Criterion, "
        f"Excellent (A), Satisfactory (B/C), Needs Improvement (D/F)."
    )
```

## Step 5 — Generate a quiz with an answer key

```python
def build_quiz_prompt():
    return (
        f"Generate 5 quiz questions on '{COURSE_TOPIC}' for a {COURSE_LEVEL} "
        f"course, mixing multiple-choice and short-answer. Include an answer "
        f"key at the end, clearly separated from the questions."
    )
```

## Step 6 — Check an existing exam's Bloom's Taxonomy balance

This one needs your own material — paste in a few real questions from an exam or quiz you've used before.

```python
# ✏️ EDIT THIS — paste 4-6 real questions from an exam or quiz you've used
EXISTING_QUESTIONS = """
1. Define market equilibrium.
2. What happens to equilibrium price if supply decreases while demand stays constant?
3. List the two laws that determine supply and demand.
4. Explain why a price ceiling below equilibrium tends to create a shortage.
"""

def build_blooms_check_prompt():
    return (
        f"Classify each of the following exam questions by Bloom's Taxonomy "
        f"level (Recall, Understand, Apply, Analyze, Evaluate, Create). Then "
        f"tell me honestly: is this question set too recall-heavy, and if "
        f"so, suggest one replacement question at a higher level.\n\n"
        f"{EXISTING_QUESTIONS}"
    )
```

## Step 7 — Run all three and print the results

```python
def print_section(title, content):
    print("=" * 60)
    print(title)
    print("=" * 60)
    print(content)
    print()


if __name__ == "__main__":
    rubric = ask([{"role": "user", "content": build_rubric_prompt()}])
    print_section("RUBRIC", rubric)

    quiz = ask([{"role": "user", "content": build_quiz_prompt()}])
    print_section("QUIZ + ANSWER KEY", quiz)

    blooms = ask([{"role": "user", "content": build_blooms_check_prompt()}])
    print_section("BLOOM'S TAXONOMY CHECK", blooms)
```

## Step 8 — Save and run

```bash
python lab2_assessment_design_toolkit/part_a_build_assessments.py
```

---

## What to notice

Most exam question sets skew more recall-heavy than instructors expect until they actually run this check — that's normal, and the point of the exercise is to surface it, not to judge your existing exam. Notice too that all three outputs here are first drafts, not finished products — you're still the one who decides if the rubric criteria match what you actually care about, or if the quiz questions are pitched at the right difficulty.

## Troubleshooting

Same as previous exercises — see [`SETUP.md`](../SETUP.md) if you hit a connection error.

## Next

Move on to [`part_b_case_study_generator.md`](./part_b_case_study_generator.md).
