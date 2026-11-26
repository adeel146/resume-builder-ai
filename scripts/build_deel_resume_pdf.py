"""Build the Deel PDF from its single-source, ATS-friendly Markdown draft."""

from io import BytesIO
from pathlib import Path
import re
from urllib.parse import urlsplit
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    Flowable,
    HRFlowable,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)
from reportlab.pdfbase.pdfmetrics import registerFont, stringWidth
from reportlab.pdfbase.ttfonts import TTFont


registerFont(TTFont("ResumeBullet", "Vera.ttf"))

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
    "employer": ParagraphStyle(
        "employer", parent=BODY, keepWithNext=True,
    ),
    "date": ParagraphStyle(
        "date", parent=BODY, fontName="Helvetica-Oblique", keepWithNext=True,
    ),
    "bullet": ParagraphStyle(
        "bullet", parent=BODY, leftIndent=14, firstLineIndent=0,
        bulletIndent=4, bulletMarker="\u2022", bulletFontName="ResumeBullet",
        bulletFontSize=8,
    ),
}

DATE_TOKEN = (
    r"(?:(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|"
    r"Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|"
    r"Nov(?:ember)?|Dec(?:ember)?)\s+)?(?:19|20)\d{2}"
)
ENTRY_DATE_PATTERN = re.compile(
    rf"\s+({DATE_TOKEN} [-\u2013] (?:Present|Current|{DATE_TOKEN}))$",
    re.IGNORECASE,
)


def inline(text):
    """Escape source text before translating the supported emphasis markers."""
    text = escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", text)


class EntryHeading(Flowable):
    """Keep an entry title and right-aligned date together without a table."""

    def __init__(self, title, date, styles, max_heading_lines=None, description="Heading"):
        super().__init__()
        self.heading = Paragraph(inline(title), styles["role"])
        self.date = Paragraph(inline(date), styles["date"])
        self.date_text = date.strip("*")
        self.date_style = styles["date"]
        self.style = styles["role"]
        self.max_heading_lines = max_heading_lines
        self.description = description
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
        if self.max_heading_lines is not None and (
            self.stacked or len(self.heading.blPara.lines) > self.max_heading_lines
        ):
            raise ValueError(
                f"{self.description} must fit on {self.max_heading_lines} rendered line(s) "
                "beside its date. Shorten nonessential source text without changing facts."
            )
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


class LimitedParagraph(Paragraph):
    def __init__(self, text, style, max_lines, description):
        super().__init__(text, style)
        self.max_lines = max_lines
        self.description = description

    def wrap(self, available_width, available_height):
        size = super().wrap(available_width, available_height)
        if len(self.blPara.lines) > self.max_lines:
            raise ValueError(
                f"{self.description} exceeds {self.max_lines} rendered line(s). "
                "Shorten the source text without changing supported facts."
            )
        return size


