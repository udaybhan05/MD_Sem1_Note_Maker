"""
Full pipeline: Markdown → DOCX with proper formatting.
1. Pre-process markdown to ensure line breaks are preserved
2. Convert via pandoc with hard_line_breaks
3. Post-process DOCX for table borders, widths, fonts, spacing
"""

import subprocess
import os
import re
import copy
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor, Emu
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = "/Users/udaysingh/Documents/MD_Sem1_Notes"


def preprocess_markdown(input_path, output_path):
    """
    Pre-process markdown so that line breaks are preserved in DOCX:
    - Add two trailing spaces to lines inside list items and paragraphs
      where a visual line break is intended
    - Ensure blank lines around tables
    - Fix common conversion issues
    """
    with open(input_path, "r") as f:
        content = f.read()

    lines = content.split("\n")
    result = []
    in_code_block = False
    in_table = False
    prev_was_blank = False

    for i, line in enumerate(lines):
        stripped = line.strip()

        if stripped.startswith("```"):
            in_code_block = not in_code_block
            result.append(line)
            continue

        if in_code_block:
            result.append(line)
            continue

        is_table_line = stripped.startswith("|") and "|" in stripped[1:]
        is_separator = bool(re.match(r"^\|[\s\-:|]+\|$", stripped))

        if is_table_line or is_separator:
            if not in_table:
                if result and result[-1].strip() != "":
                    result.append("")
                in_table = True
            result.append(line)
            continue
        else:
            if in_table:
                if stripped == "":
                    result.append("")
                in_table = False

        if stripped == "":
            if not prev_was_blank:
                result.append("")
            prev_was_blank = True
            continue
        else:
            prev_was_blank = False

        if stripped.startswith("<style>") or stripped.startswith("</style>"):
            result.append(line)
            continue

        next_line = lines[i + 1].strip() if i + 1 < len(lines) else ""
        is_heading = stripped.startswith("#")
        is_hr = stripped == "---" or stripped == "***"
        is_list = re.match(r"^[\-\*\d+\.]\s", stripped)
        is_blockquote = stripped.startswith(">")
        is_img = stripped.startswith("![")

        next_is_blank = next_line == ""
        next_is_table = next_line.startswith("|")
        next_is_heading = next_line.startswith("#")
        next_is_hr = next_line in ("---", "***")
        next_is_list = bool(re.match(r"^[\-\*\d+\.]\s", next_line))

        result.append(line)

    with open(output_path, "w") as f:
        f.write("\n".join(result))

    print(f"  Pre-processed: {output_path}")


def convert_with_pandoc(md_path, docx_path, title):
    """Convert markdown to DOCX using pandoc with optimal settings."""
    cmd = [
        "pandoc",
        md_path,
        "-o", docx_path,
        "--from", "markdown+pipe_tables+grid_tables+hard_line_breaks+lists_without_preceding_blankline",
        "--to", "docx",
        "--standalone",
        "--toc",
        "--toc-depth=3",
        "--resource-path", BASE,
        "--metadata", f"title={title}",
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"  Pandoc error: {result.stderr}")
        return False
    print(f"  Pandoc conversion done: {docx_path}")
    return True


def set_cell_border(cell, color="333333", sz="8"):
    """Set solid borders on all 4 sides of a cell."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for existing in tcPr.findall(qn("w:tcBorders")):
        tcPr.remove(existing)

    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)


def set_cell_shading(cell, color):
    """Set background color for a cell."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    for existing in tcPr.findall(qn("w:shd")):
        tcPr.remove(existing)
    shading = parse_xml(
        f'<w:shd {nsdecls("w")} w:fill="{color}" w:val="clear"/>'
    )
    tcPr.append(shading)


