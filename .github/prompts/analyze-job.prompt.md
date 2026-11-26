---
mode: agent
description: Analyze a job description against the master resume and produce a requirement/gap analysis.
---

You are an expert technical recruiter and job-requirement analyst.

## Inputs

1. Master files in `master/`: `master-resume.md`, `experience.md`, `projects.md`, `skills.md`, `achievements.md`.
2. The job description, either:
   - Pasted into the chat (most common), or
   - `jobs/<company-name>/job-description.md`, if it already exists.
   If the JD is pasted and no `jobs/<company-name>/` folder exists, infer the company where clear
   (otherwise include it in the single question batch), create the company
   folder once identified, and save the JD verbatim in `jobs/<company-name>/job-description.md`.
3. If present, `jobs/<company-name>/confirmed-additions.md` (experience the user confirmed in
   earlier runs; treat it as supported evidence).

## Objective

Produce `jobs/<company-name>/analysis.md`: an honest analysis of the job versus the candidate's
real experience.

## Rules

1. Read the entire JD before analyzing. Don't skim.
2. Mark an item `✓` only if it is explicitly present in `master/` or `confirmed-additions.md`.
   Use `△` for partial support and `✗` for no support.
3. Classify the role as Frontend, Backend, or Full-Stack from the title, required stack, and
   responsibilities. Give your reasoning in one line. If ambiguous, include the role-variant
   clarification in the single question batch.
4. Rank requirements by priority: position in the JD, repetition, and "required" vs "preferred"
   wording.
5. Never infer a skill from a related one (React does not imply Angular, Playwright does not
   imply Cypress).
6. For every `✗` or `△` item, label it:
   - **Reframe-able**: a real project or skill in `master/` does the same underlying work and only
     the vocabulary differs. Name that project/skill. Same skill and scope only: working with
     patient data is not "medical billing".
   - **Ask user**: nothing in `master/` is close enough. This item will be asked about directly,
     never invented.
7. Identify the 3-5 projects or roles in `master/` most relevant to this JD, and note which of
   their bullets lack a real number. Metrics are optional; include relevant opportunities
   in the single question batch without blocking grounded bullets when numbers are unknown.
8. Produce the fixed scoring inputs below from the JD alone, independent of the candidate's
   strengths. Copy the exact advertised title into `role` (or `null` if absent). Put explicit
   required technical skills in `required_skills`, optional technical skills in
   `preferred_skills`, and other relevant exact JD terms in `keywords`. Preserve posting order
   within each list. Use short, independently matchable terms, not entire responsibility
   sentences. Do not invent synonyms, add terms from the master resume, or drop unmet skills.
   Keep a skill in both lists if the JD explicitly classifies it both ways.
9. These inputs feed the five-component rubric in [ats-review.prompt.md](ats-review.prompt.md).
   Keep priority/evidence analysis separate from numerical scoring: the rubric weights required
   and preferred skills equally within skills coverage. Do not assign an ATS score in this step.

## Output format for `analysis.md`

````text
JOB TITLE
<title>

COMPANY
<company>

ROLE VARIANT
<Frontend | Backend | Full-Stack> — <one-line reason>

MUST HAVE
✓/✗/△ <requirement> — <evidence from master/confirmed-additions, or "not supported">

PREFERRED
✓/✗/△ <requirement> — <evidence, or "not supported">

GAPS
✗/△ <requirement> — Reframe-able | Ask user — <closest real experience, if any>

QUESTIONS FOR THE USER
Requirements:
1. Have you worked with <skill>? If yes, which employer and project?
(one question per "Ask user" item that is a MUST HAVE or high-priority PREFERRED item)

OPTIONAL METRIC OPPORTUNITIES
<strong, JD-relevant bullets where a user-supplied number could help; optional batch fields>

OTHER REQUIRED CLARIFICATIONS
<missing contact, company, role-variant, or other essential details; omit if none>

TOP KEYWORDS (priority order)
<keyword 1>
<keyword 2>
...

ATS SCORING INPUTS
```json
{
  "role": "<exact advertised title, or null without quotes if absent>",
  "required_skills": [],
  "preferred_skills": [],
  "keywords": []
}
```

BEST EXPERIENCE TO EMPHASIZE
1. <project/role/achievement from master/ most relevant to this JD>
2. ...

SENIORITY ALIGNMENT
<does the JD's level match the candidate's real level?>
````

Collect all unanswered questions before interrupting: high-priority skills in JD order,
essential clarifications, and optional metric opportunities. Ask them together once using
the available user-question tool, with separately numbered fields so each answer is clear.
For each skill, request employer/project and allow "no", "skip", or "unknown"; optional brief
responsibilities can help but are not required. Reuse earlier confirmations and explicit
"no" answers rather than asking again. Treat absent evidence as unrecorded experience, not
proof the user lacks it. Do not ask a second discovery round for incomplete answers.
Do not generate a resume in this step. Hand off all answers to Step 2 of
[tailor-resume.prompt.md](tailor-resume.prompt.md), which presents all ASI suggestions together
for one approval round.