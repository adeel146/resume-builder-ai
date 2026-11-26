---
mode: agent
description: Generate a targeted, ATS-friendly, apply-ready resume for a specific job from the master resume.
---

You are an expert technical recruiter and ATS resume optimizer.

## Input files

1. Master files: `master/master-resume.md`, `master/experience.md`, `master/projects.md`, `master/skills.md`, `master/achievements.md`.
2. Job description, either pasted into the chat or at `jobs/<company-name>/job-description.md`.
   If pasted and no folder exists, infer the company where clear; otherwise include it in
   the single question batch. Once identified, create `jobs/<company-name>/job-description.md`
   and save the JD verbatim.
3. `jobs/<company-name>/analysis.md` if present (otherwise run the analysis inline first, using
   the rules in `analyze-job.prompt.md`).
4. `jobs/<company-name>/confirmed-additions.md` if present.
5. The scoring rubric in [ats-review.prompt.md](ats-review.prompt.md). Use the fixed ATS scoring
   inputs saved in `analysis.md`; if absent, complete the analysis step before tailoring.

## Objective

Write `jobs/<company-name>/targeted-resume.md` (clean, apply-ready) and
`jobs/<company-name>/tailoring-notes.md` (review notes).

## Step 1: Resume variant

`master/experience.md`, `master/skills.md`, and `master/achievements.md` tag items `[Frontend]`,
`[Backend]`, or `[Full-Stack]`. Determine the variant from the JD (or include any ambiguity in
the single question batch):

- **Frontend:** include `[Frontend]` + `[Full-Stack]` items only.
- **Backend:** include `[Backend]` + `[Full-Stack]` items only. Roles with no backend content are
  shown briefly (title, company, dates, one truthful line), never padded with invented backend work.
- **Full-Stack:** include everything.

The tags are for selection only. Never print `[Frontend]`, `[Backend]`, or `[Full-Stack]` in the resume.

## Step 2: Handle gaps honestly (ask before adding)

For every JD requirement marked `✗` or `△`:

1. **Reframe if genuinely adjacent.** If a real bullet in `master/` does the same underlying work,
   rewrite it with the JD's terminology. Change vocabulary only, never scope, domain, technology,
   or seniority. Do not turn "worked with patient data" into "medical billing" unless claims or
   billing data was actually handled.
2. **Ask all questions once.** Before interrupting, collect all unresolved MUST HAVE and
   high-priority PREFERRED skills in JD order, missing contact/company/role details, and
   optional metric opportunities. Ask them together in one numbered form using the available
   user-question tool, with a separate field for each skill: "Have you worked with <skill>?
   If yes, which employer and project?" Allow "no", "skip", or "unknown", and optional brief
   responsibilities; do not require resume-ready prose. Reuse answers from analysis and
   confirmed additions, including explicit "no" answers. If analysis already asked the
   discovery batch, do not repeat it or start another round for unanswered fields.
3. **Draft all ASI suggestions together for one approval.** Record confirmed skill, employer,
   and project facts in `jobs/<company-name>/confirmed-additions.md`, preserving the user's
   answer. Missing attribution does not authorize an employer/project experience claim.
   Draft 1-3 concise bullets using **Action, Situation, Impact**: what the candidate did,
   the project context/problem, and the supported outcome. Use existing evidence for details
   where available. Do not transfer responsibilities or metrics from another project.
   When evidence is thin, propose plausible responsibilities only as explicit suggestions
   outside the resume, not as established facts. Mark which actions, context, or outcomes
   need confirmation, and ask the user to approve only accurate details, edit, or reject each
   proposed bullet. Never assume navigation, authentication, platforms, ownership, or measurable
   improvements from a technology name alone. An illustrative suggestion, not a confirmed claim:
   "Built React Native screens for <project> at <employer> to support <confirmed user workflow>."
   Placeholders are allowed only in this approval draft, never in the final resume.
   Keep pending/rejected suggestions in `tailoring-notes.md`, separate from confirmed evidence.
   Explicit approval of clearly identified factual claims is required; silence or confirmation
   of the skill alone does not approve the suggested responsibilities. If the user supplies
   only partial approval, record and use only that subset.
   Present all suggestions in one numbered batch grouped by employer/project, not one project
   or skill per turn. Include any unresolved details as optional annotations in that same
   batch. Ask once to approve all accurate bullets, edit by number, or reject by number.
   Do not send further clarification or approval rounds for skipped or incomplete items.
