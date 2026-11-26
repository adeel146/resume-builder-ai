# Resume tailoring

When I share a job description, review the resume and supporting files in
[master](../master/) and create a tailored resume by following these prompts in order:

1. [Analyze the job](prompts/analyze-job.prompt.md).
2. [Tailor the resume](prompts/tailor-resume.prompt.md).
3. [Review ATS alignment](prompts/ats-review.prompt.md).

Use the master files as the source of truth and follow the prompts for all details.

Collect all necessary questions once in a single numbered form, with a separate field per
skill: "Have you worked with <skill>? If yes, which employer and project?" Include missing
contact/role details and optional metrics in that same batch; do not require resume-ready prose.
Reuse previous answers. Then present all suggested ASI (Action, Situation, Impact) bullets
together in one approval batch, grouped by employer/project. Accept "approve all", edits by
bullet number, or rejections. Do not send per-skill questions or repeated approval rounds.
If answers are incomplete, use only supported facts and omit unresolved claims; explain any
mandatory missing information in the final notes rather than repeatedly interrupting.
Clearly distinguish proposed details
from known facts; never treat a skill/employer/project confirmation as approval of inferred
responsibilities or results. Only approved factual claims enter confirmed additions and the
resume. Metrics are optional and must be supported. After approval, continue tailoring and
ATS review without requiring the user to invoke each prompt again.

Apply ASI to every suggested and final experience bullet: state the specific action or
implementation, the situation/problem/requirement addressed, and the supported practical
benefit or outcome. Explain how a technology was used and why it mattered; reject vague
technology lists or task-only bullets. Do not invent metrics, achievements, results, or
causal claims to complete the structure. If context or impact is missing, flag it for
confirmation in the single suggestions batch rather than assert it. Keep intended purpose
distinct from observed results.
Security wording must name the actual confirmed control: form/URL validation alone does
not establish XSS prevention, and unspecified sanitization must not become an invented
implementation or a guarantee against attacks.

Use the Resume Matcher-style ATS rubric defined in
[Review ATS alignment](prompts/ats-review.prompt.md): keyword match 40%, skills coverage 20%,
job-title match 15%, section completeness 15%, and date consistency 10%. Save fixed JD scoring
inputs during analysis and show the arithmetic during review. Label the result a heuristic,
keep truthful requirement coverage separate, and target at least 95/100 where supported.
Report the actual score, not a promised minimum. If below target, improve supported wording
and placement, recalculate, then explain any remaining gaps. Never invent claims, change the
rubric or fixed inputs for points, or sacrifice the agreed layout to reach the target.

Resume layout: after the name/tagline/contact block, use Education, Work Experience, Technical
Skills, Certifications in that order (omit Certifications if none exist). No standalone
Summary. Put the bold employer first, then role and dates on a single `####` heading line, and
bold `Project:` labels beneath it, without markers. Align designation, employer, and project
labels at the same left edge. Export round bullets (•), not hyphens, with achievement text
indented 14 pt and the marker at 4 pt; wrap continuation lines to the text indent. Markdown
`- ` remains list syntax only. Preserve supported CGPA. Follow the
[format template](../templates/resume-format-template.md) and
[Word guidelines](../templates/word-template-guidelines.md). The ATS rubric must score the
omitted Summary as absent, not count the tagline as Summary or waive its weight.

Top contact block: location on its own centered line, then email | phone | LinkedIn URL |
GitHub URL on one centered, unwrapped line using visible plain text, no icons. Omit only
unavailable profiles. Verify readable text, no clipping, and correct PDF extraction.

Every description under a project label, including the first context line, must be a bullet.
Prefer folding context into the first achievement; separate context bullets count toward the
role's bullet limit. Never generate an unbulleted project-description paragraph.

For future resumes, create ONLY the plain ATS-friendly version (user instruction, November 20,
2026). Do not create a styled resume or a `-Styled.pdf` companion. Keep `work_timeline=False`
in the shared PDF builder, with no timeline, company dots, or decorative graphics. Keep text
single-column and selectable; verify extraction and page count. Leave existing exports unchanged.

Before handing off any future export, run the
[required export verification](../templates/resume-format-template.md#required-export-verification-current-and-future-resumes)
against the actual PDFs. Record checks in the application's existing review/notes and distinguish
PASS, FAIL, and NOT VERIFIED. Recheck after every content, styling, or renderer change. Do not
equate fixture tests, the heuristic score, or local PDF verification with employer ATS
certification. Do not change the agreed section order or add Summary solely for scoring.
