# Notes Format Guide — How Notes Should Be Written

## Design Principles

1. **Exam-first:** Every section should help answer LAQ (10 marks), SAQ (5 marks), or ABQ (10 marks)
2. **Simple English:** Written for students whose first language may not be English
3. **Book-faithful:** Definitions come from books word-for-word (see DEFINITION_STANDARDS.md)
4. **Multi-perspective:** Written from student, examiner, and tutor perspectives
5. **Memorable:** Real-life examples, analogies, mnemonics to aid recall
6. **Complete:** No topic from syllabus should be missing

---

## Module Section Structure

Every module/unit should follow this template:

```markdown
### M[X].U[Y] — [Topic Name] ⭐⭐⭐
> *Status: Complete (Book 1 + Book 2)*

---

#### What is it? (or "What is [Term]?")

**Book Definition (Book 1):**
> "Exact quote from Book 1..."

**Book Definition (Book 2 — Bilal):**
> "Exact quote from Book 2..."

> **In Simple Words:** Easy-to-understand paraphrase...

#### [Core Content]
- Tables for comparison
- Formulas with worked examples
- Flowcharts (reference images from images/ folder)
- Ayurveda connections and Sanskrit slokas

#### Key Points for Short Answer (SAQ — 5 marks)
- 5-7 bullet points covering the essentials

#### Mnemonic (if applicable)

#### Revision Box ⬛
| What | Answer |
|------|--------|
| Definition | ... |
| Key types | ... |
| Formula | ... |
| Example | ... |
```

---

## Formatting Conventions

### Star ratings (topic importance)
- ⭐⭐⭐ = HIGH priority (frequently asked in exams, must prepare thoroughly)
- ⭐⭐ = MEDIUM priority (occasionally asked)
- ⭐ = LOW priority (good to know, but rarely asked directly)

### Status indicators
- `> *Status: Complete (Book 1 + Book 2)*`
- `> *❌ NOT IN EXAM — Light awareness notes only*`

### Tables
- Use pipe tables (Markdown) for all comparison content
- Header row should be bold
- Keep tables under ~6 columns for readability
- Use `**bold**` for key terms in first column

### Formulas
- Use code blocks (```) for multi-line formulas
- Use inline code or Unicode symbols for simple formulas (X̄, σ, Σ)
- Always provide a worked example after every formula

### Images
- Store in `images/` folder
- Reference as: `![Alt Text](images/filename.png)`
- Alt text should be descriptive (used for accessibility and DOCX conversion)

### Exam tips
- Use `> **Exam Tip:**` blockquote format
- Use `> **Exam Hot-point:**` for very frequently asked topics

### Sanskrit Slokas
- Write in Devanagari script: `*"आप्ता इति ये यथार्थवक्तारः"*`
- Follow with transliteration and English meaning
- Include classical reference: *(Charaka Samhita X.Y/Z)*

### Cross-references between modules
- Use: `*(See Module X, Unit Y for details)*`

---

## Model Answer Format (for Q&A sections)

### SAQ (5 marks) — Target: 1 page
```markdown
#### SAQ (5 marks): [Question text]

**Model Answer:**

**Definition:** [Exact book definition]

[Core content: 4-5 bullet points or a comparison table]

[One example — preferably from Ayurveda]

> **Exam Tip:** [Key point to score full marks]
```

### LAQ (10 marks) — Target: 2-3 pages
```markdown
#### LAQ (10 marks): [Question text]

**Model Answer:**

**1. Introduction** (2-3 lines)

**2. [Main heading 1]** — with table or detailed explanation

**3. [Main heading 2]** — with comparison table

**4. [Main heading 3]** — worked example or diagram

**5. Conclusion** (2-3 lines summarizing key points)

> **Exam Tip:** [How to structure for full marks]
```

### ABQ (10 marks) — Target: 2 pages
```markdown
#### ABQ (10 marks): [Scenario-based question with sub-parts]

**Model Answer:**

**(a) [Sub-part answer]** (X marks)

**(b) [Sub-part answer]** (X marks)

**(c) [Sub-part answer]** (X marks)

> **Exam Tip:** Answer each sub-part separately with clear headings.
```

---

## Content Quality Checklist

Before marking any section as "Complete", verify:

- [ ] All syllabus topics for this unit are covered
- [ ] Definitions are exact book quotes (with attribution)
- [ ] "In Simple Words" section exists for each definition
- [ ] At least 1 real-life or Ayurveda example is included
- [ ] Tables are used for comparison content
- [ ] Key Points for SAQ section exists (5-7 bullets)
- [ ] Revision Box exists
- [ ] Any relevant diagram is embedded
- [ ] Sanskrit slokas are included where applicable
- [ ] Numerical examples are worked out step-by-step (for Biostatistics)
- [ ] Content has been cross-referenced against both books
