"""Generate the public HTML and PDF CV from the reviewed public profile data.

The JSON is the public source; do not edit the generated CV outputs directly.
All external links, including professional email, are emitted here.
"""
import html
import json
from functools import partial
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "data/public-profile.json"
HTML_OUT = ROOT / "cv/index.html"
PDF_OUT = ROOT / "assets/Olivier-Dreyer-CV.pdf"
with PROFILE.open(encoding="utf-8") as f:
    p = json.load(f)

def esc(value):
    return html.escape(str(value), quote=True)

def pdf_text(value):
    return xml_escape(str(value).replace("–", "-").replace("—", "-").replace("’", "'"))

HEADER = '<header class="masthead"><div class="mastline"><a class="wordmark" href="/" aria-label="Olivier Dreyer home">Olivier Dreyer</a><p class="edition">Executive profile<br>Strategy · Operations · Transformation</p></div><nav aria-label="Primary navigation"><a href="/#evidence">Leadership evidence</a><a href="/cv/" aria-current="page">CV</a><a href="/compass/">Compass</a><a href="/#contact">Contact</a></nav></header>'
FOOTER = '<footer class="site-footer"><span>Olivier Dreyer</span><span>Strategy · Operations · Transformation<br><a href="mailto:dreyer.olivier@gmail.com?subject=Professional%20enquiry%20via%20olivierdreyer.com">Email</a> · <a href="https://www.linkedin.com/in/olivier-dreyer/">LinkedIn</a> · <a href="/privacy/">Privacy &amp; analytics</a></span></footer>'
HEAD = '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="index,follow"><title>Olivier Dreyer | Executive CV</title><meta name="description" content="Executive CV: Senior Strategy, Operations and Transformation Leader across FinTech &amp; Payments, enterprise software and HealthTech."><link rel="canonical" href="https://olivierdreyer.com/cv/"><meta property="og:type" content="profile"><meta property="og:title" content="Olivier Dreyer | Executive CV"><meta property="og:description" content="Executive CV: Senior Strategy, Operations and Transformation Leader across FinTech &amp; Payments, enterprise software and HealthTech."><meta property="og:url" content="https://olivierdreyer.com/cv/"><meta property="og:image" content="https://olivierdreyer.com/assets/olivier-dreyer-social.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Olivier Dreyer — Senior Strategy, Operations and Transformation Leader"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="Olivier Dreyer | Executive CV"><meta name="twitter:description" content="Executive CV: Senior Strategy, Operations and Transformation Leader across FinTech &amp; Payments, enterprise software and HealthTech."><meta name="twitter:image" content="https://olivierdreyer.com/assets/olivier-dreyer-social.png"><link rel="stylesheet" href="/assets/css/site.css?v=20261205-leadership">'

def email_url():
    return "mailto:" + p["email"] + "?subject=Professional%20enquiry%20via%20olivierdreyer.com"

def generate_html():
    highlights = "".join(f"<li>{esc(x)}</li>" for x in p["highlights"])
    capabilities = "".join(f"<li>{esc(x)}</li>" for x in p["capabilities"])
    roles=[]
    for e in p["experience"]:
        bullets="".join(f"<li>{esc(x)}</li>" for x in e["bullets"])
        location=("<br>"+esc(e["location"])) if e.get("location") else ""
        role_class="cv-role earlier" if e.get("earlier") else "cv-role"
        roles.append(f'<article class="{role_class}"><div class="cv-role-head"><div><p class="cv-company">{esc(e["company"])}</p><h3>{esc(e["title"])}</h3></div><div class="cv-meta">{esc(e["dates"])}{location}</div></div>'+(f'<ul>{bullets}</ul>' if bullets else '')+'</article>')
    def listed(key):
        return "<ul>"+"".join(f"<li>{esc(x)}</li>" for x in p[key])+"</ul>"
    body=f'''<body class="cv-page"><a class="skip" href="#main">Skip to content</a>{HEADER}
<main id="main"><section class="page-top"><p class="label">Executive CV</p><h1>{esc(p["name"])}</h1><p class="cv-headline">{esc(p["headline"])}</p><p class="cv-summary">{esc(p["positioning"])}</p><p class="cv-location">{esc(p["location"])}. {esc(p["work_authorisation"])}.</p><div class="actions cv-actions"><a class="button" href="/assets/Olivier-Dreyer-CV.pdf" download>Download CV (PDF)</a><a href="{esc(email_url())}">{esc(p["email"])}</a><a href="{esc(p["linkedin"])}">LinkedIn</a></div></section>
<section class="cv-section"><h2>Career highlights</h2><ul class="cv-highlight-list">{highlights}</ul></section>
<section class="cv-section"><h2>Core capabilities</h2><ul class="cv-capability-list">{capabilities}</ul></section>
<section class="cv-section" id="experience"><h2>Experience</h2>{"".join(roles)}</section>
<section class="cv-section"><h2>Leadership recognition &amp; innovation</h2>{listed("recognition")}</section>
<section class="cv-bottom-grid"><div><h2>Education</h2>{listed("education")}<h2>Certification</h2>{listed("certifications")}</div><div><h2>Languages</h2>{listed("languages")}<h2>Location &amp; work authorisation</h2><p>{esc(p["location"])}. {esc(p["work_authorisation"])}.</p></div></section></main>{FOOTER}</body>'''
    HTML_OUT.parent.mkdir(parents=True,exist_ok=True)
    HTML_OUT.write_text('<!DOCTYPE html>\n<html lang="en"><head>'+HEAD+'<script defer src="/assets/js/analytics.js?v=20261205"></script></head>'+body+'</html>\n',encoding="utf-8")

