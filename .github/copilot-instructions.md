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

Future resume format (November 26, 2026): create ONLY one styled PDF, never a plain/simple
companion. Put a descriptive, supported 1-2-line work summary immediately below the name;
prefer one line. Then ONE centered contact line: location first (plain text, pin icon), then clickable email/phone/LinkedIn/GitHub short labels
with small icons. Use actual mailto:, tel:, and https:// targets and verify PDF annotations.
Use Education, Work Experience, Technical Skills, Certifications in order; omit unsupported
Certifications. No separate Summary section. Put company and designation on one bold line
separated by a comma with the plain date right-aligned on that same line (no "Remote"), and
unbulleted bold Project: labels directly beneath with no extra gap.
Omit GPA/CGPA from generated resumes but preserve it in master evidence.
Style follows the Shahroz reference: Times fonts, uppercase bold name, regular-weight summary,
NO italics anywhere, 11 pt body, black section rules and a gray work timeline. Contact labels
are short (email address, number, bare LinkedIn handle, bare GitHub username; no https://,
www. or domain prefixes) with icons, and remain clickable.
Keep a single text column and 1-2 pages.
Round bullets use text at 14 pt and marker at 4 pt, with wrapped lines aligned to text.
Follow the
[format template](../templates/resume-format-template.md) and
[Word guidelines](../templates/word-template-guidelines.md). The ATS review must identify the
descriptive header summary explicitly; a title/skill list alone is not substantive Summary.

Every description under a project label, including the first context line, must be a bullet.
Prefer folding context into the first achievement; separate context bullets count toward the
role's bullet limit. Never generate an unbulleted project-description paragraph.

Use `scripts/build_styled_resume_pdf.py` for future exports; subtle work timeline/company dots
are allowed. Leave existing exports unchanged unless the user requests a current resume update.

Before handing off any future export, run the
[required export verification](../templates/resume-format-template.md#required-export-verification-current-and-future-resumes)
against the actual PDFs. Record checks in the application's existing review/notes and distinguish
PASS, FAIL, and NOT VERIFIED. Recheck after every content, styling, or renderer change. Do not
equate fixture tests, the heuristic score, or local PDF verification with employer ATS
certification. Short labels/icons may reduce contact discoverability in some ATS parsers;
report this risk honestly rather than generate an unwanted plain companion.
