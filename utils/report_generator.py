from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(filename, symbol, recommendation, risk, suitability):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []
    elements.append(Paragraph(f"Stock Report for {symbol}", styles["Heading1"]))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(f"Recommendation: {recommendation}", styles["Normal"]))
    elements.append(Paragraph(f"Risk Level: {risk}", styles["Normal"]))
    elements.append(Paragraph(f"Suitability Score: {suitability}", styles["Normal"]))

    doc.build(elements)