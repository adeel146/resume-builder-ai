"""Export the CloudExify resume as plain (ATS) and styled PDFs."""

from build_deel_resume_pdf import ROOT, build
from build_frontend_resume_pdf import FRONTEND_STYLES


if __name__ == "__main__":
    source = ROOT / "jobs" / "cloudexify" / "targeted-resume.md"
    output = ROOT / "output" / "cloudexify"
    for suffix, timeline in (("", False), ("-Styled", True)):
        build(
            source_path=source,
            output_path=output / f"Muhammad-Adeel-Software-Engineer-Resume{suffix}.pdf",
            title="Muhammad Adeel - Software Engineer",
            styles=FRONTEND_STYLES,
            align_entry_dates=True,
            work_timeline=timeline,
        )
