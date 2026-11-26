"""Export the verified-metrics frontend resume in the reference-style layout."""

from reportlab.lib.styles import ParagraphStyle

from build_deel_resume_pdf import ROOT, STYLES, build


FRONTEND_STYLES = {
    name: ParagraphStyle(f"frontend-{name}", parent=style)
    for name, style in STYLES.items()
}
for style in FRONTEND_STYLES.values():
    style.fontName = {
        "Helvetica": "Times-Roman",
        "Helvetica-Bold": "Times-Bold",
        "Helvetica-Oblique": "Times-Italic",
    }[style.fontName]

FRONTEND_STYLES["body"].fontSize = 11
FRONTEND_STYLES["body"].leading = 14
FRONTEND_STYLES["bullet"].fontSize = 11
FRONTEND_STYLES["bullet"].leading = 14
FRONTEND_STYLES["bullet"].spaceAfter = 5
FRONTEND_STYLES["project"].fontSize = 11
FRONTEND_STYLES["project"].leading = 14
FRONTEND_STYLES["project"].spaceBefore = 6
FRONTEND_STYLES["employer"].fontSize = 11
FRONTEND_STYLES["employer"].leading = 14
FRONTEND_STYLES["role"].fontSize = 11.5
FRONTEND_STYLES["role"].leading = 14
FRONTEND_STYLES["role"].spaceBefore = 8
FRONTEND_STYLES["date"].fontSize = 9.5
FRONTEND_STYLES["date"].leading = 13
FRONTEND_STYLES["section"].fontSize = 11
FRONTEND_STYLES["section"].spaceBefore = 9
FRONTEND_STYLES["contact"].fontSize = 9.5
FRONTEND_STYLES["contact"].leading = 12


if __name__ == "__main__":
    build(
        source_path=ROOT / "output" / "frontend" / "resume.md",
        output_path=(
            ROOT / "output" / "frontend"
            / "Muhammad_Adeel_Senior_Frontend_Engineer.pdf"
        ),
        title="Muhammad Adeel - Senior Frontend Engineer",
        styles=FRONTEND_STYLES,
        align_entry_dates=True,
    )
