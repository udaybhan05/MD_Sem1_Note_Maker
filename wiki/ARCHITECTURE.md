# Architecture — File & Folder Structure

## Root Directory: `/MD_Sem1_Notes/`

```
MD_Sem1_Notes/
│
├── 📄 Research_Methodology_Notes.md          ← PRIMARY: Research Methodology notes (Markdown)
├── 📄 Biostatistics_Notes.md                 ← PRIMARY: Biostatistics notes (Markdown)
├── 📄 Research_Methodology_Notes.docx        ← AUTO-GENERATED: Word doc (from .md via convert_notes.py)
├── 📄 Biostatistics_Notes_NEW.docx           ← AUTO-GENERATED: Word doc (from .md via convert_notes.py)
├── 📄 Biostatistics_Notes.docx               ← OLD: Earlier version of DOCX (can be ignored)
├── 📄 output.docx                            ← OLD: Intermediate output (can be ignored)
│
├── 📂 images/                                ← 24 AI-generated educational diagrams
│   ├── evidence_pyramid.png
│   ├── normal_distribution_bell_curve.png
│   ├── statistical_test_selection_flowchart.png
│   ├── panchavyava_vakya_flowchart.png
│   ├── ... (24 total)
│   └── vital_statistics_rates.png
│
├── 📂 intermediate_chunks/                   ← Book 1 OCR output (53 text chunks + 1 index)
│   ├── 00_CHUNK_INDEX.md                     ← Index mapping chunk → page ranges
│   ├── chunk_0001_0015.txt                   ← Pages 1-15
│   ├── chunk_0016_0030.txt                   ← Pages 16-30
│   ├── ...
│   └── chunk_0781_0785.txt                   ← Pages 781-785 (last chunk)
│
├── 📂 intermediate_chunks_writer2/           ← Book 2 OCR output (30 text chunks + 1 index)
│   ├── 00_CHUNK_INDEX.md
│   ├── chunk_0001_0015.txt
│   ├── ...
│   └── chunk_0436_0447.txt                   ← Last chunk
│
├── 📂 pdf_env/                               ← Python virtual environment (DO NOT commit to git)
│
├── 📂 wiki/                                  ← THIS KNOWLEDGE BASE
│
├── 📄 convert_notes.py                       ← MAIN: MD → DOCX conversion pipeline
├── 📄 convert_to_docx.sh                     ← OLD: Simple pandoc shell script (superseded by convert_notes.py)
├── 📄 style_tables.py                        ← OLD: Table styling script (functionality merged into convert_notes.py)
├── 📄 pdf_to_chunks.py                       ← OCR script for Book 1 (785 pages → 53 chunks)
├── 📄 pdf_to_chunks_writer2.py               ← OCR script for Book 2 (447 pages → 30 chunks)
│
├── 📄 Research Syllabus.pdf                  ← Syllabus PDF for Research Methodology
├── 📄 Biostatistics Syllabus.pdf             ← Syllabus PDF for Biostatistics
├── 📄 Research Previous Year Exam Paper.pdf  ← Previous year exam paper (Research)
├── 📄 Biostatic_Previous Year Exam Paper.pdf ← Previous year exam paper (Biostatistics)
├── 📄 biostats_page2.png                     ← Scan of exam paper page
│
├── 📄 'तत्त्वमीमांसा'_Research_Methodology_&_Biostatistics_writer1.pdf  ← Book 1 (785 pages, scanned)
└── 📄 'तत्त्वमीमांसा'_Research_Methodology_&_Biostatistics_writer2_Bilal.pdf  ← Book 2 (447 pages, scanned)
```

## What to commit to Git

**COMMIT:**
- All `.md` files (notes + wiki)
- All `.py` scripts
- `convert_to_docx.sh`
- `images/` folder (all PNGs)
- `intermediate_chunks/` and `intermediate_chunks_writer2/` (OCR text — useful for reference)
- `.docx` output files (so user can directly print/use)
- `.cursor/rules/` (project rules for AI agents)

**DO NOT COMMIT:**
- `pdf_env/` (virtual environment — recreate with `python3 -m venv pdf_env`)
- Source PDFs (large scanned files, 500MB+ total — share separately)
- `.cursor/projects/` (IDE state)

Add this `.gitignore`:
```
pdf_env/
*.pdf
.DS_Store
__pycache__/
*.pyc
```

## Notes File Structure (Internal)

Both `Research_Methodology_Notes.md` and `Biostatistics_Notes.md` follow this internal structure:

```
1. EXAM BLUEPRINT (marks distribution, question type pools)
2. QUICK REFERENCE (test selection table)
3. NOTES — MODULE BY MODULE
   └── Each module contains:
       ├── Module header with source & status
       ├── What is it? (overview)
       ├── Book Definitions (exact quotes from both books)
       ├── In Simple Words (easy explanation)
       ├── Core content (tables, formulas, examples)
       ├── Ayurveda connections & Sanskrit slokas
       ├── Key Points for SAQ (5-mark summary)
       ├── Revision Box (quick-reference table)
       └── 📝 PRACTICE QUESTIONS & MODEL ANSWERS
4. IMPORTANT TERMS GLOSSARY
5. KEY FORMULAS CHEAT SHEET (Biostatistics only)
6. MODULE-WISE SAMPLE Q&A
7. SAMPLE PAPER 1 (based on previous year paper) + MODEL ANSWERS
8. SAMPLE PAPER 2 (new paper) + MODEL ANSWERS
```
