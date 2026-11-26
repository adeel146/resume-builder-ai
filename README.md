# Resume AI System

A reusable, version-controlled system for tailoring your resume to specific job descriptions using **VS Code + GitHub Copilot** as the intelligence layer, with **Microsoft Word** as the final formatting layer.

## Philosophy

- Your **Master Resume** (`master/`) is the single source of truth. Never invent new employers, job titles, dates, degrees, or certifications.
- For every job application, create a dedicated folder under `jobs/<company-name>/` containing the job description, Copilot's analysis, the targeted resume draft, and an ATS review.
- Aim for **95/100 under the repository's ATS alignment heuristic**, while prioritizing truthful requirement coverage, exact relevant terminology, and strong achievement bullets. Report the actual result; no employer ATS score is guaranteed.
- When a job description requires something `master/` doesn't directly show, Copilot may reframe genuine adjacent experience without changing its scope, or ask you to confirm real experience before adding it. Reframes and confirmed additions go in separate notes, never as tags or comments in the submitted resume.

## Folder structure

```
resume-builder/
├── master/                 # Source of truth — your complete career history
│   ├── master-resume.md
│   ├── experience.md
│   ├── projects.md
│   ├── skills.md
│   └── achievements.md
├── jobs/                   # One subfolder per application
│   └── <company-name>/
│       ├── job-description.md
│       ├── analysis.md
│       ├── targeted-resume.md
│       └── ats-review.md
├── output/                 # Final exported resumes (PDF/DOCX) per application
├── templates/
│   └── word-template-guidelines.md
└── .github/
    └── prompts/
        ├── analyze-job.prompt.md
        ├── tailor-resume.prompt.md
        └── ats-review.prompt.md
```

## Workflow

1. **Fill in `master/`** with your real, complete career history (summary, skills, experience, projects, achievements, education).
2. **New application**: paste the full job description directly into VS Code Copilot Chat — no need to create a file first. (If you prefer, you can still create `jobs/<company-name>/job-description.md` and paste it there yourself.)
3. In VS Code Copilot Chat, run the **analyze-job** prompt against the JD. If no `jobs/<company-name>/` folder exists yet, Copilot creates it and saves the pasted JD to `job-description.md` before generating `jobs/<company-name>/analysis.md`.
4. Continue with the **tailor-resume** prompt (references `master/` + the JD). Copilot asks **all questions once**, in one numbered form covering unrecorded high-priority skills, missing essential details, and optional metrics. Each skill has a separate field: "Have you worked with React Native? If yes, which employer and project?" You can answer briefly, say no, or skip; you do not need to write resume bullets. Copilot then presents **all ASI (Action, Situation, Impact) suggestions together**, grouped by employer/project, for **one approval round**: approve all accurate bullets, edit by number, or reject by number. Only confirmed facts and approved responsibilities/results enter `confirmed-additions.md` and the resume; pending suggestions stay in `tailoring-notes.md`. Numbers are optional and never invented. Incomplete answers do not trigger repeated questions: unresolved claims are omitted and any essential missing details are reported as blockers.
5. After approval, Copilot generates a clean `jobs/<company-name>/targeted-resume.md` and automatically continues to **ats-review**, producing `jobs/<company-name>/ats-review.md` with the weighted score, separate evidence coverage, and claim/readiness checks. It improves supported wording and placement and recalculates until reaching 95/100 or exhausting truthful improvements. It reports the actual score and remaining gaps either way. You can also run **ats-review** independently.
6. Paste the final targeted content into your Word template (`templates/word-template-guidelines.md` has the layout rules), export to PDF, and save it in `output/`.

## Resume layout

Center the name, tagline, and contact block. Keep location on a separate line; put email,
phone, LinkedIn URL, and GitHub URL together on one centered line, separated by `|`, with
visible text rather than icons. Verify the contact line fits without wrapping or clipping.

After the name, one-line tagline, and contact details, use **Education, Work Experience,
Technical Skills, Certifications** in that order. Keep CGPA when supported by the master
records. Work entries put the bold employer first, the bold designation and dates on the next
line, and bold `Project:` labels beneath it. Align all three at the same left edge, with no
marker before project labels. Export achievement/certification bullets as • (not hyphens),
with a small hanging indent: text at 14 pt and marker at 4 pt from that edge. Markdown `- `
is list syntax only. Follow the
[format template](templates/resume-format-template.md) and
[Word guidelines](templates/word-template-guidelines.md).

