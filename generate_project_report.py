from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.sax.saxutils import escape


OUT = Path("AI_Timetable_Scheduler_Report.docx")


def p(text="", style=None, bold=False, align=None):
    props = []
    if style:
        props.append(f'<w:pStyle w:val="{style}"/>')
    if align:
        props.append(f'<w:jc w:val="{align}"/>')
    ppr = f"<w:pPr>{''.join(props)}</w:pPr>" if props else ""
    rpr = "<w:rPr><w:b/></w:rPr>" if bold else ""
    return f"<w:p>{ppr}<w:r>{rpr}<w:t>{escape(text)}</w:t></w:r></w:p>"


def bullet(text):
    return (
        '<w:p><w:pPr><w:pStyle w:val="ListBullet"/></w:pPr>'
        f"<w:r><w:t>{escape(text)}</w:t></w:r></w:p>"
    )


def page_break():
    return '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'


def table(rows):
    xml = [
        '<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/>'
        '<w:tblW w:w="0" w:type="auto"/></w:tblPr>'
    ]
    for row in rows:
        xml.append("<w:tr>")
        for cell in row:
            xml.append(
                "<w:tc><w:tcPr><w:tcW w:w=\"2400\" w:type=\"dxa\"/></w:tcPr>"
                f"{p(str(cell))}</w:tc>"
            )
        xml.append("</w:tr>")
    xml.append("</w:tbl>")
    return "".join(xml)


def styles_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
    <w:rPr><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Title">
    <w:name w:val="Title"/>
    <w:pPr><w:jc w:val="center"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="36"/><w:szCs w:val="36"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Subtitle">
    <w:name w:val="Subtitle"/>
    <w:pPr><w:jc w:val="center"/></w:pPr>
    <w:rPr><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:rPr><w:b/><w:sz w:val="30"/><w:szCs w:val="30"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:rPr><w:b/><w:sz w:val="26"/><w:szCs w:val="26"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="ListBullet">
    <w:name w:val="List Bullet"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr>
  </w:style>
  <w:style w:type="table" w:styleId="TableGrid">
    <w:name w:val="Table Grid"/>
    <w:tblPr>
      <w:tblBorders>
        <w:top w:val="single" w:sz="4" w:space="0" w:color="808080"/>
        <w:left w:val="single" w:sz="4" w:space="0" w:color="808080"/>
        <w:bottom w:val="single" w:sz="4" w:space="0" w:color="808080"/>
        <w:right w:val="single" w:sz="4" w:space="0" w:color="808080"/>
        <w:insideH w:val="single" w:sz="4" w:space="0" w:color="808080"/>
        <w:insideV w:val="single" w:sz="4" w:space="0" w:color="808080"/>
      </w:tblBorders>
    </w:tblPr>
  </w:style>