class ContactLinks(Flowable):
    """Draw compact vector icons and short clickable labels with full link targets."""

    GAP = 10

    def __init__(self, source, style):
        super().__init__()
        self.style = style
        self.spaceAfter = style.spaceAfter
        self.links = []
        expected = ("location", "mailto", "tel", "linkedin", "github")
        for number, part in enumerate(source.split(" | ")):
            if number == 0 and not part.startswith("["):
                if re.fullmatch(r"[A-Za-z][A-Za-z .'-]*, [A-Za-z][A-Za-z .'-]*", part) is None:
                    raise ValueError("Contact row location must look like 'City, Country'.")
                self.links.append(("location", part, None))
                continue
            match = re.fullmatch(r"\[([^\[\]]+)\]\(([^()\s]+)\)", part)
            if match is None:
                raise ValueError("Contact row requires Markdown links separated by ' | '.")
            label, target = match.groups()
            url = urlsplit(target)
            if url.scheme == "mailto" and re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", url.path):
                kind = "mailto"
                short = url.path
            elif url.scheme == "tel" and re.fullmatch(r"\+?[0-9]{7,15}", url.path):
                kind = "tel"
                short = None
            elif (
                url.scheme == "https" and url.hostname in {
                    "linkedin.com", "www.linkedin.com", "github.com", "www.github.com",
                } and url.path.strip("/")
            ):
                kind = "linkedin" if "linkedin.com" in url.hostname else "github"
                segments = url.path.strip("/").split("/")
                if kind == "linkedin":
                    if len(segments) != 2 or segments[0] != "in":
                        raise ValueError(f"LinkedIn target must be a /in/ profile: {target}")
                    short = segments[1]
                else:
                    if len(segments) != 1:
                        raise ValueError(f"GitHub target must be a profile URL: {target}")
                    short = segments[0]
            else:
                raise ValueError(f"Invalid or unsupported contact target: {target}")
            if short is not None and label != short:
                raise ValueError(
                    f"Contact label must be the short form '{short}' without URL prefixes."
                )
            if kind == "tel" and re.sub(r"\D", "", label) != re.sub(r"\D", "", url.path):
                raise ValueError("Phone label digits must match its tel: target.")
            if url.query or url.fragment or url.username or url.password:
                raise ValueError(f"Contact target must be a direct address/profile: {target}")
            if self.links and expected.index(kind) <= expected.index(self.links[-1][0]):
                raise ValueError("Contact links must be unique and ordered email, phone, LinkedIn, GitHub.")
            self.links.append((kind, label, target))
        if [link[0] for link in self.links if link[0] != "location"][:2] != ["mailto", "tel"]:
            raise ValueError("Contact row requires an email and phone link; profiles are optional.")

    def wrap(self, available_width, available_height):
        self.width = available_width
        self.item_widths = [
            14 + stringWidth(label, self.style.fontName, self.style.fontSize)
            for _, label, _ in self.links
        ]
        self.row_width = sum(self.item_widths) + self.GAP * (len(self.links) - 1)
        if self.row_width > available_width:
            raise ValueError("Contact line wraps: shorten contact labels before exporting.")
        self.height = self.style.leading
        return self.width, self.height

    def draw(self):
        canvas = self.canv
        canvas.saveState()
        canvas.setLineWidth(0.7)
        x = (self.width - self.row_width) / 2
        baseline = (self.height - self.style.fontSize) / 2
        for (kind, label, target), width in zip(self.links, self.item_widths):
            y = baseline + 0.5
            if kind == "location":
                canvas.setStrokeColor(colors.HexColor("#C0392B"))
                canvas.circle(x + 5, y + 5.5, 3.3, stroke=1, fill=0)
                canvas.line(x + 2.2, y + 4, x + 5, y - 1)
                canvas.line(x + 7.8, y + 4, x + 5, y - 1)
            elif kind == "mailto":
                canvas.setStrokeColor(colors.HexColor("#C0392B"))
                canvas.rect(x, y, 10, 7, stroke=1, fill=0)
                canvas.line(x, y + 7, x + 5, y + 3)
                canvas.line(x + 5, y + 3, x + 10, y + 7)
            elif kind == "tel":
                canvas.setStrokeColor(colors.HexColor("#C0392B"))
                canvas.roundRect(x + 2, y - 1, 6, 10, 1, stroke=1, fill=0)
                canvas.line(x + 4, y + 1, x + 6, y + 1)
            else:
                canvas.setFillColor(colors.HexColor("#0A66C2" if kind == "linkedin" else "#24292F"))
                canvas.circle(x + 5, y + 4, 5.2, stroke=0, fill=1)
                canvas.setFillColor(colors.white)
                canvas.setFont("Helvetica-Bold", 6.5 if kind == "linkedin" else 4.8)
                canvas.drawCentredString(
                    x + 5, y + (2.2 if kind == "linkedin" else 2.8),
                    "in" if kind == "linkedin" else "GH",
                )
            link_color = (
                colors.black if kind in ("tel", "location") else colors.HexColor("#0000EE")
            )
            canvas.setFillColor(link_color)
            canvas.setStrokeColor(link_color)
            canvas.setFont(self.style.fontName, self.style.fontSize)
            canvas.drawString(x + 14, baseline, label)
            if kind not in ("tel", "location"):
                canvas.line(x + 14, baseline - 1.4, x + width, baseline - 1.4)
            if target is not None:
                canvas.linkURL(
                    target, (x, 0, x + width, self.height), relative=1, thickness=0,
                )
            x += width + self.GAP
        canvas.restoreState()


