"""Regression checks for the shared renderer and reference-style headings."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from pypdf import PdfReader
from reportlab.platypus import PageBreak, Paragraph

from build_deel_resume_pdf import EntryHeading, STYLES, build, make_story


class ResumePdfTests(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