</w:styles>"""


def document_xml():
    body = []
    body.append(p("AI Timetable Scheduler", "Title"))
    body.append(p("Professional Project Report", "Subtitle"))
    body.append(p("Constraint Satisfaction Problem Based University Timetable Management System", align="center"))
    body.append(p("Course Project / Viva Report", align="center"))
    body.append(p(""))
    body.append(p("Group Members", "Heading1"))
    body.append(table([
        ["Name", "Registration Number"],
        ["Hassan Bahaar", "F2023266769"],
        ["M.Anees Akram", "F2023266024"],
        ["Burhan Ahmad", "F2023266442"],
        ["", ""],
        ["", ""],
    ]))
    body.append(page_break())

    body.append(p("Abstract", "Heading1"))
    body.append(p(
        "AI Timetable Scheduler is a web-based university timetable scheduling system. "
        "The project manages universities, departments, teachers, rooms, sections, and subjects, "
        "then generates a timetable by applying Constraint Satisfaction Problem concepts. "
        "The system validates resource availability and scheduling rules before assigning classes."
    ))

    body.append(p("Project Objectives", "Heading1"))
    for item in [
        "Automate university timetable generation.",
        "Avoid teacher, room, and section clashes.",
        "Validate room capacity and room type constraints.",
        "Provide a web interface for university data management.",
        "Store all project data persistently in a JSON file.",
        "Allow timetable viewing, filtering, statistics, and CSV export.",
    ]:
        body.append(bullet(item))

    body.append(p("Technologies Used", "Heading1"))
    body.append(table([
        ["Layer", "Technology"],
        ["Backend", "Python"],
        ["Web Framework", "Flask"],
        ["API Support", "Flask-CORS"],
        ["Template Engine", "Jinja2"],
        ["Frontend", "HTML, CSS, Bootstrap 5, Vanilla JavaScript"],
        ["Icons", "Font Awesome"],
        ["Data Storage", "JSON file: universities.json"],
        ["AI Technique", "CSP based scheduling and constraint checking"],
    ]))

    body.append(p("System Modules", "Heading1"))
    body.append(table([
        ["File / Module", "Purpose"],
        ["app.py", "Main Flask application, routes, API endpoints, CSV import/export, and page rendering."],
        ["university_manager.py", "Data management layer for reading/writing universities.json."],
        ["scheduler_v2.py", "Current web scheduling engine used by the Flask application."],
        ["constraint_engine.py", "Constraint validation using predicate-style IF-THEN checks."],
        ["scheduler.py", "Console scheduler containing random scheduling and recursive CSP backtracking implementation."],
        ["advanced_algorithms.py", "Educational templates for future algorithms such as genetic algorithm, simulated annealing, tabu search, and ant colony optimization."],
        ["templates/", "Frontend HTML pages rendered with Jinja2."],
        ["universities.json", "Persistent storage for all university data, timetable, and statistics."],
    ]))

    body.append(p("Algorithm Overview", "Heading1"))
    body.append(p(
        "The current web scheduler uses a Randomized Greedy CSP Scheduling approach. "
        "For each section-subject task, the scheduler generates possible day, time slot, and room combinations, "
        "shuffles them for variety, checks constraints, and assigns the first valid option. "
        "If no valid option is found, that class is counted as failed."
    ))
    body.append(p("Important Clarification", "Heading2"))
    body.append(p(
        "The web method is named generate_csp_backtracking_schedule(), but its current implementation is best described "
        "as Randomized Greedy CSP Scheduling with Constraint Checking. A separate recursive backtracking implementation "
        "with MRV and LCV heuristics exists in scheduler.py for the console scheduler."
    ))

    body.append(p("Implemented Algorithms and Techniques", "Heading1"))
    for item in [
        "Random Scheduling: baseline algorithm in scheduler.py.",
        "CSP Constraint Checking: validates each possible assignment before scheduling.",
        "Randomized Greedy CSP Scheduling: current web scheduling engine in scheduler_v2.py.",
        "Recursive CSP Backtracking: implemented in scheduler.py through BacktrackingScheduler.",
        "MRV Heuristic: selects the most constrained variable first in the console backtracking solver.",
        "LCV Heuristic: orders values by least conflict impact in the console backtracking solver.",
        "Predicate Logic Style Constraints: IF-THEN validation rules in constraint_engine.py.",
    ]:
        body.append(bullet(item))

    body.append(p("Constraints Implemented", "Heading1"))
    body.append(table([
        ["Constraint", "Description"],
        ["Department Isolation", "Teacher should use rooms belonging to the required department."],
        ["Room Capacity", "Room capacity must be enough for the section's student count."],
        ["Room Type", "Lab subjects require lab rooms; lectures can use suitable lecture rooms."],
        ["Teacher Availability", "A teacher cannot teach two classes at the same time."],
        ["Room Conflict", "A room cannot be assigned to two classes at the same time."],
        ["Section Conflict", "A section cannot attend two classes at the same time."],
    ]))

    body.append(p("Core Workflow", "Heading1"))
    for item in [
        "User manages university data through the web interface.",
        "Data is saved in universities.json through university_manager.py.",
        "User clicks Generate Timetable on the schedule page.",
        "The Flask API endpoint calls the scheduler method.",
        "Scheduler builds class tasks and possible assignments.",
        "Constraint engine validates each assignment.",
        "Valid classes are saved into the timetable, while impossible assignments are counted as failed.",
        "Generated timetable and statistics are saved back into universities.json.",
    ]:
        body.append(bullet(item))

    body.append(p("Result Explanation", "Heading1"))
    body.append(p(
        "If the system shows a result such as 38 scheduled, 12 failed, and 76% completion rate, "
        "it means the system successfully placed 38 classes while 12 classes could not be placed under the current constraints. "
        "A failed class is not an application error; it means no valid teacher-room-section-time combination was found."
    ))

    body.append(p("Why Classes May Fail", "Heading2"))
    for item in [
        "No teacher assigned to the subject.",
        "Teacher is already busy in the selected time slot.",
        "No room has enough capacity for the section.",
        "Lab subject does not have an available lab room.",
        "Room is already booked in the selected slot.",
        "Section already has another class in the same slot.",
        "Department isolation constraint prevents the room assignment.",
    ]:
        body.append(bullet(item))

    body.append(p("Features Implemented", "Heading1"))
    for item in [
        "University creation and management.",
        "Department, teacher, room, section, and subject CRUD operations.",
        "CSV import for university and academic data.",
        "Timetable generation from the web interface.",
        "Generated schedule viewing with filters.",
        "Section-wise timetable view.",
        "Free slots viewer for teachers, rooms, and sections.",
        "Scheduling statistics page.",
        "CSV download for full timetable and section timetable.",
    ]:
        body.append(bullet(item))

    body.append(p("Limitations", "Heading1"))
    for item in [
        "The current web scheduler is greedy and does not fully undo previous assignments during timetable generation.",
        "A* search is not implemented because timetable scheduling is modeled as a CSP, not a shortest-path problem.",
        "Data is stored in JSON rather than a relational database.",
        "Advanced optimization algorithms in advanced_algorithms.py are templates and not fully integrated into the web scheduler.",
    ]:
        body.append(bullet(item))

    body.append(p("Future Enhancements", "Heading1"))
    for item in [
        "Integrate the recursive CSP backtracking solver directly into the web scheduler.",
        "Add AC-3 constraint propagation for better pruning before search.",
        "Add soft constraints such as teacher preferences and balanced daily workload.",
        "Add Genetic Algorithm or Simulated Annealing for optimization.",
        "Add Tabu Search or Ant Colony Optimization for larger timetable datasets.",
        "Use a database such as MySQL or PostgreSQL instead of JSON for production use.",
        "Add authentication, role-based access, and audit logs.",
        "Add PDF/Excel export for generated timetables.",
        "Improve failed-class diagnostics by showing exact failed reasons on the UI.",
    ]:
        body.append(bullet(item))

    body.append(p("Conclusion", "Heading1"))
    body.append(p(
        "The AI Timetable Scheduler demonstrates practical use of CSP concepts for university timetable generation. "
        "It combines a Flask web interface, JSON-based persistence, constraint validation, and scheduling algorithms. "
        "The project is suitable for academic demonstration because it clearly shows how real-world scheduling problems can be represented "
        "as variables, domains, and constraints."
    ))

    body_xml = "".join(body)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {body_xml}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>"""


def content_types_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>"""


def rels_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""


def document_rels_xml():
    return """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
</Relationships>"""


def main():
    with ZipFile(OUT, "w", ZIP_DEFLATED) as docx:
        docx.writestr("[Content_Types].xml", content_types_xml())
        docx.writestr("_rels/.rels", rels_xml())
        docx.writestr("word/_rels/document.xml.rels", document_rels_xml())
        docx.writestr("word/document.xml", document_xml())
        docx.writestr("word/styles.xml", styles_xml())
    print(OUT.resolve())


if __name__ == "__main__":
    main()