class ResumeDocTemplate(SimpleDocTemplate):
    """Validate contact layout and draw an optional work-history timeline."""

    def __init__(self, *args, work_timeline=False, **kwargs):
        super().__init__(*args, **kwargs)
        self.work_timeline = work_timeline
        self._in_work_experience = False
        self._timeline_top = None
        self._timeline_bottom = None
        self._company_dots = []

    def afterFlowable(self, flowable):
        if (
            getattr(flowable, "is_contact_line", False)
            and len(flowable.blPara.lines) > 1
        ):
            raise ValueError(
                "Contact line wraps across multiple lines. Shorten visible profile URLs "
                "or adjust readable contact styling before exporting."
            )
        if not self.work_timeline:
            return
        section = getattr(flowable, "resume_section", None)
        if section is not None:
            self._in_work_experience = section.upper() in {
                "WORK EXPERIENCE", "PROFESSIONAL EXPERIENCE", "EXPERIENCE",
            }
            return
        if not self._in_work_experience or not isinstance(flowable, (Paragraph, EntryHeading)):
            return

        # Frame._y is the post-layout cursor, including this flowable's trailing space.
        bottom = self.frame._y + flowable.getSpaceAfter()
        top = bottom + flowable.height
        company = (
            getattr(flowable, "is_company_heading", False)
            or getattr(flowable, "is_timeline_dot", False)
        )
        if company:
            center = top - flowable.style.fontSize * 0.65
            self._company_dots.append(center)
        if self._timeline_top is None:
            self._timeline_top = center if company else top
        self._timeline_bottom = bottom

    def afterPage(self):
        if self.work_timeline and self._timeline_top is not None:
            canvas = self.canv
            x = self.leftMargin - 6
            canvas.saveState()
            canvas.setStrokeColor(colors.HexColor("#A0A0A0"))
            canvas.setLineWidth(0.6)
            canvas.line(x, self._timeline_bottom, x, self._timeline_top)
            canvas.setFillColor(colors.HexColor("#666666"))
            for center in self._company_dots:
                canvas.circle(x, center, 2.6, stroke=0, fill=1)
            canvas.restoreState()
        self._timeline_top = None
        self._timeline_bottom = None
        self._company_dots = []


