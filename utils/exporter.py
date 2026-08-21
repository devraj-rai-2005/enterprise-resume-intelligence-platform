from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
)

from reportlab.lib.styles import getSampleStyleSheet


def export_pdf(
    state,
    output_path="output/report.pdf"
):

    doc = SimpleDocTemplate(
        output_path
    )

    styles = getSampleStyleSheet()

    story = []

    sections = [
        ("Resume Analysis",
         state["parsed_resume"]),

        ("ATS Analysis",
         state["ats_analysis"]),

        ("Job Match",
         state["job_match"]),

        ("Resume Improvements",
         state["resume_improvements"]),

        ("Interview Questions",
         state["interview_questions"]),

        ("Cover Letter",
         state["cover_letter"])
    ]

    story.append(
        Paragraph(
            "<b>Enterprise Resume Intelligence Report</b>",
            styles["Heading1"]
        )
    )

    story.append(
        Spacer(1,20)
    )

    for title, content in sections:

        story.append(
            Paragraph(
                f"<b>{title}</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                content.replace("\n","<br/>"),
                styles["BodyText"]
            )
        )

        story.append(
            Spacer(1,20)
        )

    doc.build(story)

    return output_path