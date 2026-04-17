# Book Sources — Reference Materials & OCR Chunks

## Source Books

### Book 1: Dr. Nandeesh J. et al.
- **Full title:** तत्त्वमीमांसा — Research Methodology & Biostatistics
- **File:** `'तत्त्वमीमांसा'_Research_Methodology_&_Biostatistics_writer1.pdf`
- **Pages:** 785 (scanned, image-based)
- **Size:** ~505 MB
- **Language:** English with Sanskrit slokas
- **Content split:**
  - Research Methodology: approximately pages 1-315
  - Biostatistics: approximately pages 316-785

### Book 2: Bilal
- **Full title:** तत्त्वमीमांसा — Basics of Research Methodology and Medical Statistics for Ayurvedic
- **File:** `'तत्त्वमीमांसा'_Research_Methodology_&_Biostatistics_writer2_Bilal.pdf`
- **Pages:** 447 (scanned, image-based)
- **Size:** ~156 MB
- **Language:** English with Sanskrit terms
- **Content split:**
  - Research Methodology: approximately pages 1-240
  - Biostatistics: approximately pages 241-447

### Syllabus PDFs
- `Research Syllabus.pdf` — Full syllabus including semester exam, practical, lab
- `Biostatistics Syllabus.pdf` — Full syllabus including semester exam, practical, lab
- **Only semester exam syllabus was used** for notes preparation

### Previous Year Exam Papers
- `Research Previous Year Exam Paper.pdf` — 1 paper
- `Biostatic_Previous Year Exam Paper.pdf` — 1 paper

---

## OCR Chunks — How They Work

Both books are scanned (image-based PDFs), so they were OCR'd into text chunks using Tesseract.

### Chunk Naming Convention
```
chunk_PPPP_QQQQ.txt
```
- `PPPP` = start page number (zero-padded to 4 digits)
- `QQQQ` = end page number
- Each chunk contains ~15 pages of OCR'd text

### Book 1 Chunks: `intermediate_chunks/`
- **54 files** (53 chunks + 1 index)
- First chunk: `chunk_0001_0015.txt` (pages 1-15)
- Last chunk: `chunk_0781_0785.txt` (pages 781-785)
- Index file: `00_CHUNK_INDEX.md`

### Book 2 Chunks: `intermediate_chunks_writer2/`
- **31 files** (30 chunks + 1 index)
- First chunk: `chunk_0001_0015.txt` (pages 1-15)
- Last chunk: `chunk_0436_0447.txt` (pages 436-447)
- Index file: `00_CHUNK_INDEX.md`

---

## Content Map — Which Chunks Cover What

### Book 1 — Research Methodology (approximate)

| Chunk Range | Pages | Topic Area |
|-------------|-------|-----------|
| chunk_0001_0015 to chunk_0016_0030 | 1-30 | Introduction, Research definitions, Anusandhana |
| chunk_0031_0045 to chunk_0046_0060 | 31-60 | Research process, Hypothesis, Types of research |
| chunk_0061_0075 to chunk_0090_0105 | 61-105 | Pramanas, Panchavyava Vakya, Tantrayukti, EBM |
| chunk_0106_0120 to chunk_0135_0150 | 106-150 | Ethics, Informed consent, IEC, Pharmacovigilance |
| chunk_0136_0150 to chunk_0165_0180 | 136-180 | Qualitative research, Study designs |
| chunk_0166_0180 to chunk_0210_0225 | 166-225 | Blinding, RCT, Clinical trials, Drug research |
| chunk_0271_0285 to chunk_0315_0330 | 271-330 | IMRAD, Research writing, Publication ethics |

### Book 1 — Biostatistics (approximate)

| Chunk Range | Pages | Topic Area |
|-------------|-------|-----------|
| chunk_0316_0330 to chunk_0345_0360 | 316-360 | Statistics basics, Variables, Central tendency |
| chunk_0346_0360 to chunk_0390_0405 | 346-405 | Dispersion, Probability, Normal distribution |
| chunk_0406_0420 to chunk_0435_0450 | 406-450 | Sampling, Confidence intervals, Hypothesis testing |
| chunk_0436_0450 to chunk_0465_0480 | 436-480 | Type I/II errors, p-value, Significance tests |
| chunk_0496_0510 to chunk_0540_0555 | 496-555 | Z-test, t-test, ANOVA, Chi-square |
| chunk_0571_0585 to chunk_0600_0615 | 571-615 | OR, RR, Incidence, Prevalence, Correlation |
| chunk_0601_0615 to chunk_0615_0630 | 601-630 | Regression, Correlation coefficient |
| chunk_0586_0600 | 586-600 | Demography, Vital statistics, Sensitivity/Specificity |
| chunk_0721_0735 to chunk_0780_0785 | 721-785 | Glossary, Revision, Practice questions |

### Book 2 — Research Methodology (approximate)

| Chunk Range | Pages | Topic Area |
|-------------|-------|-----------|
| chunk_0001_0015 | 1-15 | Research definitions (WHO, Clifford Woody, P.V. Young), Anusandhana |
| chunk_0016_0030 to chunk_0045_0060 | 16-60 | Ethics, Nuremberg, Helsinki, IEC, Informed consent |
| chunk_0061_0075 to chunk_0090_0105 | 61-105 | IMRAD, Research article structure |
| chunk_0181_0195 to chunk_0210_0225 | 181-225 | Clinical trials, Drug development, Bias, Case-control, Cohort |
| chunk_0226_0240 | 226-240 | Qualitative research |

### Book 2 — Biostatistics (approximate)

| Chunk Range | Pages | Topic Area |
|-------------|-------|-----------|
| chunk_0241_0255 to chunk_0270_0285 | 241-285 | Statistics definitions, Variables, Data types |
| chunk_0286_0300 to chunk_0315_0330 | 286-330 | Central tendency, Dispersion, Standard deviation |
| chunk_0331_0345 | 331-345 | Probability, Normal distribution |
| chunk_0346_0360 | 346-360 | Hypothesis testing, p-value, Confidence interval, OR |
| chunk_0361_0375 to chunk_0390_0405 | 361-405 | Relative Risk, Chi-square, Correlation |
| chunk_0406_0420 | 406-420 | Sampling techniques, Regression |
| chunk_0421_0435 to chunk_0436_0447 | 421-447 | Demography, Vital statistics, CBR, CDR, IMR, MMR |

---

## OCR Quality Notes

- Overall quality: **Good for English text**, poor for Sanskrit/Devanagari
- Common OCR errors: "thay" → "they", "filly" → "fully", missing spaces
- Tables in scanned pages often lose column alignment
- Page numbers are sometimes garbled
- Book 2 OCR quality is slightly lower than Book 1 (print quality of source)
- **Always cross-reference** a definition across multiple chunks if critical
- Sanskrit slokas in OCR are mostly unreadable — use Book 1 which has cleaner slokas

---

## How to Search Effectively

### Using grep/rg from terminal:
```bash
# Case-insensitive search in Book 1
grep -rli "hypothesis" intermediate_chunks/

# Search with context (10 lines before and after)
grep -C 10 "defined as" intermediate_chunks/chunk_0031_0045.txt
```

### Using Cursor's built-in search:
1. Open folder `intermediate_chunks/` or `intermediate_chunks_writer2/`
2. Use Cmd+Shift+F to search across all files
3. Read surrounding context to get complete definition

### Tips:
- Search for "defin" to find definitions (catches "defined", "definition")
- Search for "refers to" or "is described as" for alternative definition phrasing
- For formulas, search for the variable name (e.g., "chi-square", "standard deviation")
- For Sanskrit terms, try both English transliteration and partial Devanagari