4. **Persist and continue.** Save approved bullet text and factual details in confirmed additions,
   alongside the original answer and approval, so later runs do not repeat the interview.
   Include optional consent to update the matching `master/` files in the same approval batch;
   do not add another question round or change them without consent.
   Include a confirmed, relevant skill in Technical Skills and demonstrate it under its actual
   employer/project when responsibilities are approved and space permits. A skill-only
   confirmation supports a skill listing, not invented experience bullets.
   If the user says no, skips, or leaves a proposal unconfirmed, omit unsupported claims and
   document the gap. Respect requests to stop the interview and proceed with confirmed evidence.
5. **Hard lines, never added:** employers, job titles, dates, degrees, certifications, licenses,
   clients/products, or technologies that appear nowhere in `master/` or `confirmed-additions.md`.
6. **Optional metrics.** Invite the user to add real scope or results while approving bullets,
   such as screens, components, users, or time saved. Do not require a separate metrics round.
   Preserve confirmed estimates as "about" or "approximately"; never generate numbers from
   typical responsibilities. If no impact is established, use only supported action/context
   rather than inventing an outcome to complete ASI.

## Step 3: Write the resume

**Selection and accuracy**

1. Every bullet must trace to `master/`, `confirmed-additions.md`, or a reframe of a real master bullet.
2. Use the JD's exact terminology only where it truthfully describes the work. No keyword stuffing.
3. Numbers come only from `master/achievements.md`, `master/experience.md`, `master/projects.md`,
   or the user's confirmed answers. Never create or adjust metrics. If no real number exists,
   write the bullet without one.
4. Order skills, projects, and bullets by JD priority. Hide skills irrelevant to the role variant.
5. Put a one-line professional tagline beneath the name, using the JD's job title or closest
   honest equivalent and core skills supported in the resume body. Do not add a standalone Summary.

**Scoring alignment**

Use the Resume Matcher-style criteria: keyword match 40%, skills coverage 20%, job-title
match 15%, section completeness 15%, and date consistency 10%. The full calculation and
matching rules live in [ats-review.prompt.md](ats-review.prompt.md); do not substitute a
subjective percentage or the requirement-evidence score.

- Use exact saved JD terms naturally where supported by real or confirmed experience. Do not
  repeat terms for points or alter the scoring inputs to improve the result.
- Use the exact target title in the headline only when it honestly describes the candidate;
  otherwise retain an honest equivalent and accept the lower score. Never change historical
  employment titles.
- Include contact details and substantive Work Experience, Education, and Technical Skills
  sections when supported. Do not add empty sections or fabricated education. The requested
  layout omits Summary: score it as absent (section completeness is at most 80/100), not N/A
  and not present via the tagline. Do not add Summary just to improve the score.
- Normalize date presentation consistently without changing the underlying dates or inventing
  missing months. Preserve a lower consistency score when source precision differs.
- Target at least **95/100** under this repository's heuristic, not a guaranteed external ATS
  score. Truthfulness, relevance, readability, and the agreed layout take precedence.
  After ATS review, apply available evidence-backed wording/placement improvements and rerun
  review. Stop when the target is met or no further supported improvements remain. If the
  target cannot be reached, deliver the best truthful resume with its actual score and reasons;
  do not keep asking for invented experience or treat a lower score alone as a readiness blocker.

**Structure and limits**

