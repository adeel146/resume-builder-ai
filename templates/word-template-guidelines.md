# Word Template Guidelines (styled-only)

Use one Word template following the [format template](resume-format-template.md).
These rules replace the old plain-only layout for future resumes.

```text
[NAME IN CAPS, centered, bold, 18 pt]
[Concise descriptive work summary, centered, regular, 1-2 lines, 11 pt]
[pin icon + City, Country] | [email icon + email address] | [phone icon + number] | [LinkedIn icon + handle] | [GitHub icon + username]   (one centered line)

EDUCATION
------------------------------------------------
[Institution, bold]                            [Dates]
[Institute/department, bold]
[Degree/program; no GPA/CGPA]

WORK EXPERIENCE
------------------------------------------------
[Company, Designation, bold, one line]         [Dates]
Project: [Project Name, bold, no marker]
* [Round-bullet achievement, hanging indent]

TECHNICAL SKILLS
------------------------------------------------
[Category, bold]: [Skills]

CERTIFICATIONS (only when supported)
------------------------------------------------
* [Credential, bold] ([Issuer])
```

## Formatting

- Keep one column and 1-2 pages. Use Times New Roman throughout with **no italics**:
  name 18 pt; headings 11.5 pt; everything else 11 pt; contact row 10 pt.
  Margins about 0.5 inch; 7 pt above companies, 1 pt between company and project label,
  2.5 pt after bullets, 9 pt above section headings.
- Company and designation belong on one bold line separated by a comma, with plain
  right-aligned dates on the same line (right tab stop, not spaces or tables). Do not
  add "Remote" or other location text to the date.
  Keep each company entry together across page breaks.
- Keep project labels at the same left edge, without a marker. Every project description
  is a round bullet, including its first context line. Set marker at 4 pt and text at
  14 pt from the entry edge; wrap to the text indent.
- Place a substantive short summary immediately below the name, not a separate
  Summary section. Use only supported technologies and an honest title.
- Contact labels are short: email address, phone number, bare LinkedIn handle and bare
  GitHub username, never `https://`, `www.` or domain prefixes. Add colored icons and
  hyperlink email, LinkedIn and GitHub (blue, underlined) plus the phone via Insert Link
  with `mailto:`, `tel:` and full `https://` targets. Verify they survive PDF export.
- Omit CGPA/GPA in the final document; retain the value in the master evidence.
- Use clean black section rules and a gray vertical work timeline with dots at companies
  and later projects. Avoid tables, columns, charts, floating text boxes and photos.

## Process

1. Copy the final content from `jobs/<company>/targeted-resume.md`.
2. Apply this layout without changing approved wording, dates or claims.
3. Export **only one styled PDF**, with a `-Styled.pdf` suffix. Do not create a simple/plain
   companion. Leave existing exports alone unless a current resume update was requested.
4. Alternatively, use `scripts/build_styled_resume_pdf.py` with the final Markdown source.
5. Complete the [required export verification](resume-format-template.md#required-export-verification-current-and-future-resumes)
   against the actual PDF, including contact link annotations, text extraction and page count.
   Record untested checks as NOT VERIFIED; icons/short links can affect employer ATS parsing.
