"""Build the Deel PDF from its single-source, ATS-friendly Markdown draft."""

from io import BytesIO
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    Flowable,
    HRFlowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)
from reportlab.pdfbase.pdfmetrics import stringWidth


ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = ROOT / "jobs" / "deel" / "targeted-resume.md"
OUTPUT_PATH = (
    ROOT / "output" / "deel" / "Muhammad_Adeel_Senior_Frontend_Engineer_Deel.pdf"
)

BODY = ParagraphStyle(
    "body", fontName="Helvetica", fontSize=9, leading=11.4, spaceAfter=3
)
STYLES = {
    "body": BODY,
    "name": ParagraphStyle(
        "name", parent=BODY, fontName="Helvetica-Bold", fontSize=19,
        leading=22, alignment=TA_CENTER, spaceAfter=4,
    ),
    "contact": ParagraphStyle(
        "contact", parent=BODY, fontSize=8.7, leading=11,
        alignment=TA_CENTER, spaceAfter=2,
    ),
    "tagline": ParagraphStyle(
        "tagline", parent=BODY, alignment=TA_CENTER, fontSize=10,
        leading=13, spaceAfter=4,
    ),
    "section": ParagraphStyle(
        "section", parent=BODY, fontName="Helvetica-Bold", fontSize=10.5,
        leading=13, spaceBefore=7, spaceAfter=2, keepWithNext=True,
    ),
    "role": ParagraphStyle(
        "role", parent=BODY, fontName="Helvetica-Bold", fontSize=9.5,
        leading=12, spaceBefore=5, keepWithNext=True,
    ),
    "project": ParagraphStyle(
        "project", parent=BODY, fontName="Helvetica-Bold", spaceBefore=4,
        keepWithNext=True,
    ),
    "date": ParagraphStyle(
        "date", parent=BODY, fontName="Helvetica-Oblique", keepWithNext=True,
    ),
    "bullet": ParagraphStyle(
        "bullet", parent=BODY, leftIndent=10, firstLineIndent=0,
        bulletIndent=0,
    ),
}


def inline(text):
    """Escape source text before translating the supported emphasis markers."""
    text = escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)


class EntryHeading(Flowable):
    """Keep an entry title and right-aligned date together without a table."""

    def __init__(self, title, date, styles):
        super().__init__()
        self.heading = Paragraph(inline(title), styles["role"])
        self.date = Paragraph(inline(date), styles["date"])
        self.date_text = date.strip("*")
        self.date_style = styles["date"]
        self.spaceBefore = styles["role"].spaceBefore
        self.spaceAfter = styles["role"].spaceAfter
        self.keepWithNext = True

    def wrap(self, available_width, available_height):
        self.width = available_width
        self.date_width = stringWidth(
            self.date_text, self.date_style.fontName, self.date_style.fontSize
        ) + 2
        self.stacked = self.date_width > available_width * 0.35
        heading_width = (
            available_width if self.stacked
            else available_width - self.date_width - 14
        )
        _, self.heading_height = self.heading.wrap(heading_width, available_height)
        _, self.date_height = self.date.wrap(
            available_width if self.stacked else self.date_width, available_height
        )
        self.height = (
            self.heading_height + self.date_height if self.stacked
            else max(self.heading_height, self.date_height)
        )
        return self.width, self.height

    def draw(self):
        self.heading.drawOn(self.canv, 0, self.height - self.heading_height)
        self.date.drawOn(
            self.canv,
            0 if self.stacked else self.width - self.date_width,
            0 if self.stacked else self.height - self.date_height,
        )


def make_story(source, styles=None, align_entry_dates=False):
    styles = STYLES if styles is None else styles
    story = []
    in_header = True
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    index = 0
    while index < len(lines):
        line = lines[index]
        index += 1
        if line == "<!-- page-break -->":
            story.append(PageBreak())
        elif line.startswith("# "):
            story.append(Paragraph(inline(line[2:]), styles["name"]))
        elif line.startswith("## "):
            in_header = False
            story.append(Paragraph(inline(line[3:]), styles["section"]))
            rule = HRFlowable(
                width="100%", thickness=0.6, color=colors.HexColor("#333333"),
                spaceAfter=4,
            )
            rule.keepWithNext = True
            story.append(rule)
        elif line.startswith("### "):
            if (
                align_entry_dates and index < len(lines)
                and lines[index].startswith("*")
                and not lines[index].startswith("**")
            ):
                story.append(EntryHeading(line[4:], lines[index], styles))
                index += 1
            else:
                story.append(Paragraph(inline(line[4:]), styles["role"]))
        elif line.startswith("#### "):
            story.append(Paragraph(inline(line[5:]), styles["project"]))
        elif line.startswith("- "):
            story.append(Paragraph(
                inline(line[2:]), styles["bullet"],
                bulletText=getattr(styles["bullet"], "bulletMarker", "\u2022"),
            ))
        elif in_header:
            style = "tagline" if line.startswith("**") else "contact"
            story.append(Paragraph(inline(line), styles[style]))
        else:
            style = "date" if line.startswith("*") and not line.startswith("**") else "body"
            story.append(Paragraph(inline(line), styles[style]))
    story.append(Spacer(1, 2))
    return story


def build(
    source_path=SOURCE_PATH,
    output_path=OUTPUT_PATH,
    title="Muhammad Adeel - Senior Frontend Engineer - Deel",
    styles=None,
    align_entry_dates=False,
):
    source = source_path.read_text(encoding="utf-8")
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=LETTER, leftMargin=38, rightMargin=38,
        topMargin=30, bottomMargin=30,
        title=title,
        author="Muhammad Adeel",
    )
    doc.build(make_story(source, styles=styles, align_entry_dates=align_entry_dates))
    if not 1 <= doc.page <= 2:
        raise ValueError(f"Resume must be 1-2 pages; generated {doc.page}.")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(buffer.getvalue())
    print(f"Wrote {output_path} ({doc.page} pages)")


if __name__ == "__main__":
    build()
