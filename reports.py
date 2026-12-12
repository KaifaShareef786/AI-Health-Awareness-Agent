
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(topic: str, educational_content: str):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        title="Health Awareness Educational Report"
    )

    styles = getSampleStyleSheet()

    story = [
        Paragraph(
            "HealthMind AI - Health Awareness Report",
            styles["Title"]
        ),
        Spacer(1, 20),
        Paragraph("Topic: " + topic, styles["Heading2"]),
        Spacer(1, 12),
        Paragraph(
            educational_content.replace("\n", "<br/>"),
            styles["BodyText"]
        ),
        Spacer(1, 25),
        Paragraph(
            "Educational awareness only. "
            "This report does not replace professional "
            "medical advice, diagnosis or treatment.",
            styles["Italic"]
        )
    ]

    document.build(story)

    buffer.seek(0)
    return buffer
