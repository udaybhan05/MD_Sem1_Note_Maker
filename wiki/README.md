# MD Sem 1 Notes — Project Knowledge Base

## What is this project?

This repository contains **end-to-end exam preparation notes** for **MD Ayurveda Semester 1** (NCISM 2024-25 batch) covering two subjects:

1. **Research Methodology** (`Research_Methodology_Notes.md` — ~4170 lines)
2. **Biostatistics** (`Biostatistics_Notes.md` — ~5190 lines)

The notes are designed to be **exam-ready** — covering all syllabus topics, with exact book definitions, worked numerical examples, diagrams, Sanskrit slokas, module-wise Q&A, and two complete sample papers with model answers for each subject.

## Quick Start (for a new system or new contributor)

### 1. Clone and Open
```bash
git clone <repo-url>
cd MD_Sem1_Notes
# Open in Cursor IDE
cursor .
```

### 2. Set up Python environment (only needed for DOCX conversion or OCR)
```bash
python3 -m venv pdf_env
source pdf_env/bin/activate
pip install pymupdf pytesseract Pillow python-docx
brew install tesseract pandoc   # macOS only
```

### 3. Key files to read first
| File | What it is |
|------|-----------|
| `Research_Methodology_Notes.md` | Complete Research Methodology notes (Markdown) |
| `Biostatistics_Notes.md` | Complete Biostatistics notes (Markdown) |
| `Research_Methodology_Notes.docx` | Formatted Word document (auto-generated) |
| `Biostatistics_Notes_NEW.docx` | Formatted Word document (auto-generated) |
| `convert_notes.py` | Script to regenerate DOCX from Markdown |

### 4. To regenerate DOCX files after editing notes
```bash
source pdf_env/bin/activate
python convert_notes.py
```

## Wiki Contents

| Document | Purpose |
|----------|---------|
| [ARCHITECTURE.md](ARCHITECTURE.md) | Complete file/folder structure and purpose of every file |
| [WORKFLOW.md](WORKFLOW.md) | End-to-end workflow followed to create these notes |
| [CONTENT_STATUS.md](CONTENT_STATUS.md) | What's complete, what's pending, coverage % |
| [EXAM_BLUEPRINT.md](EXAM_BLUEPRINT.md) | Exam pattern, marks distribution, question type pools |
| [NOTES_FORMAT_GUIDE.md](NOTES_FORMAT_GUIDE.md) | How notes should be written — structure, style, conventions |
| [DEFINITION_STANDARDS.md](DEFINITION_STANDARDS.md) | Critical: How definitions must be handled (book-first approach) |
| [TOOLS_AND_SETUP.md](TOOLS_AND_SETUP.md) | Python environment, dependencies, OCR, pandoc setup |
| [BOOK_SOURCES.md](BOOK_SOURCES.md) | Source books, OCR chunk locations, how to find specific content |
| [DOCX_CONVERSION.md](DOCX_CONVERSION.md) | How MD → DOCX conversion works (3-stage pipeline) |
| [DECISIONS_LOG.md](DECISIONS_LOG.md) | Key architectural and content decisions with rationale |

## Golden Rules

1. **Definitions must be exact book text** — see [DEFINITION_STANDARDS.md](DEFINITION_STANDARDS.md)
2. **Always regenerate DOCX** after editing any `.md` file — see [DOCX_CONVERSION.md](DOCX_CONVERSION.md)
3. **Syllabus drives everything** — check syllabus PDFs before adding/removing content
4. **Two-book approach** — always cross-reference both Book 1 and Book 2 for completeness
5. **Exam readiness** — every section should help the student answer either LAQ, SAQ, or ABQ