def generate_pdf():
    PDF_OUT.parent.mkdir(parents=True,exist_ok=True)
    ink=colors.HexColor("#22262c")
    soft=colors.HexColor("#53545b")
    plum=colors.HexColor("#713d60")
    styles=getSampleStyleSheet()
    title=ParagraphStyle("Name",parent=styles["Title"],fontName="Times-Roman",fontSize=27,leading=29,alignment=TA_LEFT,textColor=ink,spaceAfter=6)
    headline=ParagraphStyle("Headline",parent=styles["Normal"],fontName="Helvetica-Bold",fontSize=10.2,leading=13,textColor=ink,spaceAfter=7)
    body=ParagraphStyle("Body",parent=styles["BodyText"],fontName="Helvetica",fontSize=9.3,leading=12.1,textColor=ink,spaceAfter=5)
    small=ParagraphStyle("Small",parent=body,fontSize=8.5,leading=11,textColor=soft,spaceAfter=4)
    section=ParagraphStyle("Section",parent=body,fontName="Times-Roman",fontSize=15,leading=17,textColor=plum,spaceBefore=6,spaceAfter=4,keepWithNext=True)
    role=ParagraphStyle("Role",parent=body,fontName="Helvetica-Bold",fontSize=9.7,leading=12.2,spaceBefore=3,spaceAfter=2,keepWithNext=True)
    meta=ParagraphStyle("Meta",parent=small,fontSize=8.4,leading=10.5,spaceAfter=4,keepWithNext=True)
    bullet=ParagraphStyle("Bullet",parent=body,fontSize=9,leading=11.3,leftIndent=9,firstLineIndent=-6,spaceAfter=2.1)
    early=ParagraphStyle("Early",parent=role,fontSize=8.9,leading=11.2,spaceBefore=2)
    story=[Paragraph(pdf_text(p["name"]),title),Paragraph(pdf_text(p["headline"]),headline)]
    contact=f'<link href="{esc(p["website"])}">olivierdreyer.com</link> | <link href="mailto:{esc(p["email"])}">{pdf_text(p["email"])}</link> | <link href="{esc(p["linkedin"])}">LinkedIn</link>'
    story += [Paragraph(contact,small),Paragraph(pdf_text(p["positioning"]),body),Paragraph(pdf_text(p["location"]+". "+p["work_authorisation"]+"."),small),Paragraph("Career highlights",section)]
    for value in p["highlights"]:
        story.append(Paragraph("&#8226; "+pdf_text(value),bullet))
    story += [Paragraph("Core capabilities",section),Paragraph(pdf_text(" | ".join(p["capabilities"])),small),Paragraph("Experience",section)]
    for e in p["experience"]:
        heading=Paragraph(pdf_text(e["company"]+" | "+e["title"]),early if e.get("earlier") else role)
        meta_text=e["dates"]+(" | "+e["location"] if e.get("location") else "")
        if e.get("earlier"):
            # Keep each title distinct but avoid a separate metadata row for short earlier roles.
            combined = pdf_text(e["company"]+" | "+e["title"]) + ' <font name="Helvetica" color="#53545b" size="8.4">| ' + pdf_text(meta_text) + '</font>'
            block=[Paragraph(combined,early)]
        else:
            block=[heading,Paragraph(pdf_text(meta_text),meta)]
        for value in e["bullets"]:
            block.append(Paragraph("&#8226; "+pdf_text(value),bullet))
        story.append(KeepTogether(block));story.append(Spacer(1,1 if e.get("earlier") else 3))
    story.append(Paragraph("Leadership recognition &amp; innovation",section))
    for value in p["recognition"]:
        story.append(Paragraph("&#8226; "+pdf_text(value),bullet))
    story.append(Paragraph("Education & credentials",section))
    for value in p["education"]+p["certifications"]:
        story.append(Paragraph("&#8226; "+pdf_text(value),bullet))
    story += [Paragraph("Languages & authorisation",section),Paragraph(pdf_text(" | ".join(p["languages"])+". "+p["work_authorisation"]+"."),small)]
    def page_footer(c,doc):
        c.saveState();c.setStrokeColor(plum);c.setLineWidth(.6);c.line(15*mm,13*mm,A4[0]-15*mm,13*mm)
        c.setFillColor(soft);c.setFont("Helvetica",7.5);c.drawString(15*mm,9*mm,"Olivier Dreyer | Strategy, Operations & Transformation");c.drawRightString(A4[0]-15*mm,9*mm,str(doc.page));c.restoreState()
    document=SimpleDocTemplate(str(PDF_OUT),pagesize=A4,leftMargin=15*mm,rightMargin=15*mm,topMargin=14*mm,bottomMargin=17*mm,title=p["name"]+" - Executive CV",author=p["name"],subject=p["headline"],invariant=1)
    document.build(story,onFirstPage=page_footer,onLaterPages=page_footer,canvasmaker=partial(canvas.Canvas,invariant=1))

if __name__ == "__main__":
    generate_html()
    generate_pdf()
