from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(filename, project, summary, threats):

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Threat Modeling Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Project:</b> {project['name']}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Description:</b> {project['description']}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Application Type:</b> {project['application_type']}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Technology Stack:</b> {project['technology_stack']}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Risk Summary</b>", styles["Heading2"]))
    story.append(Paragraph(f"Total Threats: {summary['total']}", styles["BodyText"]))
    story.append(Paragraph(f"High Risk: {summary['high']}", styles["BodyText"]))
    story.append(Paragraph(f"Medium Risk: {summary['medium']}", styles["BodyText"]))
    story.append(Paragraph(f"Low Risk: {summary['low']}", styles["BodyText"]))
    story.append(Paragraph(f"Security Score: {summary['score']}/100", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Detected Threats</b>", styles["Heading2"]))

    for threat in threats:

        story.append(
            Paragraph(
                f"""
                <b>{threat['threat']}</b><br/>
                STRIDE: {threat['stride']}<br/>
                OWASP: {threat['owasp']}<br/>
                Risk: {threat['risk']}<br/>
                Mitigation: {threat['mitigation']}
                """,
                styles["BodyText"]
            )
        )

    doc.build(story)