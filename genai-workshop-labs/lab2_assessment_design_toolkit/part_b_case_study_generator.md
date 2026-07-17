# Part B — Case Study & Scenario Generator

**Goal:** Generate an original case study or branching scenario grounded in your own discipline — useful both as richer classroom material and as a naturally more AI-resistant assessment, since it isn't a generic topic every AI model has seen a thousand times.

**Time:** ~10 minutes

**You will create:** `lab2_assessment_design_toolkit/part_b_case_study_generator.py`

---

## Before you start

Decide which discipline angle you want to generate for. If you'd like a starting reference for your field, check the `data/` folder — there are short sample briefs for Business, Law, Media & Mass Communication, Engineering, Education, Computer Science, Dentistry, and Design. You don't need to open one; they're just there if you want inspiration for how much detail to include.

---

## Step 1 — Create the file

```
lab2_assessment_design_toolkit/part_b_case_study_generator.py
```

## Step 2 — Import what you need

```python
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from azure_client import ask
```

## Step 3 — Describe your discipline and the issue you want the case built around

```python
# ✏️ EDIT THIS — swap in your own discipline and topic
DISCIPLINE = "Business (Management)"
COURSE_LEVEL = "Third-year undergraduate"
TOPIC_OR_ISSUE = "a mid-sized company deciding whether to introduce a paid loyalty tier"
```

## Step 4 — Generate an original case study

```python
def build_case_prompt():
    return (
        f"You are an experienced case-study writer for {DISCIPLINE} education. "
        f"Write an original, realistic case study (300-400 words) for a "
        f"{COURSE_LEVEL} course, centered on: {TOPIC_OR_ISSUE}. Give the "
        f"organization or characters fictional names. End with 3 discussion "
        f"questions a student would need to actually read and think about "
        f"the case to answer well — avoid questions answerable from general "
        f"knowledge alone."
    )
```

## Step 5 — Generate a branching "what would you do" scenario

This is a different format from the case study — instead of one linear narrative, it's a decision-point activity, well suited to role-play or in-class discussion.

```python
def build_scenario_prompt():
    return (
        f"Create a branching 'what would you do' scenario for {DISCIPLINE} "
        f"students at the {COURSE_LEVEL} level, related to: {TOPIC_OR_ISSUE}. "
        f"Structure it as: a short setup paragraph, then a decision point "
        f"with 3 options (A/B/C), then for EACH option, a 2-3 sentence "
        f"consequence. This should be usable directly in a classroom "
        f"role-play or small-group discussion activity."
    )
```

## Step 6 — Run both and print the results

```python
def print_section(title, content):
    print("=" * 60)
    print(title)
    print("=" * 60)
    print(content)
    print()


if __name__ == "__main__":
    case_study = ask([{"role": "user", "content": build_case_prompt()}])
    print_section("ORIGINAL CASE STUDY", case_study)

    scenario = ask([{"role": "user", "content": build_scenario_prompt()}])
    print_section("BRANCHING SCENARIO", scenario)
```

## Step 7 — Save and run

```bash
python lab2_assessment_design_toolkit/part_b_case_study_generator.py
```

---

## What to notice

Compare this to Lab 1's discussion-question exercise: there, you generated questions about an *existing* topic. Here, you're generating the entire scenario from scratch, scoped tightly to your discipline and even a specific decision your students are learning to reason about. That specificity is exactly what makes both the case study and the redesigned assignments in Part D harder for a generic AI tool to solve on a student's behalf — there's no public version of this exact case sitting in any model's training data.

If the output feels too generic, that's a signal to add more specific constraints — a particular industry, a particular regulatory environment, a particular real-world event from the last year — the same iteration skill from Lab 1.

## Troubleshooting

Same as previous exercises — see [`SETUP.md`](../SETUP.md).

## Next

Move on to [`part_c_assignment_stress_test.md`](./part_c_assignment_stress_test.md).
