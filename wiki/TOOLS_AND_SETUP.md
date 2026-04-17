# Tools & Setup — Development Environment

## System Requirements

- **macOS** (tested on darwin 25.0.0) — should work on Linux too
- **Python 3.9+**
- **Tesseract OCR** (for reading scanned PDFs)
- **Pandoc** (for Markdown → DOCX conversion)
- **Cursor IDE** (or any editor with Markdown preview)

---

## Installation

### 1. Python Virtual Environment
```bash
cd /Users/udaysingh/Documents/MD_Sem1_Notes
python3 -m venv pdf_env
source pdf_env/bin/activate
```

### 2. Python Dependencies
```bash
pip install pymupdf pytesseract Pillow python-docx
```

| Package | Version | Purpose |
|---------|---------|---------|
| `pymupdf` (fitz) | Latest | PDF manipulation, page extraction |
| `pytesseract` | Latest | OCR engine interface |
| `Pillow` (PIL) | Latest | Image processing for OCR |
| `python-docx` | Latest | Programmatic DOCX creation and styling |

### 3. System Tools (macOS)
```bash
brew install tesseract pandoc
```

| Tool | Purpose |
|------|---------|
| `tesseract` | OCR engine — converts images to text |
| `pandoc` | Universal document converter (MD → DOCX) |

### 4. Verify Installation
```bash
tesseract --version    # Should show 5.x
pandoc --version       # Should show 3.x
python -c "import fitz; print(fitz.version)"
python -c "import docx; print('python-docx OK')"
```

---

## Scripts Reference

### `pdf_to_chunks.py` — OCR Book 1
```bash
source pdf_env/bin/activate
python pdf_to_chunks.py
```
- Input: Book 1 PDF (785 pages)
- Output: `intermediate_chunks/` (53 text files)
- Takes ~30-45 minutes for full OCR
- Already run — no need to re-run unless PDF changes

### `pdf_to_chunks_writer2.py` — OCR Book 2
```bash
source pdf_env/bin/activate
python pdf_to_chunks_writer2.py
```
- Input: Book 2 PDF (447 pages)
- Output: `intermediate_chunks_writer2/` (30 text files)
- Already run — no need to re-run unless PDF changes

### `convert_notes.py` — MAIN: MD → DOCX Pipeline
```bash
source pdf_env/bin/activate
python convert_notes.py
```
- Input: `Research_Methodology_Notes.md`, `Biostatistics_Notes.md`
- Output: `Research_Methodology_Notes.docx`, `Biostatistics_Notes_NEW.docx`
- 3-stage pipeline: preprocess → pandoc → python-docx styling
- **Run this after EVERY edit to .md files**
- Takes ~5 seconds

### `convert_to_docx.sh` — OLD (superseded)
- Simple pandoc wrapper — kept for reference
- `convert_notes.py` is the current standard

### `style_tables.py` — OLD (superseded)
- Table styling logic merged into `convert_notes.py`
- Kept for reference

---

## Common Tasks

### Edit notes → regenerate DOCX
```bash
# 1. Edit the .md file in Cursor
# 2. Run conversion
source pdf_env/bin/activate
python convert_notes.py
```

### Search for a term in Book 1
```bash
grep -rli "search term" intermediate_chunks/*.txt
# Then read the matching file with context
grep -C 10 "search term" intermediate_chunks/chunk_XXXX_YYYY.txt
```

### Search for a term in Book 2
```bash
grep -rli "search term" intermediate_chunks_writer2/*.txt
```

### Add a new image
1. Generate or save image to `images/` folder
2. Reference in Markdown: `![Alt Text](images/filename.png)`
3. Run `python convert_notes.py` to regenerate DOCX

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `externally-managed-environment` error with pip | Use virtual environment: `source pdf_env/bin/activate` |
| `FileNotFoundError` with special characters in filenames | Use `glob.glob()` pattern matching instead of hardcoded paths |
| Images not showing in DOCX | Ensure `--resource-path` is set to project root in pandoc |
| Tables without borders in DOCX | Run `convert_notes.py` (not just pandoc) — it applies python-docx styling |
| New lines missing in DOCX | `convert_notes.py` uses `hard_line_breaks` pandoc extension |
| `tesseract not found` | `brew install tesseract` on macOS |
| OCR text is garbled (especially Sanskrit) | Expected — scanned text quality varies. Cross-reference multiple chunks. |
