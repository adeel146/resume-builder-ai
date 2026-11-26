# Word Template Guidelines (ATS-safe layout)

Keep ONE Word template, e.g. `[YourName]_Resume_Template.docx`, following this layout:

```
[YOUR NAME]
[Honest role | Core strengths]

[City, Country]
[Email] | [Phone] | [LinkedIn URL] | [GitHub URL]

EDUCATION
------------------------------------------------
[Institution]                                  [Dates]
[Degree/program]                               [CGPA if available]

WORK EXPERIENCE
------------------------------------------------

[Company in bold]
[Job Title in bold]                            [Start - End]

Project: [Project Name] (bold label, no marker)
• ...
• ...
• ...

TECHNICAL SKILLS
------------------------------------------------
[Category]: [Skills]

CERTIFICATIONS
------------------------------------------------
- [Credential] ([Issuer])
```

## Do

- Single column
- One centered line for email, phone, LinkedIn, and GitHub, in that order; location separately.
  Keep visible contact text readable and verify it does not wrap or clip in the export
- Section order: Education, Work Experience, Technical Skills, Certifications
- No standalone Summary section; keep the one-line professional tagline beneath the name
- Bold employer first, bold designation and dates on the next line, then bold project labels
- Align role, employer, and project labels at the same left edge; no marker before Project
- Round bullets (•), never hyphens: achievement text indented 14 pt, bullet at 4 pt, with
  wrapped lines aligned to the text. Use paragraph/list settings, not literal space padding
- Bullet every project description, including the first context line; only the bold project
  label is unbulleted. Prefer context within the first achievement rather than a separate line
- Use a right-aligned tab stop for dates in Word, not repeated spaces or a table
- Preserve CGPA exactly when present in the master records (currently 2.8/4)
- Omit Certifications if no credentials exist; no empty sections
- Normal body text, simple bullets
- Consistent date formatting
- Standard, widely-supported fonts (e.g. Calibri, Arial, Georgia)
- Clear visual hierarchy (bold company/title, plain bullets)
- Export to PDF from Word for final submission
- Keep to 1–2 pages

## Don't

- Two-column layouts
- Skill bars / progress graphics
- Logos, icons, photos
- Text boxes or floating elements
- Complex tables
- Infographics, timelines, company dots, or decorative graphics
- Critical info (name, contact) placed only in a header/footer that some ATS parsers skip

## Process

1. Copy the finalized content from `jobs/<company>/targeted-resume.md`.
2. Paste into the Word template above, preserving section order.
3. Adjust spacing/line breaks only — don't change the wording without re-running the ATS review.
4. Export to PDF, save as `output/<company>-resume.pdf`.
5. Create only this plain ATS-friendly export; do not create a styled resume or `-Styled.pdf`
   companion. When using the shared PDF renderer, keep `work_timeline=False`.
6. Verify the PDF's extracted text against the source and check its page count. Use this PDF
   for ATS submissions; local verification is not an employer ATS guarantee. Leave existing
   exports unchanged.
7. Complete the [required export verification](resume-format-template.md#required-export-verification-current-and-future-resumes)
   on the actual documents after every revision; record untested checks as NOT VERIFIED.
