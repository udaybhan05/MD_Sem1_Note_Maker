# Workflow — End-to-End Process

## Overview

The notes were created following a systematic, multi-phase workflow. This document captures the exact sequence so it can be replicated or continued.

## Phase 1: Source Material Acquisition

### Step 1.1 — Syllabus PDFs
- Received syllabus PDFs for both subjects
- Extracted semester exam syllabus (ignoring practical/lab syllabus)
- Created detailed syllabus outlines in each notes file (Exam Blueprint section)
- **Key output:** Exam Blueprint tables with marks distribution and question type pools

### Step 1.2 — Book 1 (Writer 1 — Dr. Nandeesh J. et al.)
- Received scanned PDF: `'तत्त्वमीमांसा'_Research_Methodology_&_Biostatistics_writer1.pdf`
- 785 pages, image-based (scanned copy — cannot be read directly as text)
- Created OCR script `pdf_to_chunks.py` to convert to text
- Output: 53 text chunks in `intermediate_chunks/` (15 pages per chunk)

### Step 1.3 — Book 2 (Writer 2 — Bilal)
- Received scanned PDF: `'तत्त्वमीमांसा'_Research_Methodology_&_Biostatistics_writer2_Bilal.pdf`
- 447 pages, image-based
- Created OCR script `pdf_to_chunks_writer2.py`
- Output: 30 text chunks in `intermediate_chunks_writer2/`

### Step 1.4 — Previous Year Exam Papers
- `Research Previous Year Exam Paper.pdf`
- `Biostatic_Previous Year Exam Paper.pdf`
- Only 1 paper available for each subject (used for evaluation and sample paper creation)

## Phase 2: OCR & Chunking

### Why chunking?
Scanned PDFs cannot be read directly. The AI context window has limits, so large books must be broken into manageable chunks.

### Process
1. Python script uses `fitz` (PyMuPDF) to extract pages as images
2. `pytesseract` performs OCR on each page image
3. Text is accumulated and saved every 15 pages as a chunk file
4. Chunk naming: `chunk_PPPP_QQQQ.txt` where PPPP = start page, QQQQ = end page

### Quality notes
- OCR quality is imperfect (scanned handwritten/printed text)
- Sanskrit slokas are garbled in OCR — need manual verification
- Tables in scanned images often lose structure in OCR
- Always cross-reference multiple chunks for important definitions

## Phase 3: Notes Creation (Module by Module)

### Approach: Syllabus-First, Book-Augmented
1. Start with syllabus → create module/unit skeleton
2. Read Book 1 chunks for that module → fill content
3. Read Book 2 chunks for same module → add missing content, alternative definitions
4. Add Ayurveda connections, Sanskrit slokas, real-life examples
5. Create tables, comparison charts, mnemonics
6. Add revision boxes and key points for SAQ

### Order of creation
- Research Methodology: M1 → M2 → M3 → M4 → M5 → M6 (all modules)
- Biostatistics: M1 → M2 → M3 → M4 → M5 → M6 (all modules)

### Content sources per module
- **Book 1 (primary):** First pass of content
- **Book 2 (supplementary):** Additional definitions, alternative explanations, missing topics
- **Syllabus PDF:** Structural guide — what must be covered
- **Exam papers:** Question patterns, marks allocation

## Phase 4: Gap Analysis

### Purpose
Systematic audit to ensure NOTHING is missing from either syllabus or both books.

### Process
1. Compared each syllabus line item against notes content
2. Checked each book's table of contents against notes
3. Sampled random chunks from each book to verify coverage
4. Identified and filled gaps:
   - Research: Tuskegee study details, GCP-ASU, detailed Informed Consent, Newer Study Designs, Toxicity types, Scientometrics, Publication Ethics
   - Biostatistics: Percentiles (ogive + formula + worked example), QD formula, Sampling Distribution concept, 95% CI for OR/RR (Woolf method), RM ANOVA post-hoc tests, Biological Variability types, Statistical Software section, Types of Probability + Bayes Theorem, WHO Vital Events, Sources of Vital Stats, Types of Rates, Rate Adjustment

### Result: 100% syllabus coverage verified

## Phase 5: Image Generation

### 24 educational diagrams created using AI image generation:
- Evidence pyramid, normal distribution bell curve, hypothesis testing flowchart
- Clinical trial phases pipeline, CONSORT flow diagram
- Study design classification tree, bias types mindmap
- Sampling techniques tree, scatter plot types, box plot anatomy
- Sensitivity/specificity 2x2 table, ROC curve, Kaplan-Meier curve
- And more (see `images/` folder)

### Embedded directly into Markdown notes using relative paths:
```markdown
![Description](images/filename.png)
```

## Phase 6: Sample Papers & Q&A

### Module-wise Q&A
- Added at the end of each module in both notes files
- Mix of SAQ (5 marks) and LAQ (10 marks)
- Model answers written in exam-ready format (definitions → tables → diagrams → examples → conclusion)

### Sample Papers (2 per subject)
- **Sample Paper 1:** Based on previous year exam paper pattern
- **Sample Paper 2:** New paper covering different topics
- Both include complete model answers with:
  - Exact book definitions
  - Step-by-step numerical solutions
  - Diagrams (referenced from images/ folder)
  - Tables for comparison questions
  - Exam tips

### Blueprint compliance verified for all sample papers

## Phase 7: Definition Audit

### Critical requirement from user:
> "Definitions should be directly used from the book... WHO definitions will be referred as written in book... you can add simple definitions as well but book definitions would be always there without any alteration."

### What was done:
1. Searched all OCR chunks from both books for every key definition
2. Compared book text against notes definitions
3. Fixed ALL definitions to use exact book wording as blockquotes
4. Added "In Simple Words" sections below each book definition for easy understanding
5. Both books cited where available (Book 1 + Book 2 — Bilal)

### See [DEFINITION_STANDARDS.md](DEFINITION_STANDARDS.md) for the full standard.

## Phase 8: DOCX Conversion

### 3-stage pipeline (see [DOCX_CONVERSION.md](DOCX_CONVERSION.md)):
1. Markdown pre-processing
2. Pandoc conversion with `hard_line_breaks`
3. python-docx post-processing (table borders, widths, fonts, shading)

### Final output:
- `Research_Methodology_Notes.docx` (147 tables styled)
- `Biostatistics_Notes_NEW.docx` (107 tables styled)

## Future Work (if continuing)

1. Add more previous year papers as they become available
2. Generate additional practice numericals for Biostatistics
3. Add Panchakarma/clinical research examples specific to the student's specialization
4. Consider adding audio/video study aids or flashcard exports
5. If new syllabus changes are announced, update the Exam Blueprint first, then propagate
