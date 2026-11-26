# Resume Format Template (structure reference only)

> Source: "Shahroz Sarfraz SQA Engineer" resume — used ONLY as a layout/structure reference.
> Do NOT reuse any of its content, metrics, or wording. All content must come from `master/` files.

## Layout rules

1. **Header**
   - Full name, centered/bold, large.
   - One-line professional tagline directly under the name (honest role + core strengths).
   - Location (and relocation preference if supported) on its own centered line.
   - One centered, unwrapped plain-text contact line: Email | Phone | LinkedIn | GitHub.
     Use visible email, phone, and profile URLs, not icons or hidden link labels. Omit only
     unavailable profiles; never invent them. Verify it fits the printable width at a readable
     font size, without clipping, tables, or text boxes.

2. **EDUCATION** (section header, bold, small-caps or all-caps, underlined/ruled)
   - Institution name (bold) — right-aligned dates on the same line.
   - Degree/program name — right-aligned CGPA/GPA if available on the same line.

3. **WORK EXPERIENCE** (section header)
   - Put the employer in bold first, then the bold role title with dates on the next line;
     right-align dates in the exported document without tables, text boxes, or manual space padding.
     Use this two-line layout consistently; a location suffix may remain regular weight.
   - Align the designation, employer, and bold **Project: <Project Name>** label at the same
     left edge. Project labels have no hyphen or bullet marker.
   - Indent achievement text 14 pt from that edge, with a round bullet (•) at 4 pt and
     wrapped lines aligned with the achievement text (a hanging indent). Do not pad with spaces.
     Keep each project beneath its actual employer, not in a separate top-level Projects section.
   - Every description beneath a project label, including its first context line, is a bullet.
     Prefer integrating context into the first achievement; separate context bullets count
     toward the role's bullet limit. No plain-text context paragraphs.
   - Bullets are concise (1-2 lines), with real tools, actions, and outcomes; quantify only
     when a supported metric exists. Keep the 5-achievement-bullets-per-role limit for
     targeted resumes; project labels do not count as achievement bullets.

4. **TECHNICAL SKILLS** (section header)
   - One category per paragraph: **Category label (bold):** comma-separated skills/tools.
     Natural wrapping is allowed; do not use tables or shrink text to force a single line.
   - Categories are grouped by purpose (e.g., scripting languages, testing tools, API tools, platform skills, version control, bug tracking) rather than generic "hard/soft skills."

5. **CERTIFICATIONS** (section header)
   - Bullet list, each: certificate name (bold) — issuing platform/organization in parentheses.
   - Include only real credentials. Omit the section if none exist.

## Markdown entry shape

```markdown
## WORK EXPERIENCE

**ILI Digital**
#### Senior Software Engineer / Frontend 2022 - 2023

**Project: BASF Battery Recycling Platform (with BMW)**
- Achievement supported by the master records.
```

Default section order after the name/tagline/contact block is **Education, Work Experience,
Technical Skills, Certifications**. Add a separate personal/academic projects section only
when explicitly requested and supported by real projects.

## Visual/formatting notes

- Clean horizontal rule under each section header.
- Bold used for: name, section headers, role/company/project titles, skill category labels, certificate names.
- Achievement and certification bullets use a consistent round bullet (•), not a hyphen, with
  hanging indent. Markdown `- ` is list syntax only; exported bullets must render as •.
- Dates right-aligned opposite the role/institution; employer above the role for work entries.
- No separate "Summary" section — the one-line tagline under the name serves this purpose, keeping the resume to 1-2 pages.
- Export only one plain ATS-friendly PDF from the source. Do not create a styled resume or
  `-Styled.pdf` companion. No timelines, company dots, or decorative graphics.
- Keep `work_timeline=False` in the shared PDF builder. Verify extracted text against the
  source and check the actual page count. Recommend this PDF for ATS uploads; local
  verification is not an employer ATS guarantee. Leave existing exports unchanged.
- Preserve a single text column. The ATS rubric still treats a missing standalone Summary as absent;
  the tagline is a headline, not a Summary section.

## Required export verification (current and future resumes)

Run these checks against the actual exported files, not just Markdown or a fixture. Record
PASS, FAIL, or NOT VERIFIED in the application review/notes. Do not call an unchecked export
"ATS verified" or promise compatibility with every proprietary ATS.

- Extract the PDF text and compare it with every source heading, contact value, project
  description, bullet, skill, date, and credential. Whitespace may normalize; content must
  not disappear, duplicate, or change order. Text must be selectable and the PDF unencrypted.
- Confirm section order and employer -> designation/date -> project -> bullets associations
  remain readable in extracted text. Standard headings and bold text are acceptable; Education
  first and the omission of Summary are intentional, not parsing failures.
- Verify email | phone | LinkedIn | GitHub remain together on one centered line within the
  printable width, with location separate. Missing profiles are not invented. The shared
  renderer rejects wrapped contact lines before replacing the output file.
- Check no clipping, overlapping text, image-based content, rotated/hidden text, replacement
  characters, control characters, or leftover Markdown/HTML syntax. Keep essential data in
  the document body, not page headers, footers, floating shapes, or tables.
- Verify body/project/skills text is 10-12 pt in a standard font. Contact/date text may be
  9-10 pt if readable; a smaller bullet glyph alone does not mean the body text is undersized.
  Do not shrink content below readable sizes to satisfy the page cap.
- Confirm round bullets extract as U+2022 (•); project labels remain unbulleted; the first
  description under every project is bulleted. Confirm hanging indents and date alignment
  from the rendered layout or actual PDF coordinates.
- Verify 1-2 pages. Check page breaks for orphaned company/designation/project labels.
  A continued bullet list on the next page is not itself an ATS failure; avoid it where
  practical without deleting content, changing claims, or silently shrinking fonts.
- Confirm only one plain ATS-friendly PDF is generated, with no styled companion, timeline,
  company dots, or decorative graphics. Use this PDF for ATS uploads unless the portal
  requests another format.
- Re-run `python -m unittest discover -s scripts -p test_resume_pdf.py` after renderer/style
  changes, then repeat actual-export checks. Passing fixture tests alone is not evidence
  that a newly tailored resume fits or parses.
