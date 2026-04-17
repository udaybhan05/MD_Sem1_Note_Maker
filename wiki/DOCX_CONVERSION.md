# DOCX Conversion — Markdown to Word Pipeline

## Overview

Converting Markdown notes to well-formatted DOCX is a 3-stage pipeline implemented in `convert_notes.py`. This document explains each stage and common issues.

## The Pipeline

```
Markdown (.md)
     │
     ▼
[Stage 1] Pre-process Markdown
     │   - Ensure blank lines around tables
     │   - Fix common formatting issues
     ▼
[Stage 2] Pandoc Conversion
     │   - markdown+pipe_tables+grid_tables+hard_line_breaks
     │   - Generates basic DOCX with TOC
     ▼
[Stage 3] python-docx Post-processing
     │   - Table borders (solid dark gray, every cell)
     │   - Header rows (bold + blue-gray background)
     │   - Alternating row shading
     │   - Full-width tables (100% page width)
     │   - Cell padding & font consistency (Calibri 10pt)
     │   - Paragraph line spacing
     ▼
Final DOCX (.docx)
```

---

## Stage 1: Markdown Pre-processing

**Function:** `preprocess_markdown(input_path, output_path)`

This stage prepares the Markdown for better pandoc conversion:
- Ensures blank lines before and after table blocks
- Adds trailing spaces where line breaks are intended
- Fixes edge cases that cause pandoc to merge lines

**Output:** Temporary `_temp.md` file (deleted after conversion)

---

## Stage 2: Pandoc Conversion

**Command used:**
```bash
pandoc input.md -o output.docx \
  --from markdown+pipe_tables+grid_tables+hard_line_breaks+lists_without_preceding_blankline \
  --to docx \
  --standalone \
  --toc --toc-depth=3 \
  --resource-path /Users/udaysingh/Documents/MD_Sem1_Notes \
  --metadata title="Title Here"
```

### Key pandoc extensions:
| Extension | Why it's needed |
|-----------|----------------|
| `pipe_tables` | Recognizes `| col1 | col2 |` table syntax |
| `grid_tables` | Recognizes grid-based tables (rarely used here) |
| `hard_line_breaks` | **CRITICAL** — Every newline in MD becomes a line break in DOCX |
| `lists_without_preceding_blankline` | Allows lists right after paragraphs |

### Why `hard_line_breaks` matters:
Without this extension, pandoc treats single newlines as spaces and only creates line breaks for double newlines or trailing spaces. With this extension, EVERY newline in the source Markdown becomes a `<w:br/>` in the DOCX — preserving the exact visual layout.

### `--resource-path`:
Must point to the project root so that `images/filename.png` references resolve correctly and images are embedded in the DOCX.

---

## Stage 3: python-docx Post-processing

**Function:** `style_docx(docx_path)`

After pandoc creates the basic DOCX, this stage applies professional styling:

### Table Styling
1. **Borders:** Solid dark gray (#333333) borders on every cell (top, bottom, left, right)
2. **Table-level borders:** Including `insideH` and `insideV` for internal gridlines
3. **Header row:** First row gets bold text + blue-gray background (#D6E4F0)
4. **Alternating shading:** Even rows get light gray (#F2F2F2) background
5. **Width:** Tables are set to 100% page width (using `w:tblW` with `pct` type = 5000)
6. **Cell padding:** Consistent margins (top=40, bottom=40, left=80, right=80 twips)
7. **Font:** Calibri 10pt throughout all table cells

### Paragraph Styling
- Line spacing set for readability in body text

### Statistics
- Research Methodology: ~147 tables processed
- Biostatistics: ~107 tables processed

---

## How to Run

```bash
cd /Users/udaysingh/Documents/MD_Sem1_Notes
source pdf_env/bin/activate
python convert_notes.py
```

**Expected output:**
```
Processing: Research_Methodology_Notes.md
  Pre-processed: ...Research_Methodology_Notes_temp.md
  Pandoc conversion done: ...Research_Methodology_Notes.docx
  Found 147 tables to style
  Styled and saved: ...Research_Methodology_Notes.docx
DONE: Research_Methodology_Notes.docx

Processing: Biostatistics_Notes.md
  ...
DONE: Biostatistics_Notes_NEW.docx
```

---

## File Mapping

| Input Markdown | Output DOCX | Title |
|---------------|-------------|-------|
| `Research_Methodology_Notes.md` | `Research_Methodology_Notes.docx` | Research Methodology — Master Notes |
| `Biostatistics_Notes.md` | `Biostatistics_Notes_NEW.docx` | Biostatistics — Master Notes |

**Note:** The Biostatistics output is named `_NEW.docx` to distinguish from an earlier version (`Biostatistics_Notes.docx`) that used a different conversion method.

---

## Common Issues & Fixes

| Issue | Cause | Fix |
|-------|-------|-----|
| Text running together (no line breaks) | Missing `hard_line_breaks` extension | Ensure pandoc command includes `+hard_line_breaks` |
| Tables without borders | Pandoc doesn't apply borders by default | Run `style_docx()` post-processing (in convert_notes.py) |
| Tables too narrow | Default pandoc table width | `style_docx()` forces 100% page width |
| Images not showing | `--resource-path` not set | Set to project root directory |
| Revision boxes not formatted | Were written as plain text, not tables | Convert to Markdown table format in .md file |
| Unicode/emoji in DOCX look wrong | Font doesn't support the characters | Use text-only formatting; avoid emoji in final DOCX |
| Slow conversion | Large files with many tables | Normal — ~5 seconds for both files |

---

## Modifying the Pipeline

### To change table styling:
Edit the `style_docx()` function in `convert_notes.py`:
- `set_cell_border()` — controls border color and width
- `set_cell_shading()` — controls background fill color
- Header detection: currently treats first row of every table as header

### To add new pandoc extensions:
Edit the `convert_with_pandoc()` function — modify the `--from` argument.

### To change output paths:
Edit the `main()` function's `files` list.

---

## Dependencies

- `pandoc` (system tool) — must be installed via brew/apt
- `python-docx` (Python package) — must be in virtual environment
- Both are required. Pandoc does the heavy Markdown parsing; python-docx does the fine-grained styling that pandoc cannot.
