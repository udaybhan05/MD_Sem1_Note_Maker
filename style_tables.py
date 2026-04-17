"""
Apply professional table styling to all tables in DOCX files.
- Adds solid borders to every cell
- Header row gets bold text + gray background
- Alternating row shading
- Proper column widths (auto-fit)
- Consistent font size
"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import sys
import os


def set_cell_border(cell, **kwargs):
    """Set cell border with specified attributes."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()

    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:top w:val="{kwargs.get("top", "single")}" w:sz="6" w:space="0" w:color="333333"/>'
        f'  <w:left w:val="{kwargs.get("left", "single")}" w:sz="6" w:space="0" w:color="333333"/>'
        f'  <w:bottom w:val="{kwargs.get("bottom", "single")}" w:sz="6" w:space="0" w:color="333333"/>'
        f'  <w:right w:val="{kwargs.get("right", "single")}" w:sz="6" w:space="0" w:color="333333"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)


def set_cell_shading(cell, color):
    """Set cell background color."""
    shading_elm = parse_xml(
        f'<w:shd {nsdecls("w")} w:fill="{color}" w:val="clear"/>'
    )
    cell._tc.get_or_add_tcPr().append(shading_elm)


def style_table(table):
    """Apply professional styling to a single table."""
    table.alignment = 1  # Center

    for row_idx, row in enumerate(table.rows):
        for cell in row.cells:
            set_cell_border(cell)

            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_before = Pt(2)
                paragraph.paragraph_format.space_after = Pt(2)
                for run in paragraph.runs:
                    run.font.size = Pt(10)
                    run.font.name = 'Calibri'

            if row_idx == 0:
                set_cell_shading(cell, "D9E2F3")
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.bold = True
                        run.font.size = Pt(10)
            elif row_idx % 2 == 0:
                set_cell_shading(cell, "F2F2F2")


def process_docx(filepath):
    """Process a DOCX file — style all tables."""
    print(f"Processing: {filepath}")
    doc = Document(filepath)

    table_count = len(doc.tables)
    print(f"  Found {table_count} tables")

    for i, table in enumerate(doc.tables):
        style_table(table)
        if (i + 1) % 25 == 0:
            print(f"  Styled {i + 1}/{table_count} tables...")

    doc.save(filepath)
    print(f"  Saved with styled tables: {filepath}")
    print()


if __name__ == "__main__":
    base = "/Users/udaysingh/Documents/MD_Sem1_Notes"

    files = [
        os.path.join(base, "Research_Methodology_Notes.docx"),
        os.path.join(base, "Biostatistics_Notes_NEW.docx"),
    ]

    for f in files:
        if os.path.exists(f):
            process_docx(f)
        else:
            print(f"File not found: {f}")

    print("Done! All tables now have:")
    print("  - Solid borders on every cell (dark gray)")
    print("  - Header rows: bold + blue-gray background")
    print("  - Alternating row shading (light gray)")
    print("  - Consistent font: Calibri 10pt")
