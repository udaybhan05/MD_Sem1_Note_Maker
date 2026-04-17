# Definition Standards — Book-First Approach

## THE GOLDEN RULE

> **Every definition in the notes MUST be the exact text from the book(s), without alteration.**

This is non-negotiable. The student is preparing for an MD Ayurveda exam where examiners expect standard textbook and WHO definitions. Paraphrased definitions will cost marks.

---

## Format for Every Definition

```markdown
**Book Definition (Book 1):**
> "Exact quote from Book 1 as found in the OCR chunks..."

**Book Definition (Book 2 — Bilal):**
> "Exact quote from Book 2 as found in the OCR chunks..."

> **In Simple Words:** Easy-to-understand paraphrase for quick understanding and memory.
```

### Rules:
1. **Always use blockquote (`>`) format** for book definitions
2. **Always attribute** — state which book/author/source (WHO, ICMR, etc.)
3. **Never alter** the book text (even if grammar seems odd — preserve OCR-original meaning)
4. **Add "In Simple Words"** section AFTER the book definition — this is the student-friendly version
5. **If both books have definitions**, include BOTH (they may emphasize different aspects)
6. **WHO definitions** should be labeled as such and preserved exactly

---

## Where to Find Book Definitions

### Book 1 (Dr. Nandeesh J. et al.)
- OCR chunks: `intermediate_chunks/chunk_XXXX_YYYY.txt`
- 53 chunks, 15 pages each (pages 1-785)
- Research Methodology: chunks 0001-0315 approximately
- Biostatistics: chunks 0316-0785 approximately

### Book 2 (Bilal)
- OCR chunks: `intermediate_chunks_writer2/chunk_XXXX_YYYY.txt`
- 30 chunks, 15 pages each (pages 1-447)
- Research Methodology: chunks 0001-0240 approximately
- Biostatistics: chunks 0241-0447 approximately

### How to find a specific definition:
```bash
# Search for the term in Book 1 chunks
cd intermediate_chunks
grep -rli "term_name" *.txt

# Read the context around the match
grep -C 10 "term_name" chunk_XXXX_YYYY.txt
```

Or use Cursor's search (Grep tool) to search across all chunk files.

---

## Key Definitions Already Verified (April 2025)

### Research Methodology
| Term | Book 1 | Book 2 | WHO | Status |
|------|--------|--------|-----|--------|
| Research (multiple authors) | Yes | Yes (WHO + P.V. Young) | Yes | VERIFIED |
| Anusandhana | Yes (P.V. Sharma sloka) | Yes (synonyms) | — | VERIFIED |
| EBM | Yes | — | — | VERIFIED |
| Hypothesis | Yes (H₀, H₁) | Yes | — | VERIFIED |
| PICO | Yes | — | — | VERIFIED |
| Research Ethics | Yes | Yes (cardinal principles) | — | VERIFIED |
| Informed Consent | Yes | Yes | — | VERIFIED |
| IEC | Yes | Yes | — | VERIFIED |
| Bias | — | Yes (formal definition) | — | VERIFIED |
| RCT | Yes | Yes | — | VERIFIED |
| Blinding/Masking | Yes | Yes | — | VERIFIED |
| Clinical Trial Phases | Yes | Yes (with sample sizes) | — | VERIFIED |
| Plagiarism | — | Yes | — | VERIFIED |
| IMRAD | Yes | Yes | — | VERIFIED |
| In vivo / In vitro / In silico | Yes (all three) | — | — | VERIFIED |
| Qualitative Research | Yes (two definitions) | Yes | — | VERIFIED |
| Case-Control Study | Yes | Yes | — | VERIFIED |
| Cohort Study | Yes | Yes | — | VERIFIED |

### Biostatistics
| Term | Book 1 | Book 2 | WHO | Status |
|------|--------|--------|-----|--------|
| Statistics / Biostatistics | Yes | Yes (Croxton & Cowden) | — | VERIFIED |
| Variable | — | Yes (two definitions) | — | VERIFIED |
| Arithmetic Mean | — | Yes | — | VERIFIED |
| Median | — | Yes | — | VERIFIED |
| Mode | Yes | — | — | VERIFIED |
| Standard Deviation | — | Yes ("Root mean square deviation") | — | VERIFIED |
| Variance | — | Yes | — | VERIFIED |
| Standard Error | Yes | — | — | VERIFIED |
| Probability | — | Yes | — | VERIFIED |
| Normal Distribution | Yes | Yes (properties list) | — | VERIFIED |
| Hypothesis Testing | Yes | Yes | — | VERIFIED |
| Null / Alternate Hypothesis | Yes | Yes | — | VERIFIED |
| Type I / Type II Error | Yes | — | — | VERIFIED |
| p-value | — | Yes | — | VERIFIED |
| Level of Significance | Yes | — | — | VERIFIED |
| Confidence Interval | Yes | Yes | — | VERIFIED |
| Incidence | Yes | Yes | WHO (via Book 2) | VERIFIED |
| Prevalence | — | Yes | — | VERIFIED |
| Odds Ratio | — | Yes | — | VERIFIED |
| Relative Risk | Yes | Yes | — | VERIFIED |
| Sensitivity / Specificity | Yes | — | — | VERIFIED |
| Demography | Yes | Yes | — | VERIFIED |
| Vital Statistics | Yes | Yes | — | VERIFIED |
| CBR / CDR / MMR | Yes | Yes | — | VERIFIED |
| Chi-square Test | Yes | Yes | — | VERIFIED |
| Correlation | — | Yes | — | VERIFIED |
| Non-parametric Tests | — | Yes | — | VERIFIED |
| Non-probability Sampling | — | Yes | — | VERIFIED |
| WHO Vital Events | — | — | WHO (via Book 1) | VERIFIED |

---

## Process for Adding New Definitions

1. **Search both book chunk folders** for the term
2. **Read 10-20 lines of context** around each match
3. **Copy the EXACT text** — including any author attributions
4. **Format as blockquote** with source attribution
5. **Add "In Simple Words"** paraphrase below
6. **Verify** the definition hasn't been altered from book text
7. **Update this file** to mark the definition as VERIFIED
