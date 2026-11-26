"""Export the three general-purpose role resumes as plain and styled PDFs."""

from reportlab.lib.styles import ParagraphStyle

from build_deel_resume_pdf import ROOT, build
from build_frontend_resume_pdf import FRONTEND_STYLES


UNIVERSAL_STYLES = {
    **FRONTEND_STYLES,
    "bullet": ParagraphStyle(
        "universal-bullet", parent=FRONTEND_STYLES["bullet"], spaceAfter=8,
    ),
}

VARIANTS = (
    ("frontend", "Senior-Frontend-Engineer", "Senior Frontend Engineer"),
    ("backend", "Senior-Backend-Engineer", "Senior Backend Engineer"),
    ("full-stack", "Senior-Full-Stack-Engineer", "Senior Full Stack Engineer"),
)


if __name__ == "__main__":
    for variant, filename_role, headline in VARIANTS:
        output = ROOT / "output" / f"universal-{variant}"
        build(
            source_path=output / "resume.md",
            output_path=output / f"Muhammad-Adeel-{filename_role}-Resume-Styled.pdf",
            title=f"Muhammad Adeel - {headline}",
            styles=UNIVERSAL_STYLES,
            align_entry_dates=True,
            work_timeline=True,
        )
