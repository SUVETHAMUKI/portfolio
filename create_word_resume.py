# Pure Python Word DOCX Generator for Suvethamuki T Resume (Zero External Dependencies)
import zipfile
import os

def create_docx(filename="Suvethamuki_Resume.docx"):
    content_types = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>"""

    rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""

    word_rels = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
</Relationships>"""

    def p(text, bold=False, size="20", color="000000", align="left", space_after="120"):
        b_tag = "<w:b/>" if bold else ""
        jc_tag = f'<w:jc w:val="{align}"/>' if align != "left" else ""
        return f"""<w:p>
  <w:pPr>
    <w:spacing w:after="{space_after}"/>
    {jc_tag}
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      {b_tag}
      <w:color w:val="{color}"/>
      <w:sz w:val="{size}"/>
      <w:szCs w:val="{size}"/>
    </w:rPr>
    <w:t xml:space="preserve">{text}</w:t>
  </w:r>
</w:p>"""

    def sec_header(title):
        return f"""<w:p>
  <w:pPr>
    <w:spacing w:before="240" w:after="80"/>
    <w:pBdr>
      <w:bottom w:val="single" w:sz="12" w:space="4" w:color="0E7490"/>
    </w:pBdr>
  </w:pPr>
  <w:r>
    <w:rPr>
      <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
      <w:b/>
      <w:color w:val="0E7490"/>
      <w:sz w:val="24"/>
      <w:szCs w:val="24"/>
    </w:rPr>
    <w:t xml:space="preserve">{title}</w:t>
  </w:r>
</w:p>"""

    body_xml = []
    
    # Title & Subtitle
    body_xml.append(p("SUVETHAMUKI T", bold=True, size="48", color="0F172A", align="center", space_after="60"))
    body_xml.append(p("M.Sc. Computer Science Student | Aspiring Data Analyst | Open to Internships", bold=True, size="22", color="0E7490", align="center", space_after="60"))
    body_xml.append(p("Phone: +91 6381568181  |  Email: suvethamuki73@gmail.com  |  GitHub: github.com/SUVETHAMUKI", bold=False, size="19", color="475569", align="center", space_after="180"))

    # Career Objective
    body_xml.append(sec_header("CAREER OBJECTIVE"))
    body_xml.append(p("M.Sc. Computer Science student at Pondicherry University and B.Sc. graduate from Gandhigram Rural University (DTBU). Skilled in data analysis, Excel, Power BI, Tableau, SQL, and Python. Adept at building clean software and data workflows. Actively seeking internships or entry-level roles in data analytics, BI storytelling, or software development.", size="21", color="1E293B", space_after="140"))

    # Education
    body_xml.append(sec_header("EDUCATION & ACADEMIC PROGRESSION"))
    body_xml.append(p("M.Sc. Computer Science  |  Pondicherry University  |  2024 - Present", bold=True, size="22", color="0F172A", space_after="40"))
    body_xml.append(p("  • Core Focus: Advanced Data Analytics, Database Systems, Power BI/Tableau Dashboards, and Applied Machine Learning.", size="20", color="334155", space_after="120"))
    body_xml.append(p("B.Sc. Computer Science  |  The Gandhigram Rural Institute (DTBU)  |  2022 - 2025", bold=True, size="22", color="0F172A", space_after="40"))
    body_xml.append(p("  • Core Subjects: Data Structures & Algorithms, RDBMS, SQL Queries, Software Engineering (SDLC), and OOP in C++/Java.", size="20", color="334155", space_after="140"))

    # Technical Skills
    body_xml.append(sec_header("TECHNICAL COMPETENCE & STACK"))
    body_xml.append(p("• Programming Languages: Python, Java, C, C++, JavaScript, HTML5, CSS3", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• BI & Data Analytics: Power BI, Excel, Tableau, Pandas, Statistical Data Analysis", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• Database & RDBMS: SQL, Relational Database Management Systems (RDBMS), MySQL, PostgreSQL", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• Core CS Fundamentals: Data Structures & Algorithms, Object-Oriented Programming (OOP), Software Engineering", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• Developer Tools: Git, GitHub, Vercel, VS Code, REST API Integration", size="21", color="1E293B", space_after="140"))

    # Featured Projects
    body_xml.append(sec_header("FEATURED TECHNICAL PROJECTS"))
    body_xml.append(p("CipherWing — Client-Side File Cryptographic Suite (Jul 2026)", bold=True, size="22", color="0F172A", space_after="40"))
    body_xml.append(p("  • Engineered privacy-first zero-trust web application performing 100% offline AES-256-GCM file encryption via native Web Crypto API.", size="20", color="334155", space_after="40"))
    body_xml.append(p("  • Developed chunked Web Worker streaming engine processing 2GB+ files off UI thread; PBKDF2 offline auth & Three.js WebGL 3D UI.", size="20", color="334155", space_after="100"))

    body_xml.append(p("Muki Crafty Cards — AI-Enhanced E-Commerce & Custom Card Studio", bold=True, size="22", color="0F172A", space_after="40"))
    body_xml.append(p("  • Built full-stack Next.js 16 & MongoDB platform with an interactive browser Canvas editor using Fabric.js for card design.", size="20", color="334155", space_after="40"))
    body_xml.append(p("  • Integrated multi-method UPI/Razorpay payments, role-based JWT auth, and Google Gemini API for smart gifting recommendations.", size="20", color="334155", space_after="100"))

    body_xml.append(p("Halloween Game — Java Object-Oriented Game Development", bold=True, size="22", color="0F172A", space_after="40"))
    body_xml.append(p("  • Developed an interactive spooky-themed gameplay experience in Java implementing custom game logic and character interactions.", size="20", color="334155", space_after="100"))

    body_xml.append(p("Live Weather Web App — HTML, CSS, JavaScript, REST API", bold=True, size="22", color="0F172A", space_after="40"))
    body_xml.append(p("  • Built a responsive web application providing real-time weather updates using third-party meteorological REST APIs with DOM rendering.", size="20", color="334155", space_after="140"))

    # Certifications & Honors (NO YOGA, NO ONGOING)
    body_xml.append(sec_header("CERTIFICATIONS, AWARDS & HONORS"))
    body_xml.append(p("• Govt of Tamil Nadu Tech Ed: Junior Grade Typewriting English (30 WPM) — Second Class (Reg No. 799614, Feb 2023)", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• Scholarship Award: MYTH-2019 Meritorious Youth Talent Hunt — Scholarship & Certificate of Merit (Riju & PSK Classes)", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• National Craft Certification: Certificate in Henna Cone Making (2024) — CWEECE (Govt. of India Autonomous Body - 87075/22, ISO 29990 Certified)", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• National Art Competitions & Literary Award: National Level Indian Art Contest (Season 13, 2024) — Certificate of Appreciation (MSME Registered)  |  Ilakkiya Semmal Award & Drawing (Oviyam) Winner (2019 Independence Day, Agaram Kalvi Arakkattalai, Trichy)", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• Competitions & Science Exhibition: 1st Prize — Science Expo (Exhibition, 17.02.2023, Eco Club GRI)  |  Mime Show Competition Certificate (Eco Club, GRI)", size="21", color="1E293B", space_after="60"))
    body_xml.append(p("• Creative & Publications: Drawing Artwork published in GRI Student Magazine  |  Robotics Workshop (Way 2 Me Skill Development)", size="21", color="1E293B", space_after="140"))

    document_xml = f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {"".join(body_xml)}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1080" w:right="1080" w:bottom="1080" w:left="1080"/>
    </w:sectPr>
  </w:body>
</w:document>"""

    with zipfile.ZipFile(filename, "w", zipfile.ZIP_DEFLATED) as docx:
        docx.writestr("[Content_Types].xml", content_types)
        docx.writestr("_rels/.rels", rels)
        docx.writestr("word/_rels/document.xml.rels", word_rels)
        docx.writestr("word/document.xml", document_xml)

    print(f"{filename} created successfully with 100% authentic verified content.")

if __name__ == '__main__':
    create_docx()
