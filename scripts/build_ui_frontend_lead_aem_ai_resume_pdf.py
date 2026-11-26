"""Export the application resume as matching plain and styled PDFs."""

from reportlab.lib.styles import ParagraphStyle

from build_deel_resume_pdf import ROOT, build
from build_frontend_resume_pdf import FRONTEND_STYLES


APPLICATION_STYLES = {
    name: ParagraphStyle(f"aem-ai-{name}", parent=style)
    for name, style in FRONTEND_STYLES.items()
}
for name in ("body", "bullet", "project"):
    APPLICATION_STYLES[name].fontSize = 10.5
    APPLICATION_STYLES[name].leading = 13
APPLICATION_STYLES["bullet"].spaceAfter = 4
APPLICATION_STYLES["role"].fontSize = 10.5
APPLICATION_STYLES["role"].leading = 13


if __name__ == "__main__":
    source = ROOT / "jobs" / "ui-frontend-lead-aem-ai" / "targeted-resume.md"
    output = ROOT / "output" / "ui-frontend-lead-aem-ai"
    for suffix, timeline in (("", False), ("-Styled", True)):
        build(
            source_path=source,
            output_path=output / f"Muhammad-Adeel-UI-Frontend-Lead-AEM-AI-Resume{suffix}.pdf",
            title="Muhammad Adeel - UI Frontend Lead Engineer - AEM and AI",
            styles=APPLICATION_STYLES,
            align_entry_dates=True,
            work_timeline=timeline,
        )
