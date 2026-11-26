"""Regression checks for the shared renderer and reference-style headings."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pypdf import PdfReader
from reportlab.platypus import PageBreak, Paragraph

from build_deel_resume_pdf import EntryHeading, STYLES, build, make_story
from build_frontend_resume_pdf import FRONTEND_STYLES


class ResumePdfTests(unittest.TestCase):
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