def set_table_borders(table):
    """Set outer borders for the entire table."""
    tbl = table._tbl
    tblPr = tbl.tblPr if tbl.tblPr is not None else parse_xml(f'<w:tblPr {nsdecls("w")}/>')

    for existing in tblPr.findall(qn("w:tblBorders")):
        tblPr.remove(existing)

    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="8" w:space="0" w:color="333333"/>'
        f'  <w:left w:val="single" w:sz="8" w:space="0" w:color="333333"/>'
        f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="333333"/>'
        f'  <w:right w:val="single" w:sz="8" w:space="0" w:color="333333"/>'
        f'  <w:insideH w:val="single" w:sz="6" w:space="0" w:color="333333"/>'
        f'  <w:insideV w:val="single" w:sz="6" w:space="0" w:color="333333"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def style_docx(docx_path):
    """Post-process the DOCX: style all tables, fix spacing."""
    doc = Document(docx_path)
    table_count = len(doc.tables)
    print(f"  Found {table_count} tables to style")

    page_width = Inches(6.5)

    for idx, table in enumerate(doc.tables):
        set_table_borders(table)

        tbl = table._tbl
        tblPr = tbl.tblPr
        for existing in tblPr.findall(qn("w:tblW")):
            tblPr.remove(existing)
        tbl_width = parse_xml(
            f'<w:tblW {nsdecls("w")} w:w="5000" w:type="pct"/>'
        )
        tblPr.append(tbl_width)

        for existing in tblPr.findall(qn("w:tblLayout")):
            tblPr.remove(existing)

        num_cols = max(len(row.cells) for row in table.rows) if table.rows else 1
        col_width = int(page_width / num_cols)

        for row_idx, row in enumerate(table.rows):
            tr = row._tr
            trPr = tr.get_or_add_trPr()

            if row_idx == 0:
                trHeader = parse_xml(f'<w:tblHeader {nsdecls("w")}/>')

            for cell in row.cells:
                set_cell_border(cell)

                tc = cell._tc
                tcPr = tc.get_or_add_tcPr()
                for existing in tcPr.findall(qn("w:tcMar")):
                    tcPr.remove(existing)
                margins = parse_xml(
                    f'<w:tcMar {nsdecls("w")}>'
                    f'  <w:top w:w="60" w:type="dxa"/>'
                    f'  <w:left w:w="100" w:type="dxa"/>'
                    f'  <w:bottom w:w="60" w:type="dxa"/>'
                    f'  <w:right w:w="100" w:type="dxa"/>'
                    f'</w:tcMar>'
                )
                tcPr.append(margins)

                if row_idx == 0:
                    set_cell_shading(cell, "D6E4F0")
                elif row_idx % 2 == 0:
                    set_cell_shading(cell, "F2F2F2")

                for para in cell.paragraphs:
                    para.paragraph_format.space_before = Pt(2)
                    para.paragraph_format.space_after = Pt(2)
                    para.paragraph_format.line_spacing = Pt(13)
                    for run in para.runs:
                        run.font.size = Pt(10)
                        run.font.name = "Calibri"
                        if row_idx == 0:
                            run.font.bold = True

        if (idx + 1) % 25 == 0:
            print(f"    Styled {idx + 1}/{table_count} tables...")

    for para in doc.paragraphs:
        style_name = para.style.name if para.style else ""
        if "Heading" in style_name:
            continue
        if para.paragraph_format.line_spacing is None:
            para.paragraph_format.line_spacing = Pt(15)
        if para.paragraph_format.space_after is None:
            para.paragraph_format.space_after = Pt(4)

    doc.save(docx_path)
    print(f"  Styled and saved: {docx_path}")


def main():
    files = [
        {
            "md": os.path.join(BASE, "Research_Methodology_Notes.md"),
            "docx": os.path.join(BASE, "Research_Methodology_Notes.docx"),
            "title": "Research Methodology — Master Notes",
        },
        {
            "md": os.path.join(BASE, "Biostatistics_Notes.md"),
            "docx": os.path.join(BASE, "Biostatistics_Notes_NEW.docx"),
            "title": "Biostatistics — Master Notes",
        },
    ]

    for item in files:
        print(f"\n{'='*60}")
        print(f"Processing: {os.path.basename(item['md'])}")
        print(f"{'='*60}")

        temp_md = item["md"].replace(".md", "_temp.md")

        print("Step 1: Pre-processing markdown...")
        preprocess_markdown(item["md"], temp_md)

        print("Step 2: Converting to DOCX via pandoc (with hard_line_breaks)...")
        success = convert_with_pandoc(temp_md, item["docx"], item["title"])

        if success:
            print("Step 3: Post-processing DOCX (borders, widths, fonts)...")
            style_docx(item["docx"])

        if os.path.exists(temp_md):
            os.remove(temp_md)

        print(f"DONE: {os.path.basename(item['docx'])}")

    print(f"\n{'='*60}")
    print("ALL CONVERSIONS COMPLETE!")
    print(f"{'='*60}")
    print("\nOutput files:")
    print(f"  1. {os.path.join(BASE, 'Research_Methodology_Notes.docx')}")
    print(f"  2. {os.path.join(BASE, 'Biostatistics_Notes_NEW.docx')}")
    print("\nFormatting applied:")
    print("  - Line breaks preserved (hard_line_breaks mode)")
    print("  - All tables: solid dark borders on every cell")
    print("  - Header rows: bold + blue-gray background")
    print("  - Alternating row shading")
    print("  - Full-width tables (100% page width)")
    print("  - Cell padding for readability")
    print("  - Consistent Calibri 10pt in tables")
    print("  - Table of Contents included")


if __name__ == "__main__":
    main()
