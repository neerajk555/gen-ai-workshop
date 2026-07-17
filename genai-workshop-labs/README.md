# Gen AI for Faculty — Hands-On Lab Guides

Welcome! This repository contains all three hands-on labs for the **Gen AI for Faculty** workshop at the American University in the Emirates. Everything here is designed to be followed step-by-step, even if you've never written Python before.

## Before you do anything else

👉 **Read [`SETUP.md`](./SETUP.md) first.** It walks you through getting your environment ready. You only need to do this once, at the start of the day.

## A note on the model

This workshop runs on **GPT-5.4**, a "reasoning" model — it thinks through a request before answering, which can make responses take a little longer than you might expect from a typical chat tool. That's normal, not a bug. If a script seems to hang for more than 15–20 seconds with no output, that's usually still fine; see the Troubleshooting sections if it goes well beyond that.

## What's in this repository

| Folder | Lab | What you'll do |
|---|---|---|
| [`lab1_prompt_engineering/`](./lab1_prompt_engineering/) | Lab 1 — Prompt Engineering for Course Prep | Generate a lecture outline, iterate a prompt, write discussion questions, critique your own assignment |
| [`lab2_assessment_design_toolkit/`](./lab2_assessment_design_toolkit/) | Lab 2 — Assessment Design Toolkit | Build rubrics, quizzes, and original case studies with AI, then stress-test and redesign an assignment to resist AI misuse |
| [`lab3_ai_assistant/`](./lab3_ai_assistant/) | Lab 3 — Build a Reusable AI Assistant | Build a Socratic tutor, or a workflow assistant for research, admin, or research-excellence tasks (grants, gaps, journals, reviewer responses) |
| [`data/`](./data/) | — | Sample material for 8 disciplines (Business, Law, Media, Engineering, Education, CS, Dentistry, Design), plus generic samples — use these if you didn't bring your own material. See [`data/README.md`](./data/README.md) for the full index. |
| [`azure_client.py`](./azure_client.py) | — | Shared helper that connects every exercise to Azure OpenAI (this workshop uses **GPT-5.4**). You won't need to edit this file. |

## How each lab works

**You will write the code yourself.** This repository does not contain finished exercise scripts. Instead, each lab folder has a `README.md` that lists its exercises, and each exercise has its own detailed `.md` guide with:

- The **goal** of the exercise
- **Numbered steps**, each with the exact code to add next and an explanation of what it does
- A **"What to notice"** section connecting the exercise back to the workshop's theory blocks
- **Troubleshooting** tips specific to that exercise

You'll create a real `.py` file for each exercise, type (or copy, if you prefer) the code shown in the guide, save, and run it from the terminal. This is deliberately slower than being handed a working script — typing the code yourself builds a much better working understanding of what each part does, which is the entire point of the hands-on format.

Open each lab's `README.md` first — it lists the exercises in order and links to each guide.

## Getting help during the workshop

If a script gives you an error, check the **Troubleshooting** section at the bottom of `SETUP.md` first — it covers the most common issues. If that doesn't resolve it, just raise your hand — the facilitator will come to you.

## A note on your data

Everything you type into these scripts is sent to AUE's own Azure OpenAI deployment, not to a public consumer AI tool. That said, please avoid pasting in real student names, grades, or other sensitive personal data during the workshop — use placeholder names if your assignment examples include student work.