Every description below a project label, including the first context line, must be a bullet.
Only the project label itself remains unbulleted. Future resumes should integrate context into
the first achievement where possible; separate context bullets count toward the role's limit.

There is no standalone Summary section in this layout. Under the unchanged ATS rubric this
means section completeness is at most 80/100 (a 3-point reduction in the overall score when
all five components are scorable). This intentional layout choice is not a readiness blocker.
Existing application drafts and exported PDFs are not reformatted automatically.

### ATS-friendly PDF exports

For future resumes, export only one plain ATS-friendly PDF from the Markdown source.
Do not create a styled resume or a `-Styled.pdf` companion. Leave existing exports unchanged.

Keep `work_timeline=False` in the shared builder in `scripts/build_deel_resume_pdf.py`.
Use a single-column layout without timelines, company dots, or decorative graphics.
Verify extracted text against the source and check the actual page count. This PDF is
recommended for ATS uploads, but local verification does not guarantee every employer ATS
will parse it identically.

Every current/future export must pass the
[required export verification](templates/resume-format-template.md#required-export-verification-current-and-future-resumes)
before its formatting checks are reported as passed. This checks actual extracted content,
reading order, contact-line fit, bullets, legibility, page count, and absence of decoration.
The renderer blocks a wrapped contact line without replacing an existing PDF. Fixture tests
supplement, but never replace, checking the final application-specific files.

## ATS scoring

The prompts adopt Resume Matcher's five-component scoring criteria:

| Component | Weight |
|---|---:|
| Keyword match | 40% |
| Skills coverage | 20% |
| Job-title match | 15% |
| Section completeness | 15% |
| Date consistency | 10% |

Analysis saves the exact target title and fixed required/preferred/general keyword lists.
Review shows matched terms, counts, section/date evidence, and weighted arithmetic. Unscorable
title/date components are excluded and the remaining weights normalized; empty keyword/skill
lists score zero. Truthful requirement coverage is reported separately.

See [the ATS review prompt](.github/prompts/ats-review.prompt.md) for the full rubric.
This is a prompt-applied **heuristic**, not an integration with Resume Matcher's Python engine,
an employer ATS score, or a hiring probability. It does not guarantee exported PDF parsing.
The optimization target is 95/100, not a mandatory readiness threshold. If confirmed evidence
or the agreed layout prevents reaching it, report the actual score and reasons. Never change
the rubric, stuff keywords, or fabricate experience to close the gap. Unsupported claims
remain blockers regardless of score.
Existing application reviews are not recalculated until you rerun the prompts.

## Rules Copilot must always follow (baked into the prompt files)

- Never invent new employers, job titles, dates, degrees, or certifications.
- Build every bullet from real technologies, projects, and responsibilities in `master/` or your recorded confirmed additions. Reframing may change vocabulary, never scope, domain, technology, or seniority.
- Analyze the job description thoroughly before writing anything.
- Use exact JD terminology only when it truthfully matches real experience — no keyword stuffing.
- Keep the resume ATS-friendly: single column, standard headings, no tables/graphics/icons/text boxes.
- Keep the final resume to 1–2 pages.
- Keep the submitted resume free of comments and markers; document each reframe and confirmed addition in the tailoring notes.
- Ask about unsupported requirements; omit them if unconfirmed rather than inventing claims to improve the score.
- Ask for all skills' employer/project details and other essential clarifications in one batch,
  then present all suggested ASI bullets together for one explicit approval round.
  A project name alone does not establish responsibilities or impact. Keep unapproved suggestions
  out of confirmed evidence and the submitted resume; record approved additions for future runs.
- Apply **ASI (Action, Situation, Impact)** to every suggested and final experience bullet:
  explain what was implemented, the actual problem or requirement, and the supported practical
  benefit. Describe how the technology was used and why it mattered, not just its name.
  Qualitative outcomes are valid; never invent metrics, achievements, or results. Distinguish
  intended benefits from observed improvements, and flag missing context for confirmation.
  Keep technical claims precise: validation alone must not be presented as XSS prevention,
  and security mechanisms must match the confirmed implementation.

## General-purpose role resumes

Three reusable variants are available without a company-specific job description:

| Focus | Editable source | Existing styled PDF (legacy) |
|---|---|---|
| Frontend: React.js, Next.js, TypeScript, accessibility, testing | [Markdown](output/universal-frontend/resume.md) | [Frontend PDF](output/universal-frontend/Muhammad-Adeel-Senior-Frontend-Engineer-Resume-Styled.pdf) |
| Backend: C#, ASP.NET Core, APIs, SQL, cloud services | [Markdown](output/universal-backend/resume.md) | [Backend PDF](output/universal-backend/Muhammad-Adeel-Senior-Backend-Engineer-Resume-Styled.pdf) |
| Full stack: React.js/Next.js and C#/.NET application delivery | [Markdown](output/universal-full-stack/resume.md) | [Full-stack PDF](output/universal-full-stack/Muhammad-Adeel-Senior-Full-Stack-Engineer-Resume-Styled.pdf) |

The linked styled PDFs are existing legacy exports, not the format for future resumes.
Future exports must follow the ATS-friendly-only policy above. These are broad starting points for the documented stacks, not universal matches
for every frontend, backend, or full-stack position. Unsupported technologies were not added,
and historical employment titles were preserved, including frontend titles in the backend
variant. For a particular posting, use the normal analysis, tailoring, and ATS-review workflow.
There is no job-specific keyword, title-match, or requirement-coverage score without a JD.

The existing `scripts/build_universal_resumes_pdf.py` generates legacy styled exports;
do not use it unchanged for future resumes. Use the shared builder with
`work_timeline=False` to produce only the ATS-friendly PDF.

### Export review (November 20, 2026)

- **PASS:** All three styled PDFs contain two pages of selectable,
  unencrypted text, with no image-based content.
- **PASS:** Extracted text exactly matches the source content after whitespace normalization,
  including every heading, bullet, contact value, date, skill and credential in reading order.
- **PASS:** Location is separate; all contact values share one centered line. Text-coordinate
  and font-width checks place text inside page margins, with right-aligned employment dates.
- **PASS:** Body, project and skills text is 11 pt; contact/date text is 9.5 pt. Bullets extract
  as U+2022 with the prescribed hanging indent; project descriptions begin with bullets.
  Every bullet occupies at most two lines, with at most five achievement bullets per role.
- **PASS:** Employer, role and project associations remain in order, with no orphaned labels.
  The backend resume continues ILI Digital at a new project on page two; the frontend and
  full-stack versions start ILI Digital on page two.
- **PASS:** No leftover Markdown, selection tags, replacement/control characters, hidden or
  rotated text were detected.
- **PASS:** All 15 existing PDF renderer regression tests pass.
- **NOT VERIFIED:** Independent visual inspection of rasterized pages, exhaustive glyph-level
  overlap checks, and parsing by any employer's proprietary ATS. These checks are not ATS
  certification.

Content follows the role-selection rules in the tailoring prompts and uses only master
records, with no newly invented metrics. The master inventory includes user-approved
estimates as well as originally verified measurements; exporting these resumes does not
independently validate those figures. Education follows the detailed master resume
(BS in Information Technology, Sep 2017 - Jul 2021, CGPA 2.8/4), rather than the conflicting
abbreviated entry in the achievements inventory. Missing employment months remain unspecified;
the requested no-Summary layout is retained.

### Full-stack education correction (November 26, 2026)

Changed the education start date from Sep 2018 to Sep 2017 in the master record and
the full-stack source, then regenerated the full-stack plain PDF and styled companion.
Other existing resume exports were not regenerated.

- **PASS:** Both actual PDFs contain the corrected Sep 2017 - Jul 2021 range and
  preserve CGPA 2.8/4. Extracted text matches every source heading, contact value,
  project, bullet, skill, date and credential in reading order.
- **PASS:** Both files contain two pages of selectable, unencrypted text with identical
  extracted text, text positions and page counts.
- **PASS:** Location is separate; the visible contact values remain together on one
  centered, unwrapped line. Text stays within page margins in standard fonts.
- **PASS:** Section order, employer/designation associations, unbulleted project labels
  and bulleted first project descriptions are preserved. Round bullets extract as
  U+2022, with markers at 4 pt and achievement text at 14 pt from the entry edge;
  dates remain right-aligned.
- **PASS:** No images, rotated text, replacement/control characters or leftover
  Markdown/HTML syntax were detected. The plain copy has no company dots; the
  styled companion retains its work timeline without moving text.
- **NOT VERIFIED:** Independent visual inspection, exhaustive overlap and continuation-line
  checks, hidden-text analysis, and employer ATS parsing. These local checks do not
  certify compatibility with a proprietary ATS. Use the plain PDF for ATS uploads.
