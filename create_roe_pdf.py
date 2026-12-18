
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

output = "rules-of-engagement.pdf"

doc = SimpleDocTemplate(
    output,
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=50,
    bottomMargin=50
)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "CustomTitle",
    parent=styles["Title"],
    textColor=colors.darkblue,
    spaceAfter=20
)

story = []

story.append(Paragraph("Rules of Engagement (RoE)", title_style))
story.append(Paragraph("OWASP Juice Shop - Local Security Lab", styles["Heading2"]))
story.append(Spacer(1, 15))

sections = [
    ("Project Details", [
        "Student: Abdul Samad",
        "Project: EdVyro Ethical Hacking Internship",
        "Target: OWASP Juice Shop",
        "Target URL: http://127.0.0.1:3000",
        "Environment: Kali Linux, VirtualBox and Docker",
        "Date: 18 December 2026"
    ]),
    ("1. Purpose", [
        "Establish a controlled environment for educational web security testing."
    ]),
    ("2. Authorized Scope", [
        "Testing is limited to the locally running OWASP Juice Shop application controlled by the student."
    ]),
    ("3. Allowed Activities", [
        "Local service identification, configuration review, authentication assessment, security header review, input validation assessment and documentation."
    ]),
    ("4. Prohibited Activities", [
        "Testing public websites, third-party systems or unauthorized targets.",
        "Denial-of-service testing, destructive testing and data deletion."
    ]),
    ("5. Isolation", [
        "Juice Shop is published on 127.0.0.1:3000. Docker port binding has been verified. Full VirtualBox network isolation remains unverified."
    ]),
    ("6. Stop Conditions", [
        "Stop testing if unexpected external systems, sensitive information exposure or lab instability occurs."
    ]),
    ("7. Evidence Handling", [
        "Store evidence in the project repository. Do not include passwords or sensitive personal information."
    ]),
    ("8. Sign-off", [
        "I, Abdul Samad, agree to test only systems I own or have explicit authorization to assess.",
        "Student: Abdul Samad",
        "Signature: __________________________",
        "Date: __________________________",
        "Version: 1.0"
    ])
]

for heading, lines in sections:
    story.append(Paragraph(heading, styles["Heading2"]))
    for line in lines:
        story.append(Paragraph(line, styles["BodyText"]))
        story.append(Spacer(1, 6))
    story.append(Spacer(1, 10))

doc.build(story)

print("Rules of Engagement PDF created:", output)
