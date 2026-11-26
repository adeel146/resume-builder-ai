"""Regression checks for the shared renderer and reference-style headings."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pypdf import PdfReader
from reportlab.platypus import PageBreak, Paragraph

from build_deel_resume_pdf import ContactLinks, EntryHeading, LimitedParagraph, STYLES, build, make_story
from build_frontend_resume_pdf import FRONTEND_STYLES
from build_styled_resume_pdf import STYLED_STYLES, build_styled


class ResumePdfTests(unittest.TestCase):
    styled_source = (
        "# CANDIDATE\n"
        "Senior Full Stack Engineer delivering AI integrations with AEM, .NET and React.js.\n"
        "Lahore, Pakistan | [candidate@example.com](mailto:candidate@example.com) | [+92 307 4377962](tel:+923074377962) | "
        "[candidate](https://www.linkedin.com/in/candidate/) | [candidate-dev](https://github.com/candidate-dev)\n"
        "## EDUCATION\n### University\nSep 2017 - Jul 2021\nBS Information Technology\n"
        "## WORK EXPERIENCE\n### Example Company, Senior Software Engineer\n"
        "March 2024 - Present\n"
        "**Project: Example**\n- Built React applications and .NET APIs.\n"
        "**Project: Second**\n- Built dashboards.\n"
        "## TECHNICAL SKILLS\n**Web:** React.js, .NET, AEM\n"
    )

    def test_styled_export_has_one_combined_heading_and_four_clickable_contacts(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            output = Path(directory) / "resume-Styled.pdf"
            source.write_text(self.styled_source, encoding="utf-8")
            build_styled(source, output)
            self.assertEqual(sorted(path.name for path in Path(directory).glob("*.pdf")), [output.name])
            pdf = PdfReader(output)
            self.assertFalse(pdf.is_encrypted)
            self.assertEqual(len(pdf.pages), 1)
            page = pdf.pages[0]
            text = page.extract_text()
            self.assertIn("Example Company, Senior Software Engineer", text)
            self.assertIn("Senior Full Stack Engineer delivering AI integrations", text)
            self.assertIn("Sep 2017 - Jul 2021", text)
            self.assertNotIn("CGPA", text)
            self.assertNotIn("mailto:", text)
            self.assertNotIn("https://", text)
            self.assertNotIn("Remote", text)
            targets = [annotation.get_object()["/A"]["/URI"] for annotation in page["/Annots"]]
            self.assertEqual(targets, [
                "mailto:candidate@example.com", "tel:+923074377962",
                "https://www.linkedin.com/in/candidate/", "https://github.com/candidate-dev",
            ])
            rects = [annotation.get_object()["/Rect"] for annotation in page["/Annots"]]
            self.assertEqual(len({float(rect[1]) for rect in rects}), 1)
            self.assertTrue(all(44 <= rect[0] < rect[2] <= 568 for rect in rects))
            fonts = {
                font.get_object()["/BaseFont"]
                for font in page["/Resources"]["/Font"].values()
            }
            self.assertFalse(any("Italic" in name or "Oblique" in name for name in fonts))
            runs = []

            def visit(value, cm, tm, font, size):
                if value.strip():
                    x = tm[4]*cm[0]+tm[5]*cm[2]+cm[4]
                    y = tm[4]*cm[1]+tm[5]*cm[3]+cm[5]
                    runs.append((value.strip(), x, y, size))

            page.extract_text(visitor_text=visit)
            contacts = [
                run for run in runs
                if run[0] in (
                    "Lahore, Pakistan", "candidate@example.com", "+92 307 4377962",
                    "candidate", "candidate-dev",
                )
            ]
            self.assertEqual(len(contacts), 5)
            self.assertEqual(contacts[0][0], "Lahore, Pakistan")
            self.assertAlmostEqual((contacts[0][1] - 14 + float(rects[-1][2])) / 2, 306, places=2)
            self.assertEqual(len({run[2] for run in contacts}), 1)
            heading = next(run for run in runs if run[0] == "Example Company, Senior Software Engineer")
            date = next(run for run in runs if run[0] == "March 2024 - Present")
            self.assertEqual(heading[2], date[2])
            self.assertGreater(date[1], 400)
            self.assertEqual(heading[3], 11)
            self.assertEqual(date[3], 11)

    def test_styled_story_preserves_summary_company_project_and_bullet_associations(self):
        story = make_story(self.styled_source, styles=STYLED_STYLES, align_entry_dates=True, styled_resume=True)
        summary = next(item for item in story if isinstance(item, LimitedParagraph) and item.max_lines == 2)
        summary.wrap(524, 720)
        heading = next(item for item in story if getattr(item, "is_company_heading", False))
        heading.wrap(524, 720)
        self.assertTrue(heading.getKeepWithNext())
        self.assertFalse(heading.stacked)
        self.assertEqual(len(heading.heading.blPara.lines), 1)
        contact = next(item for item in story if isinstance(item, ContactLinks))
        self.assertEqual([kind for kind, _, _ in contact.links], ["location", "mailto", "tel", "linkedin", "github"])
        project = next(item for item in story if isinstance(item, Paragraph) and item.getPlainText() == "Project: Example")
        second = next(item for item in story if isinstance(item, Paragraph) and item.getPlainText() == "Project: Second")
        bullet = story[story.index(project) + 1]
        self.assertIsNone(project.bulletText)
        self.assertFalse(project.is_timeline_dot)
        self.assertTrue(second.is_timeline_dot)
        self.assertEqual(bullet.bulletText, "\u2022")
        self.assertEqual(bullet.style.leftIndent, 14)
        self.assertEqual(bullet.style.fontSize, 11)
        for style in STYLED_STYLES.values():
            self.assertNotIn("Oblique", style.fontName)
            self.assertNotIn("Italic", style.fontName)

    def test_styled_rejects_gpa_long_headings_and_long_summary_without_overwriting(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            output = Path(directory) / "resume-Styled.pdf"
            source.write_text(self.styled_source, encoding="utf-8")
            build_styled(source, output)
            previous = output.read_bytes()
            cases = (
                (self.styled_source.replace("BS Information Technology", "BS Information Technology | CGPA: 2.8/4"), "Omit GPA/CGPA"),
                (self.styled_source.replace("Example Company, Senior Software Engineer", "Very Long Company " * 20 + ", Engineer"), "Company/designation heading"),
                (self.styled_source.replace("Senior Full Stack Engineer delivering AI integrations with AEM, .NET and React.js.", "Descriptive summary " * 30), "Header summary"),
                (self.styled_source.replace("[candidate@example.com]", "[" + "label " * 30 + "]"), "short form"),
                (self.styled_source.replace("Built dashboards.", "Built *dashboards*."), "Italic markup"),
            )
            for content, error in cases:
                with self.subTest(error=error):
                    source.write_text(content, encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, error):
                        build_styled(source, output)
                    self.assertEqual(output.read_bytes(), previous)

    def test_styled_requires_filename_and_structured_header(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            source.write_text(self.styled_source, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "ending in '-Styled.pdf'"):
                build_styled(source, Path(directory) / "resume.pdf")
            source.write_text("# Candidate\n## EDUCATION\nBSc", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Styled header requires"):
                build_styled(source, Path(directory) / "resume-Styled.pdf")
            source.write_text("", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "nonempty '# Name'"):
                build_styled(source, Path(directory) / "resume-Styled.pdf")

    def test_styled_rejects_legacy_work_headings_and_invalid_dates(self):
        for content in (
            self.styled_source.replace("### Example Company, Senior Software Engineer", "#### Engineer 2024 - Present"),
            self.styled_source.replace("### Example Company, Senior Software Engineer", "### Engineer"),
            self.styled_source.replace("March 2024 - Present", "Invalid dates"),
            self.styled_source.replace("March 2024 - Present", "March 2024 - Present | Remote"),
            self.styled_source.replace("March 2024 - Present", "*March 2024 - Present*"),
        ):
            with self.subTest(content=content), self.assertRaises(ValueError):
                make_story(content, styles=STYLED_STYLES, styled_resume=True)

    def test_styled_keeps_a_work_entry_together_across_page_break(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            output = Path(directory) / "resume-Styled.pdf"
            content = self.styled_source.replace(
                "## WORK EXPERIENCE",
                "Extra education detail.\n" * 40 + "## WORK EXPERIENCE",
            ).replace(
                "- Built React applications and .NET APIs.",
                "- Built React applications and .NET APIs.\n" * 5,
            )
            source.write_text(content, encoding="utf-8")
            build_styled(source, output)
            pages = PdfReader(output).pages
            self.assertEqual(len(pages), 2)
            self.assertNotIn("Example Company", pages[0].extract_text())
            self.assertIn("Example Company, Senior Software Engineer", pages[1].extract_text())
            self.assertEqual(pages[1].extract_text().count("Built React applications"), 5)

    def test_styled_contact_targets_are_valid_unique_and_ordered(self):
        valid = "[candidate@example.com](mailto:candidate@example.com) | [+92 307 4377962](tel:+923074377962)"
        self.assertEqual(len(ContactLinks(valid, STYLED_STYLES["contact"]).links), 2)
        full = (
            valid + " | [candidate](https://www.linkedin.com/in/candidate/)"
            " | [candidate-dev](https://github.com/candidate-dev)"
        )
        self.assertEqual(len(ContactLinks(full, STYLED_STYLES["contact"]).links), 4)
        located = ContactLinks("Lahore, Pakistan | " + full, STYLED_STYLES["contact"])
        self.assertEqual([link[0] for link in located.links][:2], ["location", "mailto"])
        for invalid in (
            "Lahore | " + full,
            "Lahore, Pakistan | Karachi, Pakistan | " + full,
            full + " | Lahore, Pakistan",
            "Lahore, Pakistan | " + full.replace(valid + " | ", ""),
            valid + " | [x](javascript:alert)",
            valid + " | [candidate](https://example.com/in/candidate)",
            valid + " | [candidate](https://www.linkedin.com/in/other/)",
            valid + " | [www.linkedin.com/in/candidate](https://www.linkedin.com/in/candidate/)",
            valid + " | [candidate](https://www.linkedin.com/company/candidate/)",
            valid + " | [github.com/candidate-dev](https://github.com/candidate-dev)",
            valid + " | [candidate-dev](https://github.com/candidate-dev/repo)",
            valid + " | [github](https://github.com)",
            valid + " | [another@example.com](mailto:another@example.com)",
            valid.replace("+92 307 4377962", "+92 000 0000000"),
            valid.replace("tel:+923074377962", "tel:invalid"),
            valid.replace("mailto:candidate@example.com", "mailto:invalid"),
            "[+92 307 4377962](tel:+923074377962) | [candidate@example.com](mailto:candidate@example.com)",
            "candidate@example.com | +92 307 4377962",
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                ContactLinks(invalid, STYLED_STYLES["contact"])

    def test_contact_details_fit_one_centered_line(self):
        contact = (
            "adeelmuhammad146@gmail.com | +92 307 4377962 | "
            "linkedin.com/in/adeel-reactjs-developer/ | github.com/adeel146"
        )
        story = make_story(
            "# Muhammad Adeel\n**Senior Frontend Engineer**\n"
            "Lahore, Pakistan\n" + contact + "\n## EDUCATION\nBSc",
            styles=FRONTEND_STYLES,
        )
        paragraph = next(
            item for item in story
            if isinstance(item, Paragraph) and item.getPlainText() == contact
        )
        self.assertEqual(paragraph.style.alignment, 1)
        _, height = paragraph.wrap(524, 720)
        self.assertEqual(height, paragraph.style.leading)

    def test_wrapped_contact_blocks_export_without_overwriting_pdf(self):
        for timeline in (False, True):
            with self.subTest(timeline=timeline), TemporaryDirectory() as directory:
                source = Path(directory) / "resume.md"
                output = Path(directory) / "resume.pdf"
                source.write_text(
                    "# Candidate\ncandidate@example.com\n## EDUCATION\nBSc",
                    encoding="utf-8",
                )
                build(source, output, work_timeline=timeline)
                previous = output.read_bytes()
                source.write_text(
                    "# Candidate\ncandidate@example.com | "
                    + "linkedin.com/in/very-long-profile-name/" * 10
                    + "\n## EDUCATION\nBSc",
                    encoding="utf-8",
                )
                with self.assertRaisesRegex(ValueError, "Contact line wraps"):
                    build(source, output, work_timeline=timeline)
                self.assertEqual(output.read_bytes(), previous)

    def test_default_layout_keeps_separate_dates(self):
        story = make_story("## EXPERIENCE\n### Engineer\n*2024 - Present*\n- Built UI")
        self.assertFalse(any(isinstance(item, EntryHeading) for item in story))
        self.assertEqual(
            [item.getPlainText() for item in story if isinstance(item, Paragraph)],
            ["EXPERIENCE", "Engineer", "2024 - Present", "Built UI"],
        )

    def test_reference_layout_combines_title_and_date(self):
        story = make_story(
            "## EXPERIENCE\n### Engineer\n\n*2024 - Present*\n- Built UI",
            align_entry_dates=True,
        )
        heading = next(item for item in story if isinstance(item, EntryHeading))
        heading.wrap(520, 700)
        self.assertFalse(heading.stacked)
        self.assertEqual(heading.heading.getPlainText(), "Engineer")
        self.assertEqual(heading.date.getPlainText(), "2024 - Present")

    def test_long_date_stacks_without_overlap(self):
        heading = EntryHeading("Engineer", "*March 2024 - Present | Remote*", STYLES)
        _, height = heading.wrap(180, 700)
        self.assertTrue(heading.stacked)
        self.assertEqual(height, heading.heading_height + heading.date_height)

    def test_requested_work_entry_layout(self):
        story = make_story(
            "## WORK EXPERIENCE\n"
            "#### Senior Software Engineer / Frontend 2022 - 2023\n"
            "**ILI Digital**\n"
            "**Project: BASF Battery Recycling Platform (with BMW)**\n"
            "- Built React pages.",
            align_entry_dates=True,
        )
        heading = next(item for item in story if isinstance(item, EntryHeading))
        heading.wrap(520, 700)
        self.assertFalse(heading.stacked)
        self.assertEqual(heading.heading.getPlainText(), "Senior Software Engineer / Frontend")
        self.assertEqual(heading.date.getPlainText(), "2022 - 2023")
        paragraphs = [item for item in story if isinstance(item, Paragraph)]
        self.assertEqual(
            [item.getPlainText() for item in paragraphs],
            [
                "WORK EXPERIENCE", "ILI Digital",
                "Project: BASF Battery Recycling Platform (with BMW)", "Built React pages.",
            ],
        )
        self.assertEqual(paragraphs[1].style.name, "employer")
        self.assertIn("<b>ILI Digital</b>", paragraphs[1].text)
        self.assertTrue(paragraphs[1].getKeepWithNext())
        self.assertEqual(paragraphs[2].style.name, "project")
        self.assertTrue(paragraphs[2].getKeepWithNext())
        self.assertIsNone(paragraphs[2].bulletText)
        self.assertEqual(paragraphs[1].style.leftIndent, heading.heading.style.leftIndent)
        self.assertEqual(paragraphs[2].style.leftIndent, heading.heading.style.leftIndent)
        self.assertEqual(paragraphs[3].bulletText, "\u2022")
        self.assertEqual(paragraphs[3].style.leftIndent, 14)
        self.assertEqual(paragraphs[3].style.bulletIndent, 4)
        self.assertEqual(paragraphs[3].style.firstLineIndent, 0)

    def test_legacy_bulleted_project_label_renders_without_marker(self):
        story = make_story("## WORK EXPERIENCE\n- **Project: Existing project**\n- Built UI")
        project = next(
            item for item in story
            if isinstance(item, Paragraph) and item.getPlainText().startswith("Project:")
        )
        self.assertEqual(project.style.name, "project")
        self.assertIsNone(project.bulletText)
        self.assertEqual(project.style.leftIndent, 0)

    def test_inline_role_dates_and_legacy_project_headings(self):
        story = make_story(
            "## WORK EXPERIENCE\n"
            "#### Engineer March 2024 - Present\nCompany\n"
            "#### Project: Existing project\n- Built UI",
        )
        paragraphs = [item for item in story if isinstance(item, Paragraph)]
        self.assertEqual(paragraphs[1].style.name, "role")
        self.assertEqual(paragraphs[1].getPlainText(), "Engineer March 2024 - Present")
        self.assertEqual(paragraphs[2].getPlainText(), "Company")
        self.assertEqual(paragraphs[3].style.name, "project")

    def test_company_first_layout_preserves_project_and_bullet(self):
        for align_dates in (False, True):
            with self.subTest(align_dates=align_dates):
                story = make_story(
                    "## WORK EXPERIENCE\n**ILI Digital**\n"
                    "#### Senior Software Engineer / Frontend 2022 - 2023\n"
                    "**Project: Battery Recycling**\n- Built React pages.",
                    align_entry_dates=align_dates,
                )
                company, role, project, bullet = story[2:6]
                self.assertEqual(company.getPlainText(), "ILI Digital")
                self.assertIn("<b>ILI Digital</b>", company.text)
                self.assertTrue(company.getKeepWithNext())
                self.assertEqual(role.spaceBefore, 0)
                self.assertTrue(role.getKeepWithNext())
                self.assertEqual(project.style.name, "project")
                self.assertEqual(project.getPlainText(), "Project: Battery Recycling")
                self.assertIsNone(project.bulletText)
                self.assertEqual(bullet.bulletText, "\u2022")

    def test_requested_sections_and_work_entry_survive_export(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            output = Path(directory) / "resume.pdf"
            source.write_text(
                "# Candidate\n**Senior Software Engineer**\n"
                "candidate@example.com\n"
                "## EDUCATION\nBSc Information Technology | CGPA: 2.8/4\n"
                "## WORK EXPERIENCE\n"
                "**ILI Digital**\n"
                "#### Senior Software Engineer / Frontend 2022 - 2023\n"
                "**Project: BASF Battery Recycling Platform (with BMW)**\n"
                "- Built React pages.\n"
                "## TECHNICAL SKILLS\nReact, TypeScript\n"
                "## CERTIFICATIONS\n- Azure Fundamentals",
                encoding="utf-8",
            )
            build(source, output, align_entry_dates=True)
            pdf = PdfReader(output)
            self.assertEqual(len(pdf.pages), 1)
            text = pdf.pages[0].extract_text()
            expected = [
                "EDUCATION", "CGPA: 2.8/4", "WORK EXPERIENCE",
                "ILI Digital", "Senior Software Engineer / Frontend", "2022 - 2023",
                "Project: BASF Battery Recycling Platform (with BMW)",
                "TECHNICAL SKILLS", "CERTIFICATIONS",
            ]
            offsets = [text.index(value) for value in expected]
            self.assertEqual(offsets, sorted(offsets))
            self.assertNotIn("####", text)
            self.assertNotIn("**", text)

    def test_exported_left_alignment_and_round_hanging_bullets(self):
        for styles in (STYLES, FRONTEND_STYLES):
            with self.subTest(style=styles["body"].name), TemporaryDirectory() as directory:
                source = Path(directory) / "resume.md"
                output = Path(directory) / "resume.pdf"
                source.write_text(
                    "# Candidate\n## WORK EXPERIENCE\n"
                    "**Example Company**\n#### Engineer 2022 - 2023\n"
                    "**Project: Example**\n"
                    "- Built " + "reusable React components " * 12 + "for dashboards.\n",
                    encoding="utf-8",
                )
                build(source, output, styles=styles, align_entry_dates=True)
                runs = []

                def visit(text, cm, tm, font, size):
                    if text.strip():
                        x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
                        runs.append((text.strip(), x))

                PdfReader(output).pages[0].extract_text(visitor_text=visit)
                role_x = next(x for text, x in runs if text == "Engineer")
                for label in ("Example Company", "Project: Example"):
                    self.assertAlmostEqual(
                        next(x for text, x in runs if text == label), role_x,
                    )
                bullet_x = next(x for text, x in runs if text == "\u2022")
                self.assertAlmostEqual(bullet_x - role_x, 4)
                start = next(i for i, (text, _) in enumerate(runs) if text.startswith("Built "))
                achievement_lines = runs[start:]
                self.assertGreater(len(achievement_lines), 1)
                for _, x in achievement_lines:
                    self.assertAlmostEqual(x - role_x, 14)
                self.assertFalse(any(text == "-" for text, _ in runs))

    def test_explicit_page_break_is_not_printed(self):
        story = make_story("## EXPERIENCE\n<!-- page-break -->\n## SKILLS")
        self.assertEqual(sum(isinstance(item, PageBreak) for item in story), 1)
        self.assertFalse(any(
            "page-break" in item.getPlainText()
            for item in story if isinstance(item, Paragraph)
        ))

    def test_export_preserves_text_and_page_limit(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            output = Path(directory) / "resume.pdf"
            source.write_text(
                "# Candidate\n## EXPERIENCE\n### Engineer\n*2024 - Present*\n"
                "- Secured **20+ components** against XSS.",
                encoding="utf-8",
            )
            build(source, output, align_entry_dates=True)
            pdf = PdfReader(output)
            self.assertEqual(len(pdf.pages), 1)
            self.assertIn("20+ components", pdf.pages[0].extract_text())
            previous = output.read_bytes()
            source.write_text("- Long bullet " + "word " * 10000, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Resume must be 1-2 pages"):
                build(source, output)
            self.assertEqual(output.read_bytes(), previous)

    def test_optional_timeline_preserves_text_and_spans_work_pages_only(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            plain = Path(directory) / "resume.pdf"
            styled = Path(directory) / "resume-Styled.pdf"
            source.write_text(
                "# Candidate\n## EDUCATION\nBSc Information Technology\n"
                "## WORK EXPERIENCE\n**First Company**\n"
                "#### Engineer 2022 - 2023\n"
                "**Project: First project**\n- Built components.\n"
                "<!-- page-break -->\n"
                "- Continued the first company's project.\n"
                "**Second Company**\n#### Engineer 2021 - 2022\n"
                "**Project: Second project**\n- Integrated APIs.\n"
                "## TECHNICAL SKILLS\nReact\n"
                "## CERTIFICATIONS\n- Azure Fundamentals",
                encoding="utf-8",
            )
            build(source, plain, align_entry_dates=True)
            build(source, styled, align_entry_dates=True, work_timeline=True)
            plain_pdf = PdfReader(plain)
            styled_pdf = PdfReader(styled)
            self.assertEqual(len(plain_pdf.pages), 2)
            self.assertEqual(len(styled_pdf.pages), 2)
            for plain_page, styled_page in zip(plain_pdf.pages, styled_pdf.pages):
                self.assertEqual(plain_page.extract_text(), styled_page.extract_text())
                for page, expected_segments, expected_curves in (
                    (plain_page, 0, 0), (styled_page, 1, 4),
                ):
                    operations = page.get_contents().operations
                    segments = []
                    previous_args, previous_op = [], None
                    for args, op in operations:
                        if (
                            op == b"l" and previous_op == b"m"
                            and args[0] == previous_args[0] == 32
                        ):
                            segments.append((previous_args[1], args[1]))
                        previous_args, previous_op = args, op
                    self.assertEqual(len(segments), expected_segments)
                    self.assertEqual(
                        sum(op == b"c" for _, op in operations), expected_curves,
                    )
                positions = {}

                def visit(text, cm, tm, font, size):
                    if text.strip():
                        positions[text.strip()] = tm[4]*cm[1]+tm[5]*cm[3]+cm[5]

                styled_page.extract_text(visitor_text=visit)
                bottom, top = segments[0]
                if "EDUCATION" in positions:
                    self.assertLess(top, positions["WORK EXPERIENCE"])
                if "TECHNICAL SKILLS" in positions:
                    self.assertGreater(bottom, positions["TECHNICAL SKILLS"])

    def test_timeline_does_not_decorate_non_work_sections(self):
        with TemporaryDirectory() as directory:
            source = Path(directory) / "resume.md"
            output = Path(directory) / "resume.pdf"
            source.write_text(
                "# Candidate\n## EDUCATION\nBSc Information Technology\n"
                "## TECHNICAL SKILLS\nReact",
                encoding="utf-8",
            )
            build(source, output, work_timeline=True)
            operations = PdfReader(output).pages[0].get_contents().operations
            self.assertFalse(any(op == b"c" for _, op in operations))
            self.assertFalse(any(
                op == b"l" and args[0] == 32 for args, op in operations
            ))


if __name__ == "__main__":
    unittest.main()