def make_story(source, styles=None, align_entry_dates=False, styled_resume=False):
    styles = STYLES if styles is None else styles
    story = []
    in_header = True
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    if styled_resume:
        if re.search(r"\b(?:CGPA|GPA)\b", source, re.IGNORECASE):
            raise ValueError("Omit GPA/CGPA from the styled resume source; retain master evidence.")
        first_section = next((i for i, line in enumerate(lines) if line.startswith("## ")), len(lines))
        header = lines[:first_section]
        if (
            len(header) != 3 or not header[0].startswith("# ")
            or header[1].startswith(("#", "[", "*", "-"))
            or "[" not in header[2]
        ):
            raise ValueError("Styled header requires name, descriptive summary, and one contact row starting with the location.")
        for line in lines:
            if re.search(r"\*", re.sub(r"\*\*.+?\*\*", "", line)):
                raise ValueError("Italic markup is not allowed in the styled resume source.")
    index = 0
    section = None
    while index < len(lines):
        line = lines[index]
        index += 1
        company_first = (
            not in_header and line.startswith("**") and not line.startswith("**Project:")
            and index < len(lines) and lines[index].startswith("#### ")
            and ENTRY_DATE_PATTERN.search(lines[index][5:]) is not None
        )
        if company_first:
            story.append(Paragraph(inline(line), styles["role"]))
            story[-1].is_company_heading = True
            line = lines[index]
            index += 1
        if line == "<!-- page-break -->":
            story.append(PageBreak())
        elif line.startswith("# "):
            story.append(Paragraph(inline(line[2:]), styles["name"]))
        elif line.startswith("## "):
            in_header = False
            section = line[3:].upper()
            story.append(Paragraph(inline(line[3:]), styles["section"]))
            story[-1].resume_section = line[3:]
            rule = HRFlowable(
                width="100%", thickness=0.6,
                color=colors.HexColor("#000000" if styled_resume else "#333333"),
                spaceAfter=4,
            )
            rule.keepWithNext = True
            story.append(rule)
        elif line.startswith("### "):
            if styled_resume:
                work_entry = section == "WORK EXPERIENCE"
                date_pattern = rf"{DATE_TOKEN} [-\u2013] (?:Present|Current|{DATE_TOKEN})"
                if (
                    (work_entry and ", " not in line[4:]) or index >= len(lines)
                    or re.fullmatch(date_pattern, lines[index], re.IGNORECASE) is None
                ):
                    raise ValueError(
                        "Styled entries require a heading followed by a plain date range line; "
                        "work headings use '### Company, Designation'."
                    )
                story.append(EntryHeading(
                    line[4:], lines[index], styles, max_heading_lines=1,
                    description="Company/designation heading" if work_entry else "Education heading",
                ))
                story[-1].is_company_heading = work_entry
                index += 1
            elif (
                align_entry_dates and index < len(lines)
                and lines[index].startswith("*")
                and not lines[index].startswith("**")
            ):
                story.append(EntryHeading(line[4:], lines[index], styles))
                index += 1
            else:
                story.append(Paragraph(inline(line[4:]), styles["role"]))
        elif line.startswith("#### "):
            if styled_resume:
                raise ValueError("Styled work headings must use '### Company, Designation' and separate dates.")
            heading = line[5:]
            date_match = ENTRY_DATE_PATTERN.search(heading)
            if date_match:
                if align_entry_dates:
                    story.append(EntryHeading(
                        heading[:date_match.start()], date_match.group(1), styles,
                    ))
                else:
                    story.append(Paragraph(inline(heading), styles["role"]))
                if company_first:
                    story[-1].spaceBefore = 0
                elif index < len(lines) and not lines[index].startswith(
                    ("#", "-", "<", "**Project:")
                ):
                    story.append(Paragraph(inline(lines[index]), styles["employer"]))
                    story[-1].is_company_heading = True
                    index += 1
            else:
                story.append(Paragraph(inline(heading), styles["project"]))
        elif line.startswith(("**Project:", "- **Project:")):
            label = line[2:] if line.startswith("- ") else line
            story.append(Paragraph(
                inline(label), styles["project"],
            ))
            story[-1].is_timeline_dot = styled_resume and not getattr(
                story[-2], "is_company_heading", False,
            )
        elif line.startswith("- "):
            story.append(Paragraph(
                inline(line[2:]), styles["bullet"],
                bulletText=getattr(styles["bullet"], "bulletMarker", "\u2022"),
            ))
        elif in_header:
            style = "tagline" if line.startswith("**") else "contact"
            if styled_resume:
                if index == 3:
                    story.append(ContactLinks(line, styles["contact"]))
                elif index == 2:
                    story.append(LimitedParagraph(
                        inline(line), styles["tagline"], 2, "Header summary",
                    ))
                else:
                    story.append(Paragraph(inline(line), styles["contact"]))
            else:
                story.append(Paragraph(inline(line), styles[style]))
                story[-1].is_contact_line = style == "contact" and (
                    "@" in line or "linkedin.com/" in line.lower() or "github.com/" in line.lower()
                )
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
    work_timeline=False,
    styled_resume=False,
):
    source = source_path.read_text(encoding="utf-8")
    buffer = BytesIO()
    doc = ResumeDocTemplate(
        buffer, pagesize=LETTER, leftMargin=38, rightMargin=38,
        topMargin=30, bottomMargin=30,
        title=title,
        author="Muhammad Adeel",
        work_timeline=work_timeline,
    )
    story = make_story(
        source, styles=styles, align_entry_dates=align_entry_dates, styled_resume=styled_resume,
    )
    if styled_resume:
        grouped = []
        entry = []
        for item in story:
            if getattr(item, "is_company_heading", False) or hasattr(item, "resume_section"):
                if entry:
                    grouped.append(KeepTogether(entry))
                    entry = []
            if entry or getattr(item, "is_company_heading", False):
                entry.append(item)
            else:
                grouped.append(item)
        if entry:
            grouped.append(KeepTogether(entry))
        story = grouped
    doc.build(story)
    if not 1 <= doc.page <= 2:
        raise ValueError(f"Resume must be 1-2 pages; generated {doc.page}.")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(buffer.getvalue())
    print(f"Wrote {output_path} ({doc.page} pages)")


if __name__ == "__main__":
    build()
