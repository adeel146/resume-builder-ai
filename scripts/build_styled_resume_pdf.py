"""Export one styled-only resume with combined work headings and linked icon contacts."""

import argparse
from pathlib import Path

from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.styles import ParagraphStyle

from build_deel_resume_pdf import STYLES, build


STYLED_STYLES = {
    name: ParagraphStyle(f"styled-{name}", parent=style)
    for name, style in STYLES.items()
}
TIMES = {
    "Helvetica": "Times-Roman",
    "Helvetica-Bold": "Times-Bold",
    "Helvetica-Oblique": "Times-Roman",
}
for style in STYLED_STYLES.values():
    style.fontName = TIMES[style.fontName]
for name in ("body", "bullet", "project", "employer"):
    STYLED_STYLES[name].fontSize = 11
    STYLED_STYLES[name].leading = 13.5
STYLED_STYLES["name"].fontSize = 18
STYLED_STYLES["name"].leading = 22
STYLED_STYLES["name"].spaceAfter = 2
STYLED_STYLES["name"].keepWithNext = True
STYLED_STYLES["tagline"].fontName = "Times-Roman"
STYLED_STYLES["tagline"].fontSize = 11
STYLED_STYLES["tagline"].leading = 13.5
STYLED_STYLES["tagline"].spaceAfter = 4
STYLED_STYLES["tagline"].keepWithNext = True
STYLED_STYLES["contact"].fontSize = 10
STYLED_STYLES["contact"].leading = 14
STYLED_STYLES["contact"].spaceAfter = 4
STYLED_STYLES["contact"].keepWithNext = True
STYLED_STYLES["role"].fontSize = 11
STYLED_STYLES["role"].leading = 14
STYLED_STYLES["role"].spaceBefore = 7
STYLED_STYLES["role"].spaceAfter = 1
STYLED_STYLES["date"].fontSize = 11
STYLED_STYLES["date"].leading = 14
STYLED_STYLES["date"].alignment = TA_RIGHT
STYLED_STYLES["section"].fontSize = 11.5
STYLED_STYLES["section"].leading = 14
STYLED_STYLES["section"].spaceBefore = 9
STYLED_STYLES["project"].spaceBefore = 1
STYLED_STYLES["project"].spaceAfter = 1
STYLED_STYLES["bullet"].spaceAfter = 2.5


def build_styled(source_path, output_path):
    if not output_path.name.endswith("-Styled.pdf"):
        raise ValueError("Styled-only exports require an output filename ending in '-Styled.pdf'.")
    source = source_path.read_text(encoding="utf-8")
    name = next((line[2:].strip() for line in source.splitlines() if line.startswith("# ")), "")
    if not name:
        raise ValueError("Styled header requires a nonempty '# Name' heading.")
    build(
        source_path=source_path,
        output_path=output_path,
        title=f"{name} - Resume",
        styles=STYLED_STYLES,
        align_entry_dates=True,
        work_timeline=True,
        styled_resume=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build_styled(args.source, args.output)
