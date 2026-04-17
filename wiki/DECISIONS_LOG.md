# Decisions Log — Key Decisions & Rationale

This log captures important architectural and content decisions made during the project. Understanding the "why" helps future contributors avoid re-debating settled issues.

---

## Decision 1: Syllabus → Book 1 → Book 2 → Exam Paper (Order)

**Decision:** Process sources in this exact order: Syllabus first, then Book 1, then Book 2, then exam papers last.

**Rationale:**
- Syllabus defines the SCOPE — what must be covered and what can be skipped
- Book 1 is the primary text — provides the foundational content
- Book 2 supplements — fills gaps, provides alternative definitions
- Exam paper comes LAST to avoid "teaching to the test" — instead, we verify that comprehensive notes already cover the paper

**Impact:** This ensured 100% syllabus coverage before even looking at exam papers. The papers then validated our coverage.

---

## Decision 2: OCR Chunking (15 pages per chunk)

**Decision:** Break scanned PDFs into 15-page text chunks.

**Rationale:**
- Scanned PDFs cannot be read directly (image-based)
- AI context windows have limits — entire 785 pages cannot fit at once
- 15 pages provides enough context per chunk while keeping file sizes manageable
- Chunk boundaries may split topics — this is acceptable since we read adjacent chunks when needed

**Alternatives considered:**
- Chapter-by-chapter splitting (rejected: hard to detect chapter boundaries in OCR)
- Single-page extraction (rejected: too many files, no context)

---

## Decision 3: Markdown as Primary Format

**Decision:** Write all notes in Markdown (.md), then convert to DOCX.

**Rationale:**
- Markdown is version-control friendly (Git)
- Easy to edit in any IDE
- Tables, formulas, images all supported
- Can be converted to multiple output formats (DOCX, PDF, HTML)
- Cursor IDE has excellent Markdown support and preview

**Trade-off:** DOCX conversion requires a pipeline (convert_notes.py), but this is a one-time setup cost.

---

## Decision 4: Two Separate Notes Files (not combined)

**Decision:** Create `Research_Methodology_Notes.md` and `Biostatistics_Notes.md` as separate files.

**Rationale:**
- They are separate exam papers (different answer booklets)
- Keeps file sizes manageable (~4000-5000 lines each)
- Students study them at different times
- Different module structures and content types

---

## Decision 5: Book Definitions Must Be Exact (April 2025)

**Decision:** All definitions must use exact book text as blockquotes, with an "In Simple Words" section below.

**Rationale:** User explicitly requested this — examiners expect standard textbook/WHO definitions. Paraphrased definitions may lose marks. The simple explanation below helps with understanding and memorization.

**Format:**
```markdown
**Book Definition (Book 1):**
> "Exact text from book..."

> **In Simple Words:** Easy explanation...
```

---

## Decision 6: `hard_line_breaks` Pandoc Extension

**Decision:** Use `+hard_line_breaks` in pandoc conversion.

**Rationale:** Without this, pandoc treats single newlines as spaces. The user reported that "text runs together" in DOCX — revision boxes, bullet content, and multi-line sections lost their visual structure. `hard_line_breaks` preserves every newline as a true line break in DOCX.

**Trade-off:** Some extra line breaks may appear where Markdown has blank lines. This is acceptable — readability is the priority.

---

## Decision 7: python-docx Post-processing for Tables

**Decision:** Use python-docx to programmatically style tables AFTER pandoc conversion.

**Rationale:** Pandoc generates tables without borders, without consistent fonts, and without proper width. The user needed:
- Solid borders on every cell
- Bold header rows with background color
- Full-page-width tables
- Consistent font (Calibri 10pt)

Pandoc's built-in styling options (reference doc, CSS) cannot achieve this level of control. python-docx's XML manipulation is the only reliable way.

---

## Decision 8: AI-Generated Diagrams (not web-sourced)

**Decision:** Generate educational diagrams using AI image generation instead of sourcing from the web.

**Rationale:**
- Copyright-free — no attribution issues
- Custom to our content — shows exactly what the notes describe
- Consistent style across all 24 diagrams
- Can be regenerated if style changes are needed

---

## Decision 9: Sample Papers with Complete Model Answers

**Decision:** Include 2 complete sample papers per subject with FULL model answers (not just outlines).

**Rationale:** User requested exam-ready answers showing "exactly how I need to write in exams" — including definitions, diagrams, numerical solutions (step-by-step), and tables. Model answers serve as templates for exam writing.

---

## Decision 10: Blueprint Compliance for Sample Papers

**Decision:** Every sample paper must comply with the syllabus exam blueprint (LAQ pools, SAQ pools, ABQ pools).

**Rationale:** The syllabus specifies which modules can generate which question types. A sample paper that violates these rules would be unrealistic and misleading. We verify compliance by mapping each question to its pool.

---

## Decision 11: Module-wise Q&A + End-of-notes Sample Papers

**Decision:** Add practice questions at TWO levels:
1. After each module (topic-specific Q&A)
2. At the end of the entire notes (full sample papers)

**Rationale:** Module-wise Q&A helps targeted revision. Full sample papers simulate the exam experience. Both are needed for complete preparation.

---

## Decision 12: Wiki Knowledge Base (April 2025)

**Decision:** Create a `wiki/` folder with comprehensive documentation + `.cursor/rules/` for AI agent context.

**Rationale:** User is moving to a new system. Chat history doesn't transfer between Cursor installations. All project context, decisions, conventions, and status must be preserved in-repo so any new contributor or new system can continue without loss.

---

## Decision 13: .gitignore Strategy

**Decision:** Commit OCR chunks and output DOCX, but NOT commit PDFs or virtual environment.

**Rationale:**
- PDF source files are 500MB+ total — too large for Git. Share separately.
- Virtual environment can be recreated from instructions
- OCR chunks ARE committed because they're the text representation of books and are frequently searched
- DOCX files ARE committed so the user can immediately print/use them