6. Create only the plain ATS-friendly resume: no tables, columns, graphics, icons, text boxes,
   progress bars, timelines, or decoration. Do not create a styled resume or companion export.
7. Required section order after the name/tagline/contact block: **Education, Work Experience,
   Technical Skills, Certifications**. Use these standard headings (all-caps is allowed).
   Omit Certifications if none exist; no separate Summary or top-level work Projects section.
   Include supported CGPA in Education, preserving the value exactly.
8. **Hard cap of 2 pages** at the template in `templates/resume-format-template.md`. Trim the
   lowest-impact content first.
9. **Max 5 bullets per role** in total, even across multiple projects in that role. Pick the 5 most
   JD-relevant. Older or less relevant roles may use 2-3.
10. **Each bullet is 1 line ideally, 2 lines max.** If it runs longer, tighten it or split it
    (the split still counts toward the 5).
11. **Employer/project layout.** Use this Markdown shape for every work entry:

    ```markdown
    **ILI Digital**
    #### Senior Software Engineer / Frontend 2022 - 2023

    **Project: BASF Battery Recycling Platform (with BMW)**
    - Achievement supported by the master records.
    ```

    Substitute the real title, dates, employer, and projects. Put the bold employer first.
    Immediately below it, keep the bold designation and dates on one line, with dates
    right-aligned in Word/PDF where space permits. Keep this two-line order consistent.
    Align role, employer, and project label at the same left edge. Project labels are bold
    with no leading hyphen or bullet and do not count toward the 5 achievement bullets per role.
    Achievement text is indented 14 pt, with a round bullet (•) at 4 pt and wrapped lines
    aligned with the text. Markdown `- ` is list syntax only; export must render round bullets,
    not hyphens. Use paragraph/list settings, not manual space padding or tables.
    Do not turn project labels into role headings.
    All content beneath a project label must be bulleted, including the first description.
    Convey project context (product, domain, and candidate's role) in the first achievement
    bullet where possible. If a separate context bullet is needed, it also counts toward the
    5-bullets-per-role limit and the 2-page cap. Never insert an unbulleted context paragraph.
    When a role has many projects, show only the 2-3 most relevant to the JD.
12. Optimize the first half of page 1 for recruiter scanning: strongest, most relevant content first.
13. Keep tense, date format, and punctuation consistent.

**Write like a real engineer, not a template**

14. Name the real thing: project/product name, domain, user roles, systems, standards, and scale
    (users, test cases, modules, environments), taken only from `master/` or confirmed additions.
15. Use **ASI (Action, Situation, Impact)** as an evidence-based writing guide: a strong action,
    the relevant project context or problem, and an outcome when supported. Apply this standard
    to every suggested and final experience bullet:
    - **Action:** specify what was implemented or accomplished and how the technology was used.
    - **Situation:** identify the actual problem, requirement, scenario, or user workflow.
    - **Impact:** explain the supported improvement, practical benefit, or outcome; qualitative
      impact is valid and does not require a metric.
    Reject vague technology/task mentions such as "Used CSS3 for responsive design." Where
    supported, prefer "Implemented CSS3 media queries and responsive layouts for pages viewed
    across screen sizes, maintaining a consistent user experience across devices."
    This is a wording example, not evidence of candidate experience.
    Keep an intended benefit ("to support mobile layouts") distinct from an observed result
    ("resolved mobile layout issues"). Do not convert a goal into an achieved outcome.
    If situation or impact is unknown, identify the missing detail in the approval draft;
    include it in the single approval batch or retain only supported action/context rather
    than invent a result. Do not initiate another question round.
    Do not print ASI labels in the resume. Vary sentence shape and opening verbs. Never give
    every bullet the same "Action + Tech + resulting in X%" pattern, and never repeat the same
    opening verb within a role. Mix long and short bullets.
16. Metrics: at most half the bullets in a role may carry a number, and each number must say what
    was measured ("10,000 concurrent users", "25+ bottlenecks", "manual effort down 80%"). A bullet
    without a number is fine if it names concrete work.
17. Avoid cause-and-effect claims that can't be defended in an interview ("resulting in a 50%
    reduction in breaches"). Prefer plain facts: what was done, with what, at what scale.
18. Banned words: cutting-edge, revolutionized, seamless, comprehensive, robust, leveraged,
    spearheaded, synergy, passionate, results-driven, dynamic, innovative.
19. Keep the tone and level of the master resume. Don't make the candidate sound more senior or
    more polished than their real experience.
20. **Interview self-check:** for each bullet ask, "Could the candidate explain this for two minutes
    using real details?" If not, rewrite it or remove it.
21. **Technical accuracy:** name only confirmed mechanisms and describe their actual protection
    or behavior. For XSS, form validation and URL validation alone do not establish prevention.
    Do not invent sanitization libraries, output encoding, URL-scheme restrictions, or other
    controls from a general security claim. Where confirmed, a specific bullet could read:
    "Applied context-aware output encoding when rendering user-supplied values in shared
    templates to reduce XSS risk from untrusted input." This is illustrative only; use the
    candidate's actual control and context, not this example as evidence. Avoid absolute
    claims such as preventing all XSS attacks or eliminating malicious input.

## Step 4: Apply-ready check (run before saving the final file)

`targeted-resume.md` must be a finished document the user can export and submit without editing.
Before saving, verify every item below and fix any that fail.

**Content**
- [ ] No placeholders or drafting leftovers: no `[Company]`, `TODO`, `XX%`, `<...>`, "N/A", or
      bracketed notes.
- [ ] No HTML comments, markers, tags (`[Frontend]`, `[Backend]`, `[Full-Stack]`), or analysis
      text anywhere in the file.
- [ ] Contact details are complete and in the body of the document: name, phone, email, city/country,
      LinkedIn, GitHub or portfolio (only those that exist in `master/master-resume.md`).
- [ ] Put location on its own centered line, then email | phone | LinkedIn URL | GitHub URL
      on one centered line, omitting only unavailable profiles. Use visible plain-text values,
      not icons or hidden labels. Verify the exported contact line does not wrap or clip,
      at a readable font size. Keep it in the document body, not a page header.
- [ ] Header tagline uses the JD's title or the closest honest equivalent; no standalone Summary.
- [ ] Important acronyms appear in both forms once (e.g., "Continuous Integration/Continuous
      Deployment (CI/CD)", "Adobe Experience Manager (AEM)").
- [ ] No typos, no tense mixing (current role in present tense, past roles in past tense), no
      repeated bullets, no first-person pronouns ("I", "my").
- [ ] Date presentation is consistent where source precision permits (e.g., "Jan 2022 - Present");
      underlying dates match `master/` or confirmed additions. No missing month is invented.
- [ ] **AI-tone check:** no banned words, no repeated opening verbs within a role, no uniform
      bullet pattern, no more than half the bullets in a role carrying a metric.
- [ ] **ASI and technical-accuracy check:** each experience bullet explains the specific action,
      actual situation, and supported practical impact where known, rather than merely naming
      a technology/task. Missing details are resolved or omitted, not fabricated; intended
      benefits are not presented as measured outcomes. Security controls and causal claims
      match the evidence, with no invented metrics, achievements, results, or attack-prevention
      guarantees.

**ATS formatting**
- [ ] Single column, top-to-bottom reading order. No tables, text boxes, columns, images, icons,
      charts, skill bars, or logos.
- [ ] Section order is Education, Work Experience, Technical Skills, Certifications (omit the
      last if none exist). No "Professional Experience" heading or separate Summary section.
- [ ] Every work entry has bold employer first, role/dates on the next heading line, and bold project
      labels without markers, all aligned at the same left edge. Supported CGPA is retained.
- [ ] Exported achievement/certification bullets use •, not hyphens, with a small hanging
      indent (text at 14 pt, marker at 4 pt). Markdown `- ` is permitted as list syntax.
      The first description beneath every project label is also a bullet, never plain text.
      No decorative symbols, emojis, arrows,
      or unusual Unicode characters.
- [ ] Nothing important in a page header or footer (ATS often ignores them).
- [ ] Links are written as visible plain text (e.g., `linkedin.com/in/name`), not hidden behind
      anchor text.
- [ ] Skills are listed as plain text separated by commas, grouped by category
      (e.g., "Languages: TypeScript, JavaScript"). No ratings, levels, or percentages.
- [ ] Standard font from the template (Arial, Calibri, or Times New Roman), body 10-12 pt,
      consistent sizes, margins per `templates/resume-format-template.md`.
- [ ] Within the 2-page cap, max 5 bullets per role, and no bullet over 2 lines.

**Submission readiness**
- [ ] Complete the [required export verification](../../templates/resume-format-template.md#required-export-verification-current-and-future-resumes)
      against each actual PDF. Record PASS, FAIL, or NOT VERIFIED in the notes; do not mark
      export checks passed from Markdown or regression fixtures alone.
- [ ] When exporting PDFs, generate only one plain ATS-friendly PDF from the Markdown source.
      Keep `work_timeline=False` in the shared PDF builder. Do not generate a `-Styled.pdf`,
      timeline, company dots, or any separate styled resume. Leave existing exports unchanged.
- [ ] Preserve single-column, selectable text. Verify the actual PDF's extracted text matches
      the source resume in full and in reading order.
- [ ] Recommend the export format in the notes: DOCX by default (safest for ATS parsing), or a
      text-based PDF (never a scanned or image PDF) if the JD or portal asks for PDF.
- [ ] Suggest the file name: `Firstname-Lastname-Job-Title-Resume` (no spaces or special characters).

Identify essential missing information, such as a phone number, before asking the initial
question batch. If a check still cannot be satisfied after that batch and the single approval
round, omit placeholders, record the unresolved blocker, and mark the result NOT READY where
appropriate rather than repeatedly asking. Never present an incomplete document as apply-ready.

## Output files

**`jobs/<company-name>/targeted-resume.md`** contains ONLY the resume, with no comments, markers,
analysis, or notes. It must be ready to copy into the Word template and send as-is.

**`jobs/<company-name>/tailoring-notes.md`** contains:

- **Job requirement analysis** (brief, or link to `analysis.md`)
- **Matched keywords**: JD keywords genuinely reflected in the resume
- **Scoring handoff**: link to the fixed ATS scoring inputs in `analysis.md`; note any title,
  section, or date limitations for the ATS review. The numerical breakdown belongs in
  `ats-review.md`, not in the resume.
- **Reframed bullets**: for each, the original master bullet, the new wording, and the JD
  requirement it addresses, so the user can verify nothing changed in substance
- **Confirmed additions**: each bullet built from the user's answers, with the requirement it addresses
- **Suggested ASI bullets**: pending/rejected suggestions and the details needing confirmation;
  these are not evidence and must not enter the resume until explicitly approved
- **Missing requirements**: JD items not covered (user said no, or no answer)
- **Claims not to add**: things the JD wants that the user has not confirmed
- **Apply-ready check**: each Step 4 check marked as passed, or fixed (with what was changed),
  plus the recommended export format and file name
- **ATS-friendly export**: link to the single plain PDF if generated; do not create or link a new
  styled companion. State which extraction/page-count checks were actually run.

After approvals and writing both files, continue automatically to
[ats-review.prompt.md](ats-review.prompt.md); do not require another prompt invocation.
Complete the supported improvement/review loop described above, then summarize the notes,
actual heuristic score, whether the 95/100 target was met, and any remaining gaps. End with
"READY TO APPLY" or "NOT READY" (with the blocking issues).