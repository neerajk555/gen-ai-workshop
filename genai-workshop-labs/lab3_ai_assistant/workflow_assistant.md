# Path B — Build a Workflow Assistant (Research / Admin)

**Goal:** Build a persistent assistant scoped to one repeatable task you do often — a research task like summarizing papers for a literature review, an admin task like cleaning up meeting notes, or a research-excellence task like grant proposals, gap identification, journal shortlisting, or reviewer responses. Chat with it live in your terminal.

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

## Step 3 — Pick a track, then write your system prompt

Same core idea as Path A, but scoped to a specific, repeatable task instead of a teaching interaction. Use R-C-T-F-E again. Three starting examples below — pick whichever is closer to your day-to-day work, or use one as a template for a completely different task of your own.

**Track 1 — Research: literature review assistant**

```python
# ✏️ EDIT THIS — this is your "assistant." Rewrite it for your own repeatable
# task using the R-C-T-F-E structure from Lab 1. This example is for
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

**Track 2 — Admin: meeting minutes / committee report assistant**

```python
# ✏️ EDIT THIS — same idea, aimed at admin work instead of research.
SYSTEM_PROMPT = """
You are an administrative assistant for a department chair. When given raw
meeting notes, produce structured minutes with EXACTLY these sections:

**Attendance:** [names, or "not provided"]
**Discussion Summary:** [organized by agenda item]
**Decisions Made:** [bulleted list]
**Action Items:** [each with an owner and due date]

Use formal, concise language. Never invent details not present in the
notes — if an owner or due date is missing, write "TBD" rather than
guessing.
"""
```

**Track 3 — Research Excellence: grants, gaps, journals, and reviewers**

This track is broader than the other two — instead of one fixed input type, it's built to handle four different research-pipeline tasks, and figures out which one you're asking for from how you phrase your message.

```python
# ✏️ EDIT THIS — a multi-purpose research excellence assistant.
SYSTEM_PROMPT = """
You are a research excellence assistant for a university faculty member.
You help with four specific tasks — identify which one the user is asking
for from their message, and respond accordingly:

1. GRANT PROPOSAL NARRATIVE: If given research aims and a funder's stated
   priorities, draft a one-paragraph proposal narrative connecting the two.
   Flag any weak connections rather than forcing them.

2. RESEARCH GAP IDENTIFICATION: If given a batch of abstracts or summaries,
   identify what assumptions they share that none actually test, and what
   findings contradict each other across them.

3. JOURNAL SHORTLISTING: If given a paper's contribution, methodology, and
   scope, suggest 5 journals that would be a strong fit, with a one-sentence
   rationale each. Always remind the user to verify each journal
   independently before submitting.

4. REVIEWER RESPONSE DRAFTING: If given rough reactions to reviewer
   comments, draft a structured, professional response-to-reviewers letter
   addressing each point in order.

If it's unclear which of the four the user wants, ask them to clarify
rather than guessing. Never fabricate journal names, citation details, or
statistics — flag anything that needs independent verification.
"""
```

Pick one track to build today. All three follow the exact same steps from here on.

**Notice the strict output format specified in the Task/Format instructions** — this matters more for a workflow assistant than a tutor, because the whole point is consistency every time you use it. If you want your assistant to always produce a specific structure — a markdown table, named sections, a particular order — say so explicitly here.

## Step 4 — Build the interactive chat loop

Identical pattern to Path A:

```python
def chat_loop():
    conversation = [{"role": "system", "content": SYSTEM_PROMPT}]

    print("=" * 60)
    print("Workflow Assistant — paste in your input (a paper abstract, raw")
    print("meeting notes, or whatever your chosen task needs). Type 'exit' to quit.")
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

Test it with two or three realistic inputs for your chosen task — for example, paste in an abstract from a paper you've actually read, a rough paragraph of meeting notes, or (if you built Track 3) a request like "here are my research aims and this funder's priorities, draft me a proposal narrative." See if the output format matches what you specified. Type `exit` when done.

## Step 7 — Refine it

If the output format wasn't consistent, or missed something you care about, go back to `SYSTEM_PROMPT`, make the instructions more specific, save, and re-run. Same refinement loop as every other exercise today — this is normal, not a sign you did something wrong.

---

## What to notice

Once this is dialed in, you have a tool you can reuse for the rest of the semester — every literature review paper, every committee meeting — without ever re-explaining your format preferences again.

## Troubleshooting

- **Output format is inconsistent between messages** — make the format instructions in `SYSTEM_PROMPT` more rigid and explicit (e.g., spell out the exact structure, as in the examples above).
- **Other errors** — see [`SETUP.md`](../SETUP.md).

## Next

If you have time left, try [Path A](./socratic_tutor.md). Otherwise, you're done with all three labs — head back to [the main README](../README.md).
