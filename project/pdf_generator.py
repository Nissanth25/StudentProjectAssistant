from __future__ import annotations

from io import BytesIO
from typing import Any, Dict, Iterable

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle


def _as_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item) for item in value]
    if value is None:
        return []
    return [str(value)]


def _add_heading(flowables: list[Any], styles, text: str) -> None:
    flowables.append(Paragraph(text, styles["Heading1"]))
    flowables.append(Spacer(1, 0.12 * inch))


def _add_subheading(flowables: list[Any], styles, text: str) -> None:
    flowables.append(Paragraph(text, styles["Heading2"]))
    flowables.append(Spacer(1, 0.08 * inch))


def _add_bullets(flowables: list[Any], styles, items: Iterable[str]) -> None:
    for item in items:
        flowables.append(Paragraph(f"• {item}", styles["BodyText"]))
        flowables.append(Spacer(1, 0.05 * inch))


def build_pdf_report(project_title: str, project_domain: str, project_description: str, generated: Dict[str, Any]) -> bytes:
    buffer = BytesIO()
    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch,
    )

    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="CenterTitle",
            parent=styles["Title"],
            alignment=TA_CENTER,
            textColor=colors.HexColor("#143d59"),
            fontSize=20,
            leading=24,
            spaceAfter=12,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CodeBlock",
            parent=styles["Code"],
            fontName="Courier",
            fontSize=8,
            leading=10,
            backColor=colors.HexColor("#f7f7f7"),
            borderPadding=6,
        )
    )

    story: list[Any] = []
    story.append(Paragraph("AI Final Year Project Mentor", styles["CenterTitle"]))
    story.append(Paragraph(project_title, styles["Heading1"]))
    story.append(Paragraph(f"Domain: {project_domain}", styles["BodyText"]))
    story.append(Spacer(1, 0.12 * inch))
    story.append(Paragraph(project_description, styles["BodyText"]))
    story.append(Spacer(1, 0.2 * inch))

    analysis = generated.get("project_analysis", {})
    _add_heading(story, styles, "Project Analysis")
    for label, key in [
        ("Objectives", "project_objectives"),
        ("Scope", "project_scope"),
        ("Modules", "project_modules"),
        ("Expected Outcomes", "expected_outcomes"),
    ]:
        _add_subheading(story, styles, label)
        _add_bullets(story, styles, _as_list(analysis.get(key)))

    _add_heading(story, styles, "IEEE SRS")
    ieee_srs = generated.get("ieee_srs", {})
    for section_name, section_value in ieee_srs.items():
        _add_subheading(story, styles, section_name)
        if isinstance(section_value, list):
            _add_bullets(story, styles, _as_list(section_value))
        else:
            story.append(Paragraph(str(section_value), styles["BodyText"]))
            story.append(Spacer(1, 0.08 * inch))

    _add_heading(story, styles, "UML Generator")
    uml = generated.get("uml", {})
    for diagram_name, diagram_data in uml.items():
        _add_subheading(story, styles, diagram_name)
        story.append(Paragraph(diagram_data.get("description", ""), styles["BodyText"]))
        story.append(Spacer(1, 0.05 * inch))
        story.append(Preformatted(diagram_data.get("plantuml", ""), styles["CodeBlock"]))
        story.append(Spacer(1, 0.1 * inch))

    _add_heading(story, styles, "Technology Recommendation")
    tech = generated.get("technology_recommendation", {})
    for label, items in tech.items():
        _add_subheading(story, styles, label)
        _add_bullets(story, styles, _as_list(items))

    _add_heading(story, styles, "12-Week Timeline")
    timeline = generated.get("timeline", [])
    table_data = [["Week", "Phase", "Task"]]
    for item in timeline:
        table_data.append([str(item.get("Week", "")), str(item.get("Phase", "")), str(item.get("Task", ""))])
    timeline_table = Table(table_data, colWidths=[0.6 * inch, 1.7 * inch, 4.4 * inch])
    timeline_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#143d59")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d0d7de")),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.HexColor("#eef4fb")]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("FONTSIZE", (0, 0), (-1, -1), 8.5),
            ]
        )
    )
    story.append(timeline_table)
    story.append(Spacer(1, 0.18 * inch))

    _add_heading(story, styles, "Documentation")
    documentation = generated.get("documentation", {})
    for label, value in documentation.items():
        _add_subheading(story, styles, label)
        if isinstance(value, list):
            _add_bullets(story, styles, _as_list(value))
        else:
            story.append(Paragraph(str(value), styles["BodyText"]))
            story.append(Spacer(1, 0.08 * inch))

    _add_heading(story, styles, "Viva Preparation")
    viva_items = generated.get("viva_preparation", [])
    for item in viva_items:
        story.append(Paragraph(f"<b>Q:</b> {item.get('question', '')}", styles["BodyText"]))
        story.append(Paragraph(f"<b>A:</b> {item.get('answer', '')}", styles["BodyText"]))
        story.append(Spacer(1, 0.08 * inch))

    document.build(story)
    return buffer.getvalue()