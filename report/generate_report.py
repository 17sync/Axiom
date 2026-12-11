"""Generate the academic report after installing approved document tools.

This script is supplied for the partner because the current restricted environment
has no Python runtime or document-generation library. It is intentionally not run
here. The suggested workflow is:

    python report/generate_report.py

Requirements for the partner's document workstation:
    - Python 3
    - python-docx (for DOCX creation)
    - LibreOffice/soffice (for PDF conversion)

Installations are the partner's responsibility and must follow the course/
environment policy. This script does not run Axiom, initialize its database, or
execute its tests.
"""

from pathlib import Path
import shutil
import subprocess


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "report" / "report-source.md"
DOCX = ROOT / "report" / "Axiom_Project_Report.docx"
PDF = ROOT / "report" / "Axiom_Project_Report.pdf"


def require_tools():
    if shutil.which("soffice") is None and shutil.which("libreoffice") is None:
        raise SystemExit("LibreOffice/soffice is required for PDF conversion.")
    try:
        import docx  # noqa: F401
    except ImportError as error:
        raise SystemExit("python-docx is required for DOCX generation.") from error


def add_markdown_document(document, source):
    """Convert the report's headings, paragraphs, tables, and code blocks.

    This intentionally small converter handles the report source structure. A
    partner may replace it with Pandoc or a department-approved template if the
    final typography requires more control.
    """
    from docx.enum.style import WD_STYLE_TYPE
    from docx.shared import Inches, Pt, RGBColor
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    styles = document.styles
    normal = styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(8)
    for name, size in (("Title", 20), ("Heading 1", 16), ("Heading 2", 14), ("Heading 3", 12)):
        style = styles[name]
        style.font.name = "Times New Roman"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor(0, 0, 0)
    code_style = styles.add_style("Axiom Code", WD_STYLE_TYPE.PARAGRAPH)
    code_style.font.name = "Courier New"
    code_style.font.size = Pt(9)
    code_style.font.color.rgb = RGBColor(0, 0, 0)

    section = document.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.85)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)

    footer = section.footer.paragraphs[0]
    footer.alignment = 2
    footer_run = footer.add_run("Page ")
    field_begin = OxmlElement("w:fldChar")
    field_begin.set(qn("w:fldCharType"), "begin")
    field_code = OxmlElement("w:instrText")
    field_code.set(qn("xml:space"), "preserve")
    field_code.text = "PAGE"
    field_end = OxmlElement("w:fldChar")
    field_end.set(qn("w:fldCharType"), "end")
    footer_run._r.append(field_begin)
    footer_run._r.append(field_code)
    footer_run._r.append(field_end)

    def shade_cell(cell, fill):
        properties = cell._tc.get_or_add_tcPr()
        shading = OxmlElement("w:shd")
        shading.set(qn("w:fill"), fill)
        properties.append(shading)

    def add_table(rows):
        table = document.add_table(rows=1, cols=len(rows[0]))
        table.style = "Table Grid"
        for index, value in enumerate(rows[0]):
            cell = table.rows[0].cells[index]
            cell.text = value.strip()
            shade_cell(cell, "E7E7E7")
        for row in rows[2:]:
            cells = table.add_row().cells
            for index, value in enumerate(row):
                cells[index].text = value.strip()
                if len(table.rows) % 2 == 0:
                    shade_cell(cells[index], "F5F5F5")
        document.add_paragraph()

    in_code = False
    code_lines = []
    table_rows = []
    for raw in source.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if line.startswith("```"):
            if table_rows:
                add_table(table_rows)
                table_rows = []
            if in_code:
                document.add_paragraph("\n".join(code_lines), style="Axiom Code")
                code_lines = []
            in_code = not in_code
            continue
        if in_code:
            code_lines.append(line)
            continue
        if line.startswith("|"):
            table_rows.append([part.strip() for part in line.strip("|").split("|")])
            continue
        if table_rows:
            add_table(table_rows)
            table_rows = []
        if not line:
            continue
        if line.startswith("# "):
            document.add_heading(line[2:], level=0)
        elif line.startswith("## "):
            if line.startswith("## Chapter"):
                document.add_page_break()
            document.add_heading(line[3:], level=1)
        elif line.startswith("### "):
            document.add_heading(line[4:], level=2)
        elif line.startswith("#### "):
            document.add_heading(line[5:], level=3)
        elif line.startswith("- "):
            document.add_paragraph(line[2:], style="List Bullet")
        elif line.startswith("---"):
            document.add_paragraph("―" * 70)
        elif line.startswith("> "):
            document.add_paragraph(line[2:])
        else:
            document.add_paragraph(line)
    if table_rows:
        add_table(table_rows)


def main():
    require_tools()
    from docx import Document

    document = Document()
    add_markdown_document(document, SOURCE)
    document.save(DOCX)
    office = shutil.which("soffice") or shutil.which("libreoffice")
    subprocess.run([office, "--headless", "--convert-to", "pdf", "--outdir", str(DOCX.parent), str(DOCX)], check=True)
    generated_pdf = DOCX.with_suffix(".pdf")
    if generated_pdf != PDF and generated_pdf.exists():
        generated_pdf.replace(PDF)
    print(f"Created {DOCX}")
    print(f"Created {PDF}")


if __name__ == "__main__":
    main()
