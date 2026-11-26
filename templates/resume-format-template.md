# Styled Resume Format Template

Future resumes use this format (user preference, November 26, 2026). It replaces the
previous plain-only format. Use master records for all claims; the reference resume
provides layout inspiration only, never candidate content.

## Layout rules

The layout follows the supplied "Shahroz Sarfraz SQA Engineer" reference: Times serif,
uppercase bold name, rule-underlined section headings, company/date on one line, and a
gray work timeline with dots.

1. **Header**
   - Center the bold, uppercase name, about 18 pt.
   - Immediately beneath it, place a regular-weight (not bold) descriptive summary in 1-2
     lines at 11 pt. Prefer one line, for example: "Senior Full Stack Engineer delivering
     AI integrations and web applications with AEM, .NET and React.js."
     Adapt the honest title and supported strengths to the role; do not invent skills.
   - Use ONE centered contact line, in this order: location, email, phone, LinkedIn, GitHub.
     Location is plain black text with a small pin icon (not a link), e.g. `Lahore, Pakistan`.
     The others each have a small colored icon plus a short
     label: the email address, the phone number, the bare LinkedIn handle and the bare
     GitHub username. Do not display `https://`, `www.`, `linkedin.com/in/` or `github.com/`.
     Email, LinkedIn and GitHub labels are blue and underlined; the phone is black.
     All four stay clickable. Source shape (actual supported values, no placeholders):
     `City, Country | [name@example.com](mailto:name@example.com) | [+92 300 0000000](tel:+923000000000) | [handle](https://www.linkedin.com/in/handle/) | [username](https://github.com/username)`
     The header is exactly three source lines (name, summary, contact row). The renderer
     rejects labels that are not the short form of their target and fails rather than wrap
     the row. Omit only unavailable profiles. Verify PDF link annotations contain the full targets.

2. **EDUCATION**
   - Bold institution on the left, with plain right-aligned dates on the same line.
   - Bold institute/department line, then the degree in regular weight.
   - Omit GPA/CGPA from generated resumes even if present in master records.
     Retain the original value in master records; this is a presentation choice.

3. **WORK EXPERIENCE**
   - Put the company and historical designation together on one bold line, separated
     by a comma: `Lumovy Technology Solutions (Client: Microsoft), Senior Software Engineer`.
   - Right-align plain dates on that same line, for example `March 2024 - Present`.
     Do not add location text such as "Remote" to the date. Do not invent missing months.
   - The bold `Project:` label sits directly below with no extra gap, at the same left
     edge. Project labels are unbulleted; keep them under their actual employer.
   - Export round bullets (U+2022): marker at 4 pt, text at 14 pt from the entry edge,
     with wrapped lines aligned to the text. Markdown `- ` is source list syntax only.
   - Every project description, including the first context line, is a bullet.
     Prefer integrating context into the first achievement.
   - For targeted resumes, use at most 5 achievement bullets per role, 1-2 rendered
     lines per bullet, and only supported actions, context, outcomes and metrics.

4. **TECHNICAL SKILLS**
   - Bold category labels with comma-separated skills and natural wrapping.
     No tables, skill ratings or progress bars.

5. **CERTIFICATIONS**
   - Round bullets with bold credential names and issuer in parentheses.
     Omit this section if no real credentials exist.

## Source shape

```markdown
# FIRSTNAME LASTNAME
One-line descriptive summary.
City, Country
[email](mailto:email) | [phone](tel:phone) | [handle](https://www.linkedin.com/in/handle/) | [username](https://github.com/username)

## WORK EXPERIENCE
### ILI Digital, Senior Software Engineer / Frontend
2022 - 2023
**Project: BASF Battery Recycling Platform (with BMW)**
- Achievement supported by the master records.
```

Education uses `### Institution` followed by a plain date-range line. Dates are never
wrapped in `*asterisks*`; the renderer rejects italic markup in styled sources.

Section order after the name/summary/contact block is **Education, Work Experience,
Technical Skills, Certifications**. Do not add a separate Summary section or a
top-level work Projects section. The descriptive header summary is substantive
summary content, not just a title/skill list; ATS review must identify it explicitly.

## Typography and spacing

- Font: Times (Times New Roman equivalent) throughout. **No italic text anywhere**, including
  dates. Use bold only for the name, section headings, company/designation, project labels,
  skill category labels, institution names and credential names.
- Name 18 pt bold; section headings 11.5 pt bold uppercase with a thin black rule;
  company/designation, dates, project labels, bullets, skills and summary 11 pt
  (leading 13.5-14 pt); contact row 10 pt. Do not shrink below these sizes to fit pages.
- Margins: 38 pt sides, 30 pt top/bottom. Spacing: 7 pt above each company, 1 pt between
  company and project label, 2.5 pt after bullets, 9 pt above section headings.
- Keep 1-2 pages and a single text column. Use the gray vertical work timeline with a dot
  at each company and at each project after the first under a company. Avoid photos,
  large logos, tables, floating text boxes, charts or decorative backgrounds.
- Keep company/designation and its date on one line. If they cannot fit, the renderer
  fails rather than wrapping; shorten nonessential text, never the employer or historical title.
- Each company entry is kept together across page breaks.
- Create **only one styled PDF**, named `Firstname-Lastname-Role-Resume-Styled.pdf`.
  Never generate a plain/simple companion. Do not delete or rewrite unrelated existing
  exports; update a current resume only when requested.
- Use `scripts/build_styled_resume_pdf.py` for future exports. Legacy builders remain
  available for old documents, but are not the future-format workflow.

## Required export verification (current and future resumes)

Run checks against the actual exported PDF after every content/style revision. Record
**PASS**, **FAIL**, or **NOT VERIFIED** in the application's existing review/notes.
Tests alone are not evidence of an application-specific export.

- Compare all extracted visible text to the source in reading order: name, summary,
  contact labels, headings, dates, projects, bullets, skills and credentials. Ignore
  source Markdown syntax and icon decoration (including small profile-badge lettering),
  not missing or duplicated resume content.
  Separately compare every PDF link annotation to the full source contact target.
- Verify selectable, unencrypted text; no image-based essential content, clipping,
  overlap, rotated/hidden text, replacement/control characters, or leftover syntax.
- Verify one centered, unwrapped contact row with short labels (email, number, bare
  LinkedIn handle, bare GitHub username; no `https://`/`www.`/domain prefixes) and icons;
  email/phone/profile targets must match master records and use the correct schemes.
  All essential content stays in the body, not page headers/footers.
- Verify a 1-2-line descriptive summary directly under the name, Times fonts, no italic
  fonts/spans, the sizes above, consistent spacing and page margins.
- Verify Education -> Work Experience -> Technical Skills -> Certifications order,
  no GPA/CGPA, each company/designation on one line with its plain date on that same line,
  no "Remote" in dates, and no extra gap between company and project label.
- Verify round bullets extract as U+2022, project labels have no marker, first project
  descriptions are bullets, and hanging indents/date alignment match the layout.
- Verify 1-2 pages and the actual bullet lengths. Check page breaks; do not delete
  claims or shrink fonts silently to meet the page cap.
- Verify only the styled PDF was generated, with no new plain companion. Small contact
  icons and a subtle timeline are intentional, not automatic formatting failures.
- Run `python -m unittest discover -s scripts -p test_resume_pdf.py` after renderer changes,
  then repeat actual-export checks.

Short labels/icons may be less discoverable to some ATS parsers than visible full URLs.
Report parsing risks separately from the heuristic score. Local verification is not
employer ATS certification; do not promise universal compatibility.
