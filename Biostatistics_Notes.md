<style>
table { border-collapse: collapse; width: 100%; margin: 12px 0; }
th, td { border: 1.5px solid #333; padding: 8px 12px; text-align: left; vertical-align: top; }
th { background-color: #e8e8e8; font-weight: bold; }
tr:nth-child(even) { background-color: #f9f9f9; }
</style>

# Biostatistics — Master Notes
**Subject Code:** AYPG-BS | **MD Ayurveda Sem I** | **NCISM (2024-25 batch)**

---

## HOW TO USE THESE NOTES
- Notes are built **topic by topic** as books are read — this file grows progressively
- Each topic has: Overview → Core Concepts → Formulas → Solved examples → Short answer bullets → Mnemonics → Revision box
- **Numericals are included wherever applicable** — each statistical test will have a worked-out example
- **EXAM FORMAT (3 Hours, 100 Marks — ALL compulsory):**
  - Q1 — ABQ (Application Based): **1 question × 20 marks**
  - Q2 — SAQ (Short Answer): **8 questions × 5 marks = 40 marks**
  - Q3 — LAQ (Long Answer): **4 questions × 10 marks = 40 marks**

---

## EXAM BLUEPRINT — WHAT TO EXPECT

### Q1 – ABQ (20 marks) — Can come from:
> **M2.U1** (Probability/Distributions), **M2.U2** (Sampling/Sample size), **M3.U1** (Hypothesis testing), **M3.U2** (Parametric tests)
> *(Heavy numerical/application expected here)*

### Q2 – SAQ (8 questions × 5 marks) — Blueprint:
| Q No. | Topics Pool |
|-------|------------|
| SAQ-1 | M1.U1 OR M6.U1 |
| SAQ-2 | **M2.U1** |
| SAQ-3 | M3.U1 OR M3.U2 |
| SAQ-4 | **M3.U2** |
| SAQ-5 | M4.U1 |
| SAQ-6 | M5.U1 |
| SAQ-7 | M6.U1 |
| SAQ-8 | **M3.U2** (appears twice!) |

> **Note: M3.U2 (Parametric tests) appears 3 times in Q2 blueprint — extremely high priority!**

### Q3 – LAQ (4 questions × 10 marks) — Blueprint:
| Q No. | Topics Pool |
|-------|------------|
| LAQ-1 | M1.U1 OR **M2.U1** OR M3.U1 OR M5.U1 |
| LAQ-2 | **M2.U1** OR M1.U1 OR **M3.U2** OR M5.U1 |
| LAQ-3 | **M3.U2** OR M1.U1 OR **M2.U1** OR M5.U1 |
| LAQ-4 | M5.U1 OR **M2.U1** OR M1.U1 OR M3.U1 |

> **M2.U1 appears in ALL 4 LAQ slots — Highest priority topic in the entire subject!**

---

## PRIORITY MAP (Based on exam frequency)

| Priority | Unit | Reason |
|----------|------|--------|
| ⭐⭐⭐ HIGHEST | M3.U2 — Parametric Tests | ABQ + SAQ ×3 + LAQ — appears most |
| ⭐⭐⭐ HIGHEST | M2.U1 — Probability & Distributions | ABQ + SAQ + LAQ ×4 |
| ⭐⭐⭐ HIGH | M3.U1 — Hypothesis Testing | ABQ + SAQ + LAQ |
| ⭐⭐⭐ HIGH | M5.U1 — Disease Frequency & Vital Stats | SAQ + LAQ ×4 |
| ⭐⭐ MED | M1.U1 — Fundamentals of Statistics | SAQ + LAQ |
| ⭐⭐ MED | M2.U2 — Sampling & Sample Size | ABQ + LAQ |
| ⭐⭐ MED | M4.U1 — Non-parametric Tests | SAQ |
| ⭐ LOW | M6.U1 — Correlation & Regression | SAQ only |

---

## SYLLABUS MASTER INDEX

```
MODULE 1: Fundamentals of Statistics                       [Exam marks: 10]
  └── U1: Fundamentals of Statistics ⭐⭐                   [SAQ + LAQ]
       ├── Definition, use & misuse of statistics
       ├── Data — types, classification, presentation
       ├── Variables — types
       ├── Measures of Central Tendency (Mean, Median, Mode, Percentile)
       └── Measures of Dispersion (Range, QD, MD, SD, CV)

MODULE 2: Probability, Distributions, Sampling & Sample Size [Exam marks: 25]
  ├── U1: Probability & Probability Distributions ⭐⭐⭐     [ABQ + SAQ + LAQ ×4]
  │    ├── Probability — definitions, types, laws
  │    ├── Normal distribution (bell curve)
  │    ├── Binomial distribution
  │    ├── Poisson distribution
  │    ├── Standard error
  │    ├── Point estimate
  │    └── Confidence interval
  └── U2: Sampling Techniques & Sample Size ⭐⭐            [ABQ + LAQ]
       ├── Population vs sample
       ├── Probability sampling (SRS, Stratified, Cluster, Systematic)
       ├── Non-probability sampling (Convenience, Purposive, Snowball)
       ├── Sample size for Descriptive studies
       ├── Sample size for Analytical studies
       └── Sample size for RCTs

MODULE 3: Tests of Significance & Parametric Tests         [Exam marks: 25]
  ├── U1: Testing of Hypothesis ⭐⭐⭐                       [ABQ + SAQ + LAQ]
  │    ├── Null hypothesis (H0) vs Alternate hypothesis (H1)
  │    ├── Type I error (α) and Type II error (β)
  │    ├── Level of significance
  │    ├── Power of test (1-β)
  │    ├── p-value — calculation & interpretation
  │    └── Statistical significance vs Clinical significance
  └── U2: Parametric Tests ⭐⭐⭐ (HIGHEST PRIORITY)        [ABQ + SAQ×3 + LAQ]
       ├── Z test
       ├── Student's t-test — paired (dependent)
       ├── Student's t-test — unpaired (independent)
       ├── F test
       ├── ANOVA (one-way) with post hoc
       └── Repeated measures ANOVA with post hoc

MODULE 4: Non-parametric Tests                             [Exam marks: 15]
  └── U1: Non-parametric Methods ⭐⭐                       [SAQ + LAQ]
       ├── When to use non-parametric vs parametric
       ├── Chi-square test
       ├── Fisher's exact test
       ├── McNemar's test
       ├── Wilcoxon Signed Rank test
       ├── Mann-Whitney U test
       ├── Kruskal-Wallis test (with Dunn's post hoc)
       └── Friedman test (with post hoc)

MODULE 5: Disease Frequency; Demography & Vital Statistics [Exam marks: 15]
  └── U1: Measures ⭐⭐⭐                                    [SAQ + LAQ ×4]
       ├── Incidence vs Prevalence
       ├── Odds Ratio (OR)
       ├── Relative Risk (RR)
       ├── Risk Difference (RD)
       ├── Rate, Ratio, Proportion — definitions & calculations
       ├── Demography & fertility measures
       └── Vital statistics (birth, mortality, morbidity rates)

MODULE 6: Correlation & Regression Analysis                [Exam marks: 10]
  └── U1: Correlation & Regression ⭐                      [SAQ only]
       ├── Scatter diagram
       ├── Karl Pearson's correlation coefficient (r)
       ├── Spearman's rank correlation
       ├── Simple linear regression
       ├── Multiple regression
       ├── Logistic regression
       └── Survival analysis (Kaplan-Meier)
```

---

## STATISTICAL TEST SELECTOR (Quick Reference)
*To be built progressively — which test for which situation*

![Statistical Test Selection Flowchart](images/statistical_test_selection_flowchart.png)

| Situation | Test to Use |
|-----------|------------|
| Comparing means of 2 independent groups (normal data) | Independent t-test |
| Comparing means of 2 paired/related groups (normal data) | Paired t-test |
| Comparing means of 3+ groups (normal data) | ANOVA |
| Comparing proportions / categorical data | Chi-square |
| Small sample, categorical, 2×2 table | Fisher's Exact Test |
| Comparing 2 independent groups (non-normal data) | Mann-Whitney U test |
| Comparing 2 paired groups (non-normal data) | Wilcoxon Signed Rank test |
| Comparing 3+ independent groups (non-normal data) | Kruskal-Wallis test |
| Comparing 3+ related groups (non-normal data) | Friedman test |
| Comparing before-after in 2×2 table | McNemar's test |
| Association between 2 continuous variables | Pearson's correlation |
| Association between 2 ranked/ordinal variables | Spearman's correlation |
| Predicting a continuous outcome | Linear regression |
| Predicting a binary (yes/no) outcome | Logistic regression |
| Time-to-event analysis (survival data) | Kaplan-Meier |

---

## NOTES — CONTENT BEGINS BELOW

> *Notes will be added module by module as books are read.*

---

## MODULE 1: FUNDAMENTALS OF STATISTICS

### M1.U1 — Fundamentals of Statistics
> *Status: Complete (Book 1)*

---

#### 1. What is Statistics? What is Biostatistics?

**Book Definitions:**

**Croxton and Cowden (Book 2 — Bilal):**
> "Statistics may be defined as the collection, presentation, analysis and interpretation of numerical data."

**Book 2 (Bilal):**
> "Statistics is the science of collecting and analyzing significant numerical data. Numerical means to deal with numbers."

**Medical Statistics (Book 1):**
> "Medical Statistics is a specialized branch of statistics that finds crucial application in medical research and clinical practice. It encompasses the systematic collection, presentation, analysis, and interpretation of data related to medicine, public health, and clinical research."

**Biostatistics (Book 2 — Bilal):**
> "Biostatistics is the branch of statistics responsible for proper interpretation of scientific data. Biostatistics is an application of mathematical statistics to the evaluation of biological data."

> **In Simple Words:** Statistics = Science of collecting, organizing, presenting, analyzing, and interpreting numerical data to draw valid conclusions. Biostatistics = Application of statistics specifically to **biological, medical, and health sciences** data.

**4 Components of Statistics:**
1. **Collection** of data
2. **Organization** (classification, tabulation)
3. **Presentation** (graphs, charts)
4. **Analysis & Interpretation**

**Scope of Medical Statistics (Book 1):**
> "The scope of biostatistics extends to evaluating the effectiveness of medical interventions, resource allocation, healthcare system performance, and population health trends through the analysis of large datasets."

**Applications:**
- Epidemiology (incidence, prevalence, risk factors)
- Public health policy formulation
- Clinical research (RCTs, cohort studies, case-controls)
- Forensic medicine (injury patterns, cause of death)
- Ayurveda: evaluating efficacy of Panchakarma, herbs, standardization

**Ayurveda Connection (Sloka):**
> "Statistics is not new to Ayurveda — Charaka Samhita uses probabilistic terms like 'प्रायः' (usually/probably), acknowledging uncertainty, which is the foundation of modern probability theory."
> *Ref: Carakasamhita 4.21/14*

---

#### 2. Scales of Measurement (Data Types)

> **Mnemonic: NOIR** — Nominal, Ordinal, Interval, Ratio

| Scale | Description | Example | Mathematical operations |
|-------|-------------|---------|------------------------|
| **Nominal** | Categories without order | Blood group (A,B,AB,O), gender, dosha type | Only count (=, ≠) |
| **Ordinal** | Categories WITH order, but unequal gaps | Pain: mild/moderate/severe; Cancer staging (I-IV) | Order (>, <) but no arithmetic |
| **Interval** | Equal gaps, but NO true zero | Temperature °C, IQ scores | Add, subtract (but NOT ratio) |
| **Ratio** | Equal gaps + TRUE zero | Weight, height, blood pressure, age | All operations, including ratios |

**Memory tip:** "Nominal = Name only; Ordinal = Order matters; Interval = Intervals equal; Ratio = Real zero"

**Clinical Example:**
- Blood group → Nominal
- Pain scale 0-10 → Ordinal
- Temperature in °C → Interval
- Blood pressure (mmHg), Weight (kg) → **Ratio** (most useful in medicine!)

---

#### 3. Types of Variables

**Book Definitions:**

**Book 2 (Bilal):**
> "A variable is defined as anything that varies or changes in value. A variable is a characteristic that varies in quantity, intensity or amount. Variables are things that we measure, control or manipulate in research."
> "A characteristic that takes on different values in different persons, places or things. E.g. height, weight, blood pressure, age etc. It is also defined as a quantity that varies within limits. It is denoted by 'X'."

**Book 1:**
> "The independent variable is the factor that researchers manipulate or control to study its effect on the dependent variable. It is the 'cause' in the cause-and-effect relationship."

| Variable Type | Description | Example |
|--------------|-------------|---------|
| **Independent (Predictor)** | The "cause" — what researcher manipulates | Drug dosage |
| **Dependent (Outcome)** | The "effect" — what is measured | Cholesterol level |
| **Confounding** | Influences both independent AND dependent — creates false associations | Age in a cholesterol study; Diet in weight loss study |
| **Controlled** | Kept constant to prevent confounding | Room temperature in lab |
| **Discrete** | Countable whole numbers only | No. of surgeries, no. of children |
| **Continuous** | Any value within a range (can have decimals) | Weight, blood glucose, temperature |

> **Real-life example:** In a study testing a new Ayurvedic drug for cholesterol — the drug is **independent variable**, cholesterol level is **dependent variable**, and age of the patient is a **confounding variable** (older people naturally have higher cholesterol).

---

#### 4. Measures of Central Tendency

![Central Tendency and Dispersion - Visual Guide](images/central_tendency_dispersion.png)

> "Central tendency tells you WHERE the center of data is."

##### 4A. Arithmetic Mean (AM)

**Book Definition (Book 2 — Bilal):**
> "The arithmetic mean is defined as the sum of observations divided by the total number of observations."

- **Formula:** X̄ = ΣX / n
- **For grouped data:** X̄ = Σ(f × x) / Σf
- **Best for:** Normally distributed, continuous data
- **Weakness:** Pulled by outliers (very high or low values)

**Example:** 5 patients' heart rates: 70, 72, 80, 68, 75
- Mean = (70+72+80+68+75) / 5 = 365/5 = **73 bpm**

##### 4B. Geometric Mean (GM)
- **Formula:** GM = (X₁ × X₂ × X₃ ... Xₙ)^(1/n) 
- **Shortcut:** Take log of each value → find mean → take antilog
- **Best for:** Exponential growth data (e.g., bacterial growth, financial returns, titres)
- **Cannot use:** If any value is 0 or negative

**Example:** Average growth rate over 3 years: 10%, 20%, 30%
- Convert to multipliers: 1.10, 1.20, 1.30
- GM = (1.10 × 1.20 × 1.30)^(1/3) = (1.716)^(1/3) ≈ 1.19 → Growth rate ≈ **19%**

##### 4C. Harmonic Mean (HM)
- **Formula:** HM = n / Σ(1/X)
- **Best for:** Rates and ratios (e.g., speeds when same distance is covered)

##### 4D. Median

**Book Definition (Book 2 — Bilal):**
> "The median is defined as the middle value when all observations of a variable are arranged in either ascending or descending order."

- **For odd n:** Middle value directly
- **For even n:** Average of two middle values
- **Best for:** Skewed data, ordinal data, when outliers are present
- **Formula for grouped data:** Median = L + [(n/2 - cf) / f] × h

**Example:** Hospital stay (days): 8, 9, 10, 11, 12, 13, 14, 15 (n=8)
- Sorted already. n/2 = 4th and 5th value → (11+12)/2 = **11.5 days**

##### 4E. Mode

**Book Definition (Book 1):**
> "Mode is the most frequent value in a dataset. It is particularly useful where other measures of central tendency (mean and median) are not applicable."

- **Can have:** No mode, one mode (unimodal), two modes (bimodal), multiple modes
- **Best for:** Categorical data, nominal scale; not affected by outliers
- **Formula for grouped data:** Mode = L + [f₁-f₀ / (2f₁-f₀-f₂)] × h

**Example:** Pain scores: 24, 24, 24, 25, 25, 27, 28, 28, 29
- Mode = **24** (appears 3 times)

---

#### 5. Comparison Table: Which Measure When?

| Measure | Best For | Avoid When |
|---------|----------|-----------|
| **Arithmetic Mean** | Symmetric continuous data | Skewed data or outliers present |
| **Geometric Mean** | Exponential/multiplicative data | Data with zero or negative values |
| **Harmonic Mean** | Rates and ratios | Data with zero values |
| **Median** | Skewed data, ordinal scale | When all values need contribution |
| **Mode** | Categorical data, "most common" | Continuous data without grouping |

> **Relationship in normal distribution:** Mean = Median = Mode (bell curve is symmetric)
> **Positively skewed:** Mode < Median < Mean
> **Negatively skewed:** Mean < Median < Mode

![Types of Skewness](images/skewness_types.png)

---

#### 6. Measures of Dispersion (Variability)

> "Dispersion tells you how SPREAD OUT the data is around the center."

##### 6A. Range
- **Formula:** Range = Maximum − Minimum
- **Simple but:** Only uses 2 values, greatly affected by outliers
- **Example:** BP readings: 118, 120, 125, 132, 145 → Range = 145-118 = **27 mmHg**

##### 6B. Quartile Deviation (QD) and Interquartile Range (IQR)

![Box Plot Anatomy](images/box_plot_anatomy.png)

**Interquartile Range (IQR):**
- **Formula:** IQR = Q₃ − Q₁
- **Q₁** = 25th percentile (lower quartile)
- **Q₃** = 75th percentile (upper quartile)

**Quartile Deviation (QD) — Semi-Interquartile Range:**
```
QD = (Q₃ − Q₁) / 2
```
- QD = HALF of IQR = average deviation within the middle 50% of data
- **Good for:** Skewed data; not affected by extreme values; used in box plots

**Percentiles (P₁ to P₉₉):** ⭐⭐
- A value below which a given % of observations fall
- **P₅₀ = Median**, **P₂₅ = Q₁**, **P₇₅ = Q₃**
- **Formula for grouped data:**
```
Pₖ = L + [(kN/100 − Cf) / f] × i
Where: L = lower limit of percentile class
       k = desired percentile (e.g., 10 for P₁₀)
       N = total frequency, Cf = cumulative frequency before class
       f = frequency of percentile class, i = class interval
```
- **Ogive (cumulative frequency curve) method:** Plot cumulative frequency → draw horizontal line at kN/100 → read value from X-axis

**Worked Example (P₁₀):**
> Heights of 100 students in groups: 145-150(8), 150-155(15), 155-160(25), 160-165(30), 165-170(15), 170-175(7)
> P₁₀ = 10th value from bottom → 10×100/100 = 10 → falls in class 150-155
> P₁₀ = 150 + [(10-8)/15] × 5 = 150 + 0.67 = **150.67 cm**

**Uses of Percentiles:**
- Growth charts (pediatrics — child at 10th percentile for weight = 90% children weigh more)
- Comparing individuals to population reference values
- Identifying outliers (values below P₅ or above P₉₅)

##### 6C. Mean Deviation (MD)
- **Formula:** MD = Σ|X − X̄| / n
- **Example:** Weights: 55, 60, 65, 70, 75 (Mean = 65)
  - Deviations: |55-65|=10, |60-65|=5, |65-65|=0, |70-65|=5, |75-65|=10
  - MD = (10+5+0+5+10) / 5 = **6 kg**

##### 6D. Standard Deviation (SD) ⭐⭐⭐ MOST IMPORTANT

**Book Definition (Book 2 — Bilal):**
> "The standard deviation (S.D.) is defined as the square root of the average of the sum of squares of deviations taken from the arithmetic mean. It is also called 'Root mean square deviation' where the deviation is taken from the arithmetic mean. Standard deviation is denoted by 'σ' (Sigma)."

**Book 1:**
> "A smaller standard deviation indicates that the data points are packed around the mean, showing consistency, while a larger standard deviation indicates greater variability in the data."

- **Formula:** SD (σ) = √[Σ(X − X̄)² / (n−1)]  ← for sample
- **Tells you:** On average, how far each data point is from the mean
- **Key principle:** 68-95-99.7 rule (explained in Module 2 under Normal Distribution)
- **Example:** Recovery times (days): 7, 8, 10, 9, 6 (n=5)
  - Mean = 40/5 = 8
  - Squared deviations: (7-8)²=1, (8-8)²=0, (10-8)²=4, (9-8)²=1, (6-8)²=4
  - Sum = 10
  - Variance = 10/4 = 2.5
  - SD = √2.5 = **1.58 days**

##### 6E. Variance

**Book Definition (Book 2 — Bilal):**
> "The square of the standard deviation in a set of observations is called the variance. It is denoted by 's²' for sample variance and by 'σ²' for population variance."

- **Formula:** s² = Σ(X − X̄)² / (n−1)
- Variance = SD²  (simply square the SD)
- Variance shows squared spread — useful in ANOVA calculations

##### 6F. Standard Error (SE) ⭐⭐

**Book Definition (Book 1):**
> "The standard error (SE) measures the precision with which the sample mean estimates the population mean. The smaller the SE, the closer the sample mean is likely to be to the true population mean."

- **Formula:** SE = SD / √n
- **Different from SD!** SE measures how accurately the **sample mean** estimates the **population mean**
- As n increases, SE decreases → more precise estimate
- **Example:** Study of 50 patients, average hospital stay 7 days, SD = 3 days
  - SE = 3 / √50 = 3/7.07 = **0.42 days**
  - Interpretation: "Our sample mean of 7 days is within ±0.42 days of the true population mean"

##### 6G. Coefficient of Variation (CV)
- **Formula:** CV = (SD / Mean) × 100%
- **Use:** To compare variability of two datasets with different units or scales
- Example: Comparing variability in heights vs weights → use CV

---

#### 7. Data Presentation Methods

| Type of Data | Graph/Chart |
|-------------|-------------|
| Categorical (nominal/ordinal) | Bar chart, Pie chart |
| Continuous (frequency distribution) | Histogram, Frequency polygon |
| Cumulative frequencies | Ogive (S-curve) |
| Time-trend data | Line graph |
| Correlation between 2 variables | Scatter diagram |
| Summary stats (median, IQR, outliers) | Box-and-whisker plot |

---

#### 8. Surveys and Questionnaires (Subunit)

**Types of Questions:**
- **Closed-ended (Structured):** Pre-defined options → quantitative data
- **Open-ended (Unstructured):** Free text → qualitative data
- **Semi-structured:** Mix of both

**Types of Surveys:**
- **Online surveys:** Google Forms, SurveyMonkey — cheap, fast, needs internet
- **Paper-based:** Used in areas with low technology penetration
- **Face-to-face:** Most detailed but expensive and time-consuming

**Design Principles (for exam):**
1. Define purpose clearly
2. Know target audience
3. Choose appropriate question types
4. Keep language simple and unambiguous
5. Keep length short (prevents respondent fatigue)
6. Pilot test before main study

---

> 📦 **REVISION BOX — Module 1**
> - NOIR = 4 scales of measurement (Nominal, Ordinal, Interval, Ratio)
> - Mean for symmetric data; Median for skewed data; Mode for categorical data
> - SD measures spread within sample; SE measures precision of sample mean
> - SD ↑ = more variability; SE ↑ = less confidence in sample mean
> - Key formula: SE = SD/√n (SE decreases as sample size increases)
> - Normal distribution: Mean = Median = Mode
> - Skewed right (positive): Mode < Median < Mean
> - Confounding variable is a hidden "third variable" that can mislead research

---

### 📝 PRACTICE QUESTIONS & MODEL ANSWERS — MODULE 1

---

#### **Q1. (SAQ — 5 marks) Differentiate between qualitative and quantitative data. Classify variables into different types with suitable clinical examples.**

**Model Answer:**

**A. Qualitative vs Quantitative Data:**

| Feature | Qualitative (Categorical) Data | Quantitative (Numerical) Data |
|---------|-------------------------------|-------------------------------|
| Definition | Data that describes qualities or categories | Data that can be measured numerically |
| Nature | Non-numerical; classified into groups | Numerical; can be counted or measured |
| Subtypes | Nominal, Ordinal | Discrete, Continuous |
| Examples | Blood group (A/B/AB/O), Gender (M/F), Dosha type (Vata/Pitta/Kapha) | Age (years), Weight (kg), No. of pregnancies |
| Analysis | Frequencies, percentages, Chi-square test | Mean, SD, t-test, ANOVA |

**Scales of Measurement (NOIR mnemonic):**

| Scale | Order? | Equal intervals? | True zero? | Example |
|-------|--------|-------------------|------------|---------|
| Nominal | No | No | No | Blood group, Gender |
| Ordinal | Yes | No | No | Pain: mild/moderate/severe |
| Interval | Yes | Yes | No | Temperature in °C |
| Ratio | Yes | Yes | Yes | Weight (kg), BP (mmHg) |

**B. Types of Variables:**

| Variable Type | Definition | Clinical Example |
|--------------|-----------|-----------------|
| **Independent** (Predictor) | What the researcher manipulates (the "cause") | Drug dosage in a clinical trial |
| **Dependent** (Outcome) | What is measured (the "effect") | Reduction in blood pressure |
| **Confounding** | Influences both independent and dependent variables; creates false associations | Age in a cholesterol study |
| **Discrete** | Whole numbers only (countable) | Number of hospital admissions |
| **Continuous** | Any value in a range (measurable) | Serum cholesterol level (mg/dL) |

---

#### **Q2. (LAQ — 10 marks) The following data represents the fasting blood sugar (mg/dL) of 8 patients: 95, 110, 105, 120, 100, 115, 90, 125. Calculate the Mean, Standard Deviation, and Coefficient of Variation. Interpret your results.**

**Model Answer:**

**Given data:** X = 95, 110, 105, 120, 100, 115, 90, 125; n = 8

**Step 1: Calculate the Mean (X̄)**

Formula: X̄ = ΣX / n

ΣX = 95 + 110 + 105 + 120 + 100 + 115 + 90 + 125 = **860**

X̄ = 860 / 8 = **107.5 mg/dL**

**Step 2: Calculate Standard Deviation (SD)**

Formula: SD = √[Σ(X − X̄)² / (n − 1)]

| X | X − X̄ | (X − X̄)² |
|---|--------|-----------|
| 95 | −12.5 | 156.25 |
| 110 | +2.5 | 6.25 |
| 105 | −2.5 | 6.25 |
| 120 | +12.5 | 156.25 |
| 100 | −7.5 | 56.25 |
| 115 | +7.5 | 56.25 |
| 90 | −17.5 | 306.25 |
| 125 | +17.5 | 306.25 |
| **Total** | **0** | **Σ = 1050.00** |

Variance (s²) = 1050 / (8 − 1) = 1050 / 7 = **150.00**

SD = √150.00 = **12.25 mg/dL**

**Step 3: Calculate Coefficient of Variation (CV)**

Formula: CV = (SD / X̄) × 100

CV = (12.25 / 107.5) × 100 = **11.40%**

**Step 4: Interpretation**

- The **mean fasting blood sugar** of this group is **107.5 mg/dL**, which falls within the normal range (70–110 mg/dL), though on the higher end.
- The **SD of 12.25 mg/dL** indicates moderate spread around the mean — individual values typically range from about 95.25 to 119.75 mg/dL (Mean ± 1 SD).
- The **CV of 11.40%** shows relatively low variability (CV < 15% is generally considered low), meaning the data is fairly homogeneous.
- **Clinical significance:** This group shows borderline fasting blood sugar with low variability, suggesting consistent readings. Further investigation with HbA1c or oral glucose tolerance test may be warranted for values above 110 mg/dL.

---

#### **Q3. (SAQ — 5 marks) Differentiate between Standard Deviation (SD) and Standard Error (SE). When would you use each? Give an example.**

**Model Answer:**

| Feature | Standard Deviation (SD) | Standard Error (SE) |
|---------|------------------------|---------------------|
| **Measures** | Spread/variability **within** the data | Precision of the **sample mean** as an estimate of the population mean |
| **Formula** | SD = √[Σ(X−X̄)²/(n−1)] | SE = SD/√n |
| **Depends on** | How scattered data points are | Sample size (n) |
| **As n increases** | SD stays roughly the same | SE decreases (estimate becomes more precise) |
| **Used for** | Describing variability in data | Constructing confidence intervals and hypothesis tests |
| **Reported in** | Descriptive statistics | Inferential statistics |

**Example:**

In a study of 100 patients, the average systolic BP is 130 mmHg with SD = 15 mmHg.

- SD = 15 mmHg → individual blood pressures typically vary by ±15 from the mean
- SE = 15/√100 = 15/10 = **1.5 mmHg** → the sample mean of 130 is likely within ±1.5 mmHg of the true population mean

**Rule of thumb:** Report **SD** when describing a sample; use **SE** when making inferences about the population.

---

## MODULE 2: PROBABILITY, DISTRIBUTIONS, SAMPLING & SAMPLE SIZE

### M2.U1 — Probability & Probability Distributions ⭐⭐⭐ (HIGHEST PRIORITY)
> *Status: Complete (Book 1)*

---

#### 1. What is Probability?

**Book Definition (Book 2 — Bilal):**
> "Probability is the study of 'chance'. The probability is the ratio of occurrence of favourable event. Probability is expressed by the symbol 'P'. It ranges from 0–1."

> **In Simple Words:** Probability = Branch of mathematics that quantifies **uncertainty**. It gives a number between 0 and 1 indicating how likely an event is to occur.

**Formula:**
```
P(E) = Number of favorable outcomes / Total number of possible outcomes
```

- P = 0 → Impossible event
- P = 1 → Certain event
- P between 0 and 1 → Probable event

**Ayurveda Connection (Book 1):**
> "The concept of probability is inherently present in Ayurveda diagnosis."
> *Charaka Samhita* uses the term "प्रायः" (prāyaḥ = usually) — acknowledging that most diseases affect patients with certain conditions, not all. This reflects early probabilistic reasoning in Ayurveda!
> *Sloka Ref:* "वेल्लेल् बे: अे: अते तेरिसुफेक्यूत्त्र सत् पग् व्रेअत्सरेरक तेन्स वेच्फ्त्रा: | (च.सू. 4.21/14)"

---

#### 2. Key Types of Events

| Event Type | Description | Example |
|------------|-------------|---------|
| **Mutually Exclusive** | Cannot occur together | Head AND Tail on same coin toss |
| **Exhaustive Events** | Cover all possibilities | Getting 1,2,3,4,5,6 on a die |
| **Independent** | One event doesn't affect other | Blood test result and developing flu |
| **Complementary** | Sum of probabilities = 1 | Disease curable vs incurable |
| **Impossible Event** | P = 0 | Rolling 9 on a 6-sided die |

---

#### 3. Laws of Probability ⭐⭐

##### Addition Rule (OR)
- **For mutually exclusive events:** P(A or B) = P(A) + P(B)
- **For non-mutually exclusive events:** P(A or B) = P(A) + P(B) − P(A and B)

**Example:** 30% patients get side effects from Drug A, 20% from Drug B, 10% from both.
- P(side effects from A or B) = 0.30 + 0.20 − 0.10 = **0.40 (40%)**

##### Complementary Rule
- P(Not A) = 1 − P(A)

**Example:** If 70% patients respond to a drug → P(not responding) = 1 − 0.7 = **0.30**

##### Multiplication Rule (AND) — for independent events
- P(A and B) = P(A) × P(B)

**Example:** Drug A side effects P=0.3, Drug B side effects P=0.2 (independent)
- P(both) = 0.3 × 0.2 = **0.06 (6%)**

##### Conditional Probability
- P(A|B) = P(A and B) / P(B)
- Reads as: "Probability of A given B has occurred"

**Example:** Probability of lung cancer GIVEN that person is a smoker:
- P(Lung Cancer | Smoker) = P(Lung Cancer and Smoker) / P(Smoker)

---

#### 3B. Types of Probability ⭐⭐ (Book 2 — Bilal Addition)

> **Three philosophical schools of probability** — examiners love asking "which type" or "what is Bayesian probability?"

| Type | Also Called | Definition | Example |
|------|------------|------------|---------|
| **Subjective / Personal Probability** | Bayesian Probability | Based on personal belief/experience — assigned by individuals between 0 and 1 | A clinician says "I think 70% chance this is malaria" |
| **Relative Probability** | Frequentist Probability | Based on actual observations over many repeated experiments | Drug cures 80% of patients from 1000 cases observed |
| **Priori Probability** | Classical / Mathematical | Assumes all outcomes are equally likely — calculated theoretically | P(Head) = 1/2, P(6 on die) = 1/6 |

**Bayesian Probability (Bayes' Theorem):** ⭐⭐
```
P(A|B) = P(B|A) × P(A)
         ─────────────
              P(B)

Where:
  P(A|B) = Probability of A given B is true (Posterior probability)
  P(B|A) = Probability of B given A is true (Likelihood)
  P(A)   = Prior probability of A
  P(B)   = Prior probability of B (must ≠ 0)
```

**Real-life example of Bayes' Theorem:**
> A new diagnostic test for COVID has:
> - Sensitivity = 90% → P(positive test | COVID) = 0.90
> - Disease prevalence = 5% → P(COVID) = 0.05
> - P(positive test) = 0.12 (overall)
>
> P(COVID | positive test) = (0.90 × 0.05) / 0.12 = **0.375 = 37.5%**
>
> *(Even with positive test, only 37.5% chance of truly having COVID if prevalence is low — this is the essence of PPV!)*

**Uses of Probability (exam-ready list):**
1. Estimate error in sampling
2. Fix sample size
3. Predict confidence intervals (normal limits)
4. Test statistical significance
5. Predict curability, survival rate, expectation of life

---

#### 4. Normal Distribution ⭐⭐⭐

> The MOST IMPORTANT probability distribution in statistics!

![Normal Distribution Bell Curve](images/normal_distribution_bell_curve.png)

**Book Definition (Book 1):**
> "In statistics, the normal distribution is a fundamental tool used to analyze real-world data, particularly in natural and medical phenomena. It is the foundation of many statistical methods and concepts like sampling distributions, standard error, and confidence intervals."

**Book 2 (Bilal) — Properties of Normal Distribution Curve:**
> 1. "It is a bell shaped symmetrical curve."
> 2. "It varies from minus infinity (−∞) to plus infinity (+∞)."
> 3. "Mean, median and mode coincide i.e. Mean = Median = Mode."
> 4. "Approximately 68% (exactly 68.27%) of the observations may lie in the interval (mean ± 1 SD)."
> 5. "The normal distribution in which mean = 0, S.D. = 1 is called a standard normal distribution."

> **In Simple Words:** A symmetric, bell-shaped frequency distribution where most values cluster around the mean, with fewer values as you move further away.

**Properties:**
1. **Symmetric** around the mean
2. **Mean = Median = Mode** (all at center)
3. **Bell-shaped curve** (Gaussian curve)
4. **Asymptotic** — tails never touch the x-axis (varies from −∞ to +∞)
5. **Total area under curve = 1** (100% probability)
6. Defined by 2 parameters: Mean (μ) and Standard deviation (σ)
7. When Mean = 0 and SD = 1 → **Standard Normal Distribution** (Z-distribution)

**The 68-95-99.7 Rule (Empirical Rule):** ⭐⭐⭐

> See the bell curve diagram above — 68% within ±1σ, 95% within ±2σ, 99.7% within ±3σ

**Real-life Example:**
- Systolic BP of adults: Mean = 120 mmHg, SD = 10 mmHg
  - 68% of adults have BP between 110-130 mmHg
  - 95% of adults have BP between 100-140 mmHg
  - 99.7% of adults have BP between 90-150 mmHg

**Chapati example from book:** In a hostel, if you plot how many chapati students eat at dinner — most eat 3-4, very few eat 1 or 8+. This forms a normal bell curve!

**Z-score (Standardization):**
```
Z = (X − μ) / σ
```
- Converts any normal distribution to **Standard Normal Distribution** (mean=0, SD=1)
- Allows comparison between datasets with different units

**Tests for Normality:**
- **Shapiro-Wilk test** (best for small samples, n<50): p>0.05 → data is normal
- **Kolmogorov-Smirnov (K-S) test** (for large samples): p>0.05 → data is normal
- **Anderson-Darling test**: similar to K-S but more powerful

---

![Common Probability Distributions Comparison](images/probability_distributions_comparison.png)

#### 5. Binomial Distribution

**Use when:**
- Fixed number of trials (n)
- Each trial has only TWO outcomes (success/failure)
- Each trial is INDEPENDENT
- Probability of success (p) remains constant

**Formula:**
```
P(X = k) = C(n,k) × p^k × (1-p)^(n-k)
```
- n = number of trials
- k = number of successes
- p = probability of success on each trial

**Mean = np**; **Variance = np(1-p)**

**Medical Example:** 
- A drug cures 70% of patients. If 10 patients are treated, what is the probability that exactly 7 are cured?
- n=10, k=7, p=0.7 → Apply binomial formula

---

#### 6. Poisson Distribution

**Use when:**
- Counting RARE EVENTS in a fixed time/space
- Events occur independently
- Average rate (λ) is constant

**Formula:**
```
P(X = k) = (e^(-λ) × λ^k) / k!
```
- λ = average number of events (mean = variance = λ)
- e = 2.718...

**Medical Examples:**
- Number of emergency patients arriving per hour at a hospital
- Number of rare adverse drug reactions in a clinical trial
- Number of bacterial colonies per culture plate

**Key difference from Binomial:** Poisson is for RARE events with large n and small p.

---

#### 7. Sampling Distribution, Standard Error (SE) & Point Estimates

**Sampling Distribution:** ⭐⭐
> If you take MANY samples of the same size (n) from a population and calculate the mean of each sample, the distribution of all those sample means is called the **sampling distribution of the mean**.

**Key properties:**
- Mean of all sample means = Population mean (μ)
- SD of all sample means = Standard Error (SE) = σ/√n
- Shape: Approaches **normal distribution** as n increases (Central Limit Theorem!)

> **Analogy:** If 100 different researchers each collect 50 BP readings from the same population, their 100 different mean BPs would form a sampling distribution — tightly clustered around the true population mean.

**Point Estimate:** A single value used to estimate a population parameter
- Sample mean (X̄) estimates population mean (μ)
- Sample proportion (p̂) estimates population proportion (P)
- Sample variance (s²) estimates population variance (σ²)

**Standard Error (SE) of Mean:**
```
SE = SD / √n
```
- SE measures how much the sample mean is likely to differ from the true population mean
- **As n increases → SE decreases → more precise estimate**

**Example:** 
- Blood pressure study: 50 patients, mean = 130 mmHg, SD = 15 mmHg
- SE = 15/√50 = 15/7.07 = **2.12 mmHg**
- Interpretation: Our sample mean of 130 mmHg is on average 2.12 mmHg away from true population mean

---

#### 8. Confidence Interval (CI) ⭐⭐⭐

**Book Definition (Book 1):**
> "A confidence interval (CI) is a range of values that is likely to contain the population parameter (such as the mean) based on the sample data. It is often associated with a confidence level, such as 95%, which indicates that we are 95% confident that the true population parameter lies within the interval."

**Book 2 (Bilal):**
> "In a normal distribution, 95% of sample means lie in confidence interval of mean ± 1.96 S.E. The probability or relative frequency of such occurrence by chance will be 5% or 0.05 i.e. once in 20 times."

> **In Simple Words:** Confidence Interval = A range of values that is likely to contain the true population parameter with a certain level of confidence.

**Formula for 95% CI:**
```
CI = X̄ ± Z × SE    [or]    CI = X̄ ± 1.96 × (SD/√n)
```

**Critical Z values:**
| Confidence Level | Z value |
|-----------------|---------|
| 90% | 1.645 |
| **95%** | **1.96** |
| 99% | 2.576 |

**Worked Example:**
- Sample of 100 patients: Mean weight = 70 kg, SD = 8 kg
- SE = 8/√100 = 0.8
- 95% CI = 70 ± (1.96 × 0.8) = 70 ± 1.568
- **95% CI = 68.43 to 71.57 kg**
- Interpretation: "We are 95% confident that the true average weight of the population lies between 68.43 and 71.57 kg"

**Another Example:**
- 64 patients, mean cholesterol = 200 mg/dL, SD = 15 mg/dL
- SE = 15/√64 = 1.875
- 95% CI = 200 ± (1.96 × 1.875) = 200 ± 3.675
- **95% CI = 196.3 to 203.7 mg/dL**

**Key Points for Exam:**
- Narrow CI = Precise estimate (large n)
- Wide CI = Less certain (small n or high variability)
- If CI for treatment effect does NOT include zero → statistically significant
- 95% CI means: If we repeated this study 100 times, 95 of the CIs would contain the true value

---

> 📦 **REVISION BOX — M2.U1 Probability & Distributions**
> - P(E) = Favorable outcomes / Total outcomes
> - Addition rule: P(A or B) = P(A) + P(B) − P(A and B)
> - Multiplication (independent): P(A and B) = P(A) × P(B)
> - Complementary: P(not A) = 1 − P(A)
> - Normal distribution: symmetric, bell-shaped, Mean=Median=Mode
> - 68-95-99.7 rule: ±1SD=68%, ±2SD=95%, ±3SD=99.7%
> - Z = (X−μ)/σ (standardizes to Standard Normal Distribution)
> - Binomial: for binary outcomes in fixed n trials; Mean=np
> - Poisson: for rare events; Mean = Variance = λ
> - SE = SD/√n (decreases as n increases)
> - 95% CI = X̄ ± 1.96 × SE

---

### M2.U2 — Sampling Techniques & Sample Size ⭐⭐
> *Status: Complete (Book 1)*

---

#### 1. Key Terms

| Term | Definition | Example |
|------|-----------|---------|
| **Population** | Entire group of interest | All diabetic patients in India |
| **Sample** | A subset selected from population | 100 diabetic patients from 3 hospitals |
| **Parameter** | Numerical measure of POPULATION (μ, σ) | True mean BP of all Indians |
| **Statistic** | Numerical measure of SAMPLE (X̄, s) | Mean BP of our 100 patients |
| **Sampling bias** | Systematic error in selecting sample | Enrolling only rich patients |

---

#### 2. Why Random Sampling?

Random sampling ensures:
1. **Unbiased selection** — every person has equal chance
2. **Generalizability** — findings apply to whole population
3. **Accuracy & Precision** — smaller sampling error
4. Removes **selection bias**, **researcher bias**, **ecological bias**

---

#### 3. Probability (Random) Sampling Methods ⭐⭐

![Sampling Techniques Classification](images/sampling_techniques_tree.png)

##### 3A. Simple Random Sampling (SRS)
- Every member has **equal and independent** chance of selection
- Methods: Lottery method, Random number table, Computer random
- **Limitation:** Impractical for large scattered populations

**Ayurveda Example:** 100 patients with Amavata in a register → assign numbers 001-100 → use random number table to pick 20 patients

##### 3B. Systematic Random Sampling
- Select every k-th individual from a list
- k = Population size / Sample size
- Choose random starting point within first k individuals
- **Example:** 500 patients, need 50 → k = 500/50 = 10 → start at patient #4, then pick #14, #24, #34...
- **Risk:** If there is a periodic pattern in the list, can introduce bias

##### 3C. Stratified Random Sampling
- Divide population into **strata** (subgroups) based on characteristic (age, gender, disease severity)
- Randomly sample from each stratum in proportion to its size
- **Best for:** Heterogeneous populations; ensures all subgroups are represented

**Ayurveda Example:** Study on arthritis herb → divide patients into mild, moderate, severe arthritis strata → random sample from each → ensures all severity levels represented

##### 3D. Cluster Sampling
- Divide population into **clusters** (geographical units, hospitals, schools)
- **Randomly select some WHOLE clusters** and study all members within them
- **Best for:** Large, geographically dispersed populations
- **Cost-effective** but higher sampling error if clusters are not homogeneous

**Example:** National survey on Ayurveda usage → randomly select 5 districts (clusters) → study ALL practitioners in those districts

##### 3E. Multistage Sampling
- Sampling done in multiple phases/stages
- Level 1: Select districts → Level 2: Within districts, select hospitals → Level 3: Within hospitals, select patients
- **Best for:** National/large-scale surveys

**Comparison Table:**

| Method | Best For | Risk |
|--------|----------|------|
| Simple Random | Small, accessible populations | Impractical for large populations |
| Systematic | List-based populations | Periodic pattern bias |
| Stratified | Heterogeneous populations | Needs population information |
| Cluster | Large, dispersed populations | High error if clusters not homogeneous |
| Multistage | National surveys | Complexity, multiple stages of bias |

---

#### 4. Non-Probability (Non-Random) Sampling Methods

**Book Definition (Book 2 — Bilal):**
> "The sampling technique in which probability of selection of each item cannot be assigned is called non-probability or non-random sampling. It is selected with a conscious bias and is not the representative of the population under study."

| Method | Description | Use |
|--------|-------------|-----|
| **Convenience Sampling** | Select whoever is easily available | Preliminary/exploratory research only |
| **Purposive (Judgmental)** | Researcher deliberately selects based on expertise | When specific types needed |
| **Quota Sampling** | Fill pre-set quotas for subgroups (but NOT randomly within subgroup) | Market research |
| **Snowball Sampling** | Existing participants recruit new participants | Hard-to-reach populations (drug users, tribal groups) |

> **Warning:** Non-probability sampling CANNOT be generalized to the population. Results are NOT statistically representative!

---

#### 5. Sample Size Determination ⭐⭐

**Why is sample size important?**
- Too small → underpowered study → may miss real effects (Type II error)
- Too large → wasteful, unethical (patients exposed unnecessarily), costly

**Factors affecting sample size:**
1. **Effect size (d)** — how large a difference are you trying to detect? Smaller effect → bigger n needed
2. **Population variability (σ or p)** — more variable → bigger n needed
3. **Confidence level** — 95% vs 99%? Higher confidence → bigger n
4. **Power (1-β)** — usually set at 80% or 90%; higher power → bigger n
5. **Type of study** — 1-sample, 2-sample, proportion, RCT → different formulas

**Key Formulas:**

**For estimating a MEAN (descriptive study):**
```
n = Z² × σ² / d²
```
- Z = Z-value for desired CI (1.96 for 95%)
- σ = population standard deviation (from pilot study or literature)
- d = desired precision (margin of error)

**For estimating a PROPORTION (descriptive study):**
```
n = Z² × p × q / d²
```
- p = expected proportion, q = 1-p
- **When p is unknown:** Use p=0.5 (gives maximum n)

**For comparing TWO MEANS (analytical study/RCT):**
```
n = 2σ²(Zα + Zβ)² / d²
```
- Zα = Z-value for significance level (1.96 for α=0.05 two-tailed)
- Zβ = Z-value for power (0.84 for 80% power, 1.28 for 90% power)
- d = expected difference between means

**For comparing TWO PROPORTIONS:**
```
n = [Z√(2P̄Q̄) + Z√(p₁q₁+p₂q₂)]² / (p₁−p₂)²
```

**Worked Example:**
A researcher wants to estimate average cholesterol level within ±5 mg/dL, with 95% confidence. SD from literature = 25 mg/dL.
- n = (1.96)² × (25)² / (5)² = 3.84 × 625 / 25 = **96 patients**

**What if unknown parameters?**
- Do a **pilot study** to estimate σ or p
- Refer to **previous literature**
- Use **conservative assumptions** (p=0.5 for proportions)
- Consult a statistician

---

> 📦 **REVISION BOX — M2.U2 Sampling & Sample Size**
> - Probability sampling = each person has known, non-zero chance
> - SRS → Systematic → Stratified → Cluster → Multistage (increasing complexity)
> - Non-probability sampling: Convenience, Purposive, Quota, Snowball (non-generalizable)
> - Sample size ↑ when: Effect size ↓, Variability ↑, Confidence level ↑, Power ↑
> - n for proportion (unknown p) = Z² × 0.25/d² (use p=0.5)
> - n for mean = Z² × σ²/d²
> - Pilot study helps estimate unknown parameters for sample size calculation

---

### 📝 PRACTICE QUESTIONS & MODEL ANSWERS — MODULE 2

---

#### **Q1. (LAQ — 10 marks) Explain probability and non-probability sampling techniques with examples. When would you prefer each in Ayurvedic research?**

**Model Answer:**

**Sampling** is the process of selecting a subset (sample) from a larger group (population) for study. The goal is to draw conclusions about the population based on sample data.

![Sampling Techniques Overview](images/sampling_techniques_tree.png)

**A. Probability Sampling (Random Sampling)**

Each member of the population has a **known, non-zero chance** of being selected. Results are **generalizable** to the population.

| Technique | Method | Example in Ayurveda |
|-----------|--------|---------------------|
| **Simple Random Sampling (SRS)** | Every individual has equal chance; use lottery/random number table | Selecting 50 patients from a list of 500 OPD patients using a random number generator |
| **Systematic Sampling** | Select every kᵗʰ individual from a list (k = N/n) | From 1000 patients, select every 10th patient (k = 1000/100 = 10) |
| **Stratified Sampling** | Divide population into strata (subgroups), then SRS within each stratum | Divide patients by Prakriti (Vata/Pitta/Kapha), then randomly sample from each group |
| **Cluster Sampling** | Divide into clusters (geographic/natural groups), randomly select clusters, study all in selected clusters | Select random PHCs from a district, study all patients in those PHCs |
| **Multistage Sampling** | Combination — select clusters, then sub-sample within clusters | Select districts → select PHCs → select patients from each PHC |

**B. Non-Probability Sampling (Non-Random)**

Selection is **not random**; some individuals have zero chance. Results are **not generalizable** but useful in specific situations.

| Technique | Method | Example |
|-----------|--------|---------|
| **Convenience Sampling** | Whoever is available/easy to access | Studying patients who happen to visit the OPD on a given day |
| **Purposive (Judgmental)** | Researcher selects based on specific criteria | Selecting only Vata Prakriti patients for a Vata-specific study |
| **Quota Sampling** | Non-random version of stratified; fill quotas for subgroups | Recruit 30 males, 30 females — but not randomly |
| **Snowball Sampling** | Existing participants recruit others (chain referral) | Studying rare disease patients — each patient refers others |

**C. When to Prefer Each:**

| Situation | Preferred Method | Reason |
|-----------|-----------------|--------|
| Large-scale epidemiological survey | Probability (Stratified/Cluster) | Generalizability needed |
| Pilot study / feasibility | Non-probability (Convenience) | Quick, inexpensive |
| Study of rare conditions (e.g., rare Ayurvedic toxicity) | Snowball sampling | Difficult to find participants |
| RCT (clinical trial) | Probability (SRS) | Minimizes selection bias |

---

#### **Q2. (SAQ — 5 marks) Calculate the 95% confidence interval for the mean systolic blood pressure if n = 50, mean = 130 mmHg, and SD = 15 mmHg. Interpret the result.**

**Model Answer:**

**Given:** n = 50, X̄ = 130 mmHg, SD = 15 mmHg, Confidence level = 95%

**Step 1: Calculate Standard Error (SE)**

Formula: SE = SD / √n

SE = 15 / √50 = 15 / 7.07 = **2.12 mmHg**

**Step 2: Find the Z-value for 95% CI**

For 95% confidence interval (two-tailed), Z = **1.96**

**Step 3: Calculate the Confidence Interval**

Formula: 95% CI = X̄ ± Z × SE

95% CI = 130 ± 1.96 × 2.12

95% CI = 130 ± 4.16

**95% CI = (125.84, 134.16) mmHg**

**Step 4: Interpretation**

We are **95% confident** that the **true population mean** systolic blood pressure lies between **125.84 mmHg and 134.16 mmHg**.

This means if we repeated this study 100 times with different samples (each n=50), approximately 95 of those 100 confidence intervals would contain the true population mean.

**Clinical relevance:** The entire CI falls within the pre-hypertension range (120–139 mmHg), so this population is at risk and may benefit from lifestyle modifications.

---

#### **Q3. (SAQ — 5 marks) Explain Standard Normal Distribution. A patient's cholesterol is 230 mg/dL when the population mean is 200 mg/dL and SD is 15 mg/dL. Calculate the z-score and interpret.**

**Model Answer:**

**Standard Normal Distribution:**
- A normal distribution that has been **standardized** so that Mean (μ) = 0 and SD (σ) = 1
- Any normal distribution can be converted to standard normal using the **z-transformation**
- The z-score tells how many standard deviations a value is from the mean

![Normal Distribution Bell Curve](images/normal_distribution_bell_curve.png)

**Properties of Normal Distribution:**
- Bell-shaped, symmetric about the mean
- Mean = Median = Mode
- 68-95-99.7 rule: 68% data within ±1 SD, 95% within ±2 SD, 99.7% within ±3 SD
- Total area under the curve = 1

**Numerical Calculation:**

**Given:** X = 230 mg/dL, μ = 200 mg/dL, σ = 15 mg/dL

**Formula:** Z = (X − μ) / σ

Z = (230 − 200) / 15 = 30 / 15 = **+2.0**

**Interpretation:**
- The patient's cholesterol is **2 standard deviations above** the population mean
- From the Z-table, Z = 2.0 corresponds to a cumulative probability of 0.9772
- This means **97.72%** of the population has cholesterol below 230 mg/dL
- Only **2.28%** of the population has cholesterol higher than this patient
- **Clinical conclusion:** This patient's cholesterol is significantly elevated compared to the general population and falls outside the 95% reference range (Mean ± 2SD = 170–230 mg/dL). Intervention is recommended.

---

## MODULE 3: TESTS OF SIGNIFICANCE & PARAMETRIC TESTS

### M3.U1 — Testing of Hypothesis ⭐⭐⭐
> *Status: Complete (Book 1)*

![Hypothesis Testing Decision Flowchart](images/hypothesis_testing_flowchart.png)

---

#### 1. What is Hypothesis Testing?

**Book Definition (Book 2 — Bilal):**
> "Testing of hypothesis — The word testing of hypothesis signifies the testing of one's claim over the other. It is defined as the methodology that is used to see whether the difference between the sample estimate (statistic) and the true value of population (parameter) or between two or more sample estimates themselves is due to sampling variation or otherwise."

**Book 1:**
> "Hypothesis testing is to evaluate whether the observed data provides enough evidence to reject the null hypothesis in favor of the alternative hypothesis."

> **In Simple Words:** Hypothesis testing = A systematic procedure to evaluate whether observed data provides enough evidence to reject a pre-defined assumption (null hypothesis) in favor of an alternative.

**Real-life analogy:** Think of a **security checkpoint** at an airport:
- The machine must balance: "alerting when there is a real threat" vs "not falsely alarming innocent passengers"
- This mirrors the trade-off between Type I and Type II errors in statistics!

---

#### 2. Null and Alternate Hypothesis

**Book Definitions (Book 1):**
> **Null Hypothesis (H₀):** "The null hypothesis is a statement that assumes no effect, or no difference between the variables being tested. It represents a baseline position. In statistical terms, it's the hypothesis that differences are due to chance or random error rather than a real effect."
> **Alternative Hypothesis (H₁):** "This hypothesis proposes that there is a significant effect or relationship between the variables."

**Book 2 (Bilal):**
> "If hypotheses are formulated in some measurable terms, it is called statistical hypothesis. A statistical hypothesis may be true or false. For acceptance or rejection of such hypothesis need some scientific approach, termed as 'Testing of hypothesis', and the statistical tools that are used to do these tests are called 'Tests of significance'."

| | Null Hypothesis (H₀) | Alternate Hypothesis (H₁) |
|--|---------------------|--------------------------|
| **Says** | No difference / No effect exists | A difference / Effect exists |
| **Status** | Default assumption (innocent until proven guilty) | What researcher wants to prove |
| **Action** | We either Reject H₀ or Fail to Reject H₀ | We NEVER "accept H₁" directly |

**Example:** A new drug is tested for blood pressure reduction:
- H₀: Drug has NO effect on blood pressure (no difference from placebo)
- H₁: Drug DOES lower blood pressure

**One-tailed vs Two-tailed test:**
- **One-tailed:** Directional — "Drug A is BETTER than Drug B" → test only in one direction
- **Two-tailed:** Non-directional — "Drug A is DIFFERENT from Drug B" → test in both directions (more common, more conservative)

---

#### 3. Type I and Type II Errors ⭐⭐⭐

**Book Definitions (Book 1):**
> **Type I Error:** "Incorrectly rejecting the null hypothesis when it is actually true. It concludes that there is an effect when there isn't one." (False Positive)
> **Type II Error:** "Failing to reject the null hypothesis when it is actually false." (False Negative) — "The error that occurs when the null hypothesis is not rejected when it is actually false, leading to a false negative conclusion."

> **Mnemonic:** "Innocent wrongly Convicted (Type I) vs Guilty wrongly Freed (Type II)"

![Type I and Type II Errors](images/type1_type2_errors.png)

| | H₀ is Actually TRUE | H₀ is Actually FALSE |
|--|---------------------|----------------------|
| **We Reject H₀** | **Type I Error (α)** — FALSE POSITIVE | Correct Decision (Power) |
| **We Fail to Reject H₀** | Correct Decision | **Type II Error (β)** — FALSE NEGATIVE |

**Type I Error (α) — False Positive:**
- Rejecting H₀ when it is actually TRUE
- Concluding there IS an effect when there is NONE
- Example: Approving a cancer drug that doesn't actually work → waste of resources, patient harm
- Controlled by the **significance level (α)**

**Type II Error (β) — False Negative:**
- Failing to reject H₀ when it is actually FALSE
- Missing a real effect — "false sense of security"
- Example: Concluding a vaccine doesn't work when it actually does → preventable disease burden
- Controlled by the **power of the test**

**Medical Consequences:**
- Type I error consequences: Using ineffective/harmful treatment, wasting resources
- Type II error consequences (often MORE DANGEROUS): Missing effective treatment, allowing disease to progress unchecked

**Trade-off:** Reducing α (Type I) tends to increase β (Type II). You can't eliminate both simultaneously without increasing sample size.

---

#### 4. Level of Significance (α)

**Book Definition (Book 1):**
> "The significance level (α) is the threshold for determining whether to reject the null hypothesis. Increasing the significance level (e.g., from 0.01 to 0.05) makes it easier to reject the null hypothesis, thus increasing the power, but also increases the risk of a Type I error (rejecting H₀ when it is true)."

- **Standard value:** α = 0.05 (5%) — most common in medical research
- **Strict value:** α = 0.01 (1%) — when consequences of Type I error are very serious

> **Meaning of α = 0.05:** "I am willing to accept a 5% chance of falsely rejecting the null hypothesis"

---

#### 5. Power of the Test (1-β) ⭐⭐

- **Power** = 1 − β = Probability of correctly rejecting a false H₀
- = Probability of detecting a real effect when it actually exists
- **Standard:** Power ≥ 80% (β ≤ 0.20) is acceptable
- **Better:** Power ≥ 90% (β ≤ 0.10)

**Factors that increase Power:**
1. Increase **sample size** (most important!)
2. Increase **effect size** (larger true difference)
3. Increase **α** (but this increases Type I error)
4. Reduce **variability** (SD)

**Example:** Testing vaccine effectiveness in 50 vs 5000 participants — the study with 5000 has much higher power to detect small differences in infection rates.

---

#### 6. p-value ⭐⭐⭐

**Book Definition (Book 2 — Bilal):**
> "p-value is defined as the probability of obtaining a result equal to or more extreme than what was actually observed, assuming that the hypothesis under consideration is true."
> "A small p-value (< 0.05) indicates strong evidence against the null hypothesis (H₀), so it is rejected. A large p-value (> 0.05) indicates weak evidence against null hypothesis, so it fails to reject."

> **In Simple Words:** p-value = The probability of getting results as extreme as (or more extreme than) the observed data, **assuming H₀ is true**.

**Interpretation:**
- **p < 0.05** → Results are statistically significant → Reject H₀
- **p > 0.05** → Results are NOT statistically significant → Fail to reject H₀
- **p < 0.01** → Strong evidence against H₀
- **p < 0.001** → Very strong evidence against H₀

**What p-value DOES NOT mean:**
- It does NOT mean the probability that H₀ is true
- It does NOT measure the size or importance of an effect
- Small p-value does NOT mean the result is clinically important!

**Drug Trial Example:**
- A drug lowers blood pressure by 2 mmHg in a study of 10,000 patients
- This tiny difference might be statistically significant (p<0.001) due to large n
- But clinically, 2 mmHg reduction is NOT meaningful!

---

#### 7. Statistical Significance vs Clinical Significance ⭐⭐

> This is a crucial distinction — often asked in exams!

| Aspect | Statistical Significance | Clinical Significance |
|--------|--------------------------|----------------------|
| **Measures** | Whether effect is likely due to chance | Whether effect is large enough to matter in practice |
| **Determined by** | p-value (<0.05) | Effect size, clinical judgment |
| **Affected by** | Sample size | Magnitude of effect |
| **Issue** | Large n can make trivial effects significant | Small effect may not help patients |

**Examples:**
- A drug reduces systolic BP by 2 mmHg, p=0.001 → Statistically significant but NOT clinically significant
- An herbal remedy reduces pain by 3 points on a 10-point scale, p=0.04 → Statistically AND clinically significant

**Confidence Intervals help here:** If 95% CI for drug effect = (1.9, 2.1) → the drug is statistically significant but the effect is tiny.

---

#### 8. Steps in Hypothesis Testing

> **Mnemonic: SCAHCR** — State, Choose, Assign, Calculate, Compare, Report

1. **State** the hypotheses (H₀ and H₁)
2. **Choose** the appropriate statistical test
3. **Assign** significance level (α = 0.05 usually)
4. **Calculate** the test statistic
5. **Compare** test statistic with critical value (or compare p-value with α)
6. **Report** conclusion — Reject or Fail to Reject H₀

---

> 📦 **REVISION BOX — M3.U1 Hypothesis Testing**
> - H₀ = no difference; H₁ = difference exists
> - Type I (α) = False Positive = rejecting true H₀
> - Type II (β) = False Negative = missing real effect
> - Power = 1-β; aim for ≥ 80%
> - p<0.05 → statistically significant (reject H₀)
> - Statistical significance ≠ clinical significance
> - Large n → small p-value even for tiny unimportant differences
> - One-tailed test for directional hypothesis; two-tailed for any difference

---

### M3.U2 — Parametric Tests ⭐⭐⭐ (HIGHEST PRIORITY)
> *Status: Complete (Book 1)*

---

#### 1. What Are Parametric Tests?

> **Parametric tests** = Statistical tests that assume the data follows a **specific distribution** (usually Normal distribution) and use population **parameters** (μ, σ).

**When to use Parametric Tests:**
- Data is continuous, normally distributed
- Sample size is large (Central Limit Theorem applies)
- Population variance is known (for Z-test) or unknown (for t-test)

---

#### 2. Z-Test ⭐⭐

**When to apply Z-test:**
- Sample size is **large (n ≥ 30)**
- Population variance/SD is **known**
- Data is normally distributed (or n is large enough for CLT to apply)

**Central Limit Theorem (CLT):** As sample size → ∞, the distribution of sample means approaches Normal distribution regardless of the original population distribution. This justifies using Z-test for large samples.

**Types of Z-test:**

| Type | Use |
|------|-----|
| One-sample Z-test | Compare sample mean with known population mean |
| Two-sample Z-test | Compare means of two large independent samples |
| Z-test for proportions | Compare proportions between groups or with known value |

**Z-test Formula (One-sample):**
```
Z = (X̄ − μ₀) / (σ/√n)
```
- X̄ = sample mean, μ₀ = hypothesized population mean
- σ = known population SD, n = sample size

**Critical Z values (for rejection):**
- One-tailed: Z > 1.645 (α=0.05) or Z > 2.33 (α=0.01)
- Two-tailed: |Z| > 1.96 (α=0.05) or |Z| > 2.576 (α=0.01)

**Worked Example — One-sample Z-test:**
> A delivery shop claims average delivery time is ≤30 minutes (σ=5 min). Sample of 49 orders shows mean=32 minutes. Test at 5% significance.
- H₀: μ ≤ 30; H₁: μ > 30 (one-tailed)
- Z = (32−30) / (5/√49) = 2/0.714 = **2.8**
- Critical Z (one-tailed, α=0.05) = 1.645
- 2.8 > 1.645 → **Reject H₀** → Delivery time IS significantly longer than claimed

**Z-test for Proportion Example:**
> A study claims 70% of patients recover. Sample of 100 patients, 60 recover.
- p̂ = 0.60, p₀ = 0.70
- SE = √(0.70 × 0.30/100) = 0.0458
- Z = (0.60−0.70)/0.0458 = **−2.18**
- |Z| > 1.96 → Reject H₀ → Recovery rate IS significantly different from 70%

---

#### 3. Student's t-Test ⭐⭐⭐

> Named after William Gosset, who published under pseudonym "Student"!

**When to use t-test (vs Z-test):**
- Sample size is **small (n < 30)**
- Population SD is **UNKNOWN**
- Data is normally distributed (or approximately normal)

**Key Assumptions:**
1. Random, independent sample
2. Continuous data, normally distributed
3. Homogeneity of variance (for independent t-test)

**Types of t-test:**

##### 3A. One-Sample t-Test
**Use:** Compare sample mean with a known or claimed value (μ₀)

**Formula:**
```
t = (X̄ − μ₀) / (s/√n)
df = n − 1
```

**Worked Example:**
> Doctor claims average recovery time from illness = 8 days. Sample of 5 patients: 7, 6, 10, 9, 6 days. Test at 5% significance.
- Mean = (7+6+10+9+6)/5 = 38/5 = **7.6 days**
- SD: Deviations: (0.2)²=0.04, (-1.8)²=3.24, (2.4)²=5.76, (1.4)²=1.96, (-1.6)²=2.56 → Sum=13.56
- s = √(13.56/4) = √3.39 = **1.84 days**
- t = (7.6 − 8) / (1.84/√5) = −0.4/0.823 = **−0.49**
- Critical t (df=4, two-tailed, α=0.05) = **2.776**
- |−0.49| < 2.776 → **Fail to Reject H₀** → No significant difference from 8 days

##### 3B. Paired Sample t-Test (Dependent t-Test) ⭐⭐⭐
**Use:** Compare means of TWO measurements from the **SAME group** (before/after design)

**Formula:**
```
t = d̄ / (Sd/√n)
where d̄ = mean of differences, Sd = SD of differences, df = n−1
```

**Worked Example:**
> New diet tested on 5 patients. Cholesterol (mg/dL) before and after 1 month diet:
> Patient 1: 240 → 200; Patient 2: 250 → 220; Patient 3: 260 → 230; Patient 4: 250 → 210; Patient 5: 210 → 190
- Differences: 40, 30, 30, 40, 20; d̄ = 160/5 = **32 mg/dL**
- SD of differences: deviations = 8², (-2)², (-2)², 8², (-12)² → Sd = √(256/4) = 8
- t = 32 / (8/√5) = 32/3.578 = **8.94**
- Critical t (df=4, two-tailed, α=0.05) = 2.776
- 8.94 > 2.776 → **Reject H₀** → Diet significantly lowers cholesterol!

**Ayurveda Example:** Comparing JointPain score before and after Panchakarma treatment in the same patients → Paired t-test

##### 3C. Unpaired (Independent) Sample t-Test ⭐⭐⭐
**Use:** Compare means of TWO **different, independent groups**

**Formula:**
```
t = (X̄₁ − X̄₂) / SE_diff
SE_diff = √[s²p(1/n₁ + 1/n₂)]   [using pooled variance]
Pooled variance: sp² = [(n₁-1)s₁² + (n₂-1)s₂²] / (n₁+n₂-2)
df = n₁ + n₂ − 2
```

**Ayurveda Research Example:**
> Comparing cholesterol levels after treating two groups with Trikatu vs Medohar Guggul (two different treatments — different patients).
> Group 1 (Trikatu): 5 patients, Mean=195, s=8.0
> Group 2 (Medohar Guggul): 5 patients, Mean=205, s=7.5
- Calculate pooled variance → then SE → then t → compare with critical value

**Non-parametric equivalents:**
- Paired t-test → **Wilcoxon Signed-Rank Test**
- Independent t-test → **Mann-Whitney U Test**

---

#### 4. F-Test ⭐⭐

**Use:** Compare **variances** of two populations (to test if they are equal)
- Also used as the test statistic in ANOVA

**Formula:**
```
F = s₁² / s₂²   (larger variance in numerator)
df₁ = n₁ − 1, df₂ = n₂ − 1
```

**Assumptions:**
- Two independent random samples
- Both populations normally distributed
- Known variances

**Example:**
> Two drug treatments tested on patients: Treatment A (n=41, s²=109.63), Treatment B (n=21, s²=65.99)
> F = 109.63/65.99 = **1.66**
> Critical F (df=40,20 at α=0.05) = 1.99
> 1.66 < 1.99 → **Fail to Reject H₀** → No significant difference in variances

---

#### 5. ANOVA (Analysis of Variance) ⭐⭐⭐

> **ANOVA** = Compare means of **THREE OR MORE groups** simultaneously using variance analysis.

> Why not do multiple t-tests? Each comparison increases Type I error! With 3 groups = 3 comparisons = inflated error rate. ANOVA controls this with one overall test.

**Assumptions for ANOVA:**
1. Independent observations
2. Data normally distributed in each group
3. Homogeneity of variance (equal variances across groups) — test with Levene's or Bartlett's test

##### 5A. One-Way ANOVA

**Logic:** 
- Compares **Between-Group variance** (due to treatment) with **Within-Group variance** (random error)
- If Between >> Within → F is large → treatments differ significantly

**F-statistic formula:**
```
F = MSB / MSE
MSB = SSB / (k-1)   [Mean Square Between groups]
MSE = SSE / (N-k)   [Mean Square Error = within groups]
```
Where:
- SSB = Sum of Squares Between groups (variation due to treatment)
- SSE = Sum of Squares Error (within groups variation)
- k = number of groups
- N = total observations

**Steps in ANOVA:**
1. Check assumptions
2. H₀: All group means are equal (μ₁=μ₂=μ₃)
3. H₁: At least one mean is different
4. Calculate F-statistic
5. Compare F-calculated with F-critical from F-table
6. If F > F-critical → Reject H₀

**Worked Example:**
> Three training programs for employees. Weight loss after 1 month:
> Group 1 (Program A): 1,2,1,3,3 — Mean=2.0
> Group 2 (Program B): 1,4,3,4,3 — Mean=3.0  
> Group 3 (Program C): 0,1,2,0,2 — Mean=1.0
- Calculate SSB, SSE → MSB, MSE → F-ratio
- If F > F-critical (3.89 at df=2,12, α=0.05) → Significant difference!

**Post-hoc Tests (after significant ANOVA):**
> ANOVA only tells you THAT groups differ — not WHICH ones differ!
- **Tukey's HSD (Honest Significant Difference):** Most commonly used; controls family-wise error
- **Bonferroni correction:** Adjusts α for each comparison
- Applied when ANOVA shows F > F-critical

**Effect Size — Eta-squared (η²):**
```
η² = SSB / SST
```
- Measures proportion of total variance explained by the treatment
- η² = 0.01 → small effect; 0.06 → medium; 0.14+ → large

**Ayurveda Example:**
> Comparing effects of Anupana (water), Ghrita, and Madhu on symptoms of Amavata in 3 groups:
> Group 1 (Anupana/Water): 4,5,3,5,6
> Group 2 (Ghrita): 7,8,7,6,9
> Group 3 (Madhu): 2,3,2,4,3
> Use ANOVA to test if treatment method significantly affects symptom scores

##### 5B. Two-Way ANOVA

**Use:** Examine effect of TWO independent variables on one dependent variable, AND their interaction

**Example:** 
- Independent Variable 1: Gender (Male/Female)
- Independent Variable 2: Age group (Young/Middle-aged/Old)
- Dependent Variable: Work stress

**Main Effects:** Effect of each factor separately
**Interaction Effect:** When the effect of one factor DEPENDS on the level of the other factor
- Example: The effect of gender on stress might differ between young and old workers

##### 5C. Repeated Measures ANOVA

**Use:** Same subjects measured at THREE OR MORE time points
- Example: Measuring blood pressure before, during, and after treatment in same patients

**Key difference from regular ANOVA:**
- ANOVA: Different groups (between-subjects)
- Repeated Measures ANOVA: Same subjects at multiple times (within-subjects)

**Sphericity assumption:** Mauchly's test — if violated, use Greenhouse-Geisser or Huynh-Feldt correction

**Post-hoc tests for Repeated Measures ANOVA:**
- **Bonferroni correction** — pairwise comparisons with α adjustment (most conservative)
- **Sidak correction** — slightly less conservative than Bonferroni
- **LSD (Least Significant Difference)** — liberal, no adjustment (use only when F is significant)

**Non-parametric equivalent:** Friedman test (with Conover or Nemenyi post-hoc)

---

> 📦 **REVISION BOX — M3.U2 Parametric Tests**
> 
> **WHEN TO USE WHICH TEST:**
> - Large n (≥30), known σ → **Z-test**
> - Small n (<30), unknown σ, ONE sample vs known mean → **One-sample t-test**
> - Small n, TWO measurements, SAME subjects (before/after) → **Paired t-test**
> - Small n, TWO DIFFERENT independent groups → **Independent t-test**
> - Compare VARIANCES of 2 groups → **F-test**
> - Compare MEANS of 3+ independent groups → **One-way ANOVA**
> - Two IVs affecting one DV → **Two-way ANOVA**
> - Same subjects at 3+ time points → **Repeated Measures ANOVA**
>
> **KEY FORMULAS:**
> - Z = (X̄−μ₀)/(σ/√n) for one-sample
> - t = (X̄−μ₀)/(s/√n) for one-sample t
> - t = d̄/(Sd/√n) for paired t
> - F = MSB/MSE for ANOVA
> - After significant ANOVA → post hoc tests (Tukey's, Bonferroni)
>
> **Critical values to remember:**
> - Z (two-tailed, α=0.05): **±1.96**
> - Z (one-tailed, α=0.05): **1.645**
> - Z (two-tailed, α=0.01): **±2.576**

---

### 📝 PRACTICE QUESTIONS & MODEL ANSWERS — MODULE 3

---

#### **Q1. (SAQ — 5 marks) Define p-value. Explain the difference between statistical significance and clinical significance with an example.**

**Model Answer:**

**p-value:** The p-value is the **probability of obtaining the observed result (or a more extreme result) by chance alone**, assuming the null hypothesis (H₀) is true.

- If p < α (usually 0.05) → **Reject H₀** → Result is statistically significant
- If p ≥ α → **Fail to reject H₀** → Result is not statistically significant
- p-value does NOT tell the probability that H₀ is true

**Statistical Significance vs Clinical Significance:**

| Feature | Statistical Significance | Clinical Significance |
|---------|------------------------|-----------------------|
| **Definition** | The observed difference is unlikely to be due to chance | The observed difference is large enough to matter in clinical practice |
| **Depends on** | Sample size, p-value, α level | Effect size, clinical context, patient benefit |
| **Can exist without the other?** | Yes — large n can make tiny differences "significant" | Yes — meaningful effects may not reach statistical significance with small n |

**Example:**

A clinical trial with 10,000 patients finds that Drug A reduces systolic BP by **0.5 mmHg** more than placebo (p = 0.01).

- **Statistically significant?** YES (p < 0.05)
- **Clinically significant?** NO — a 0.5 mmHg reduction is too small to have any real benefit for the patient

Conversely, a pilot study with 15 patients shows Drug B reduces BP by **15 mmHg** (p = 0.08).

- **Statistically significant?** NO (p > 0.05)
- **Clinically significant?** YES — a 15 mmHg reduction is meaningful, but the small sample size prevented statistical significance

**Conclusion:** Always consider **both** statistical and clinical significance when interpreting results. A result should ideally be both statistically significant AND clinically meaningful.

![Type I and Type II Errors](images/type1_type2_errors.png)

---

#### **Q2. (SAQ — 5 marks) A researcher claims that the mean cholesterol level of a population is 180 mg/dL. A sample of 8 patients gives: 190, 175, 180, 178, 185, 172, 176, 183. Perform a one-sample t-test at α = 0.01. (Critical t at df=7, α=0.01, two-tailed = 3.499)**

**Model Answer:**

**Given:**
- Population mean (μ₀) = 180 mg/dL
- Sample data: 190, 175, 180, 178, 185, 172, 176, 183
- n = 8, α = 0.01 (two-tailed)
- Critical value: t₀.₀₁, df=7 = 3.499

**Step 1: State the hypotheses**
- H₀: μ = 180 mg/dL (population mean is 180)
- H₁: μ ≠ 180 mg/dL (population mean is not 180)

**Step 2: Calculate sample mean (X̄)**

ΣX = 190 + 175 + 180 + 178 + 185 + 172 + 176 + 183 = **1439**

X̄ = 1439 / 8 = **179.875 mg/dL**

**Step 3: Calculate sample SD**

| X | X − X̄ | (X − X̄)² |
|---|--------|-----------|
| 190 | 10.125 | 102.52 |
| 175 | −4.875 | 23.77 |
| 180 | 0.125 | 0.016 |
| 178 | −1.875 | 3.52 |
| 185 | 5.125 | 26.27 |
| 172 | −7.875 | 62.02 |
| 176 | −3.875 | 15.02 |
| 183 | 3.125 | 9.77 |
| **Total** | | **Σ = 242.875** |

Variance = 242.875 / 7 = **34.696**

SD = √34.696 = **5.89 mg/dL**

**Step 4: Calculate t-statistic**

Formula: t = (X̄ − μ₀) / (SD / √n)

t = (179.875 − 180) / (5.89 / √8)

t = (−0.125) / (5.89 / 2.828)

t = −0.125 / 2.083

**t = −0.06**

**Step 5: Decision**

|t calculated| = 0.06 < t critical = 3.499

Since |t| < t critical, we **fail to reject H₀**.

**Conclusion:** At α = 0.01, there is **no statistically significant evidence** that the mean cholesterol level differs from 180 mg/dL. The sample mean (179.875) is very close to the hypothesized value.

---

#### **Q3. (ABQ-style — 20 marks) A clinical trial compares two treatments for hypertension. Group A (n=15) receives Treatment A and Group B (n=15) receives Treatment B. Results: Group A mean BP reduction = 10 mmHg (SD = 5), Group B mean BP reduction = 2 mmHg (SD = 4). (a) Which test is appropriate? (b) State hypotheses. (c) Calculate the independent t-test using pooled variance. (d) Interpret at α = 0.05 (critical t at df=28 = 2.048). (e) State the assumptions.**

**Model Answer:**

**(a) Appropriate test (2 marks):**

**Independent samples t-test** (also called unpaired t-test) is appropriate because:
- Two **independent groups** (different patients in each group)
- Outcome variable (BP reduction) is **continuous**
- Comparing **means** of two groups

![Statistical Test Selection Flowchart](images/statistical_test_selection_flowchart.png)

**(b) Hypotheses (2 marks):**

- **H₀:** μ₁ = μ₂ (There is no significant difference in mean BP reduction between Treatment A and Treatment B)
- **H₁:** μ₁ ≠ μ₂ (There is a significant difference in mean BP reduction between Treatment A and Treatment B)

**(c) Independent t-test calculation with pooled variance (12 marks):**

**Given:**
- Group A: X̄₁ = 10, SD₁ = 5, n₁ = 15
- Group B: X̄₂ = 2, SD₂ = 4, n₂ = 15

**Step 1: Calculate Pooled Variance (Sp²)**

Formula: Sp² = [(n₁−1)×SD₁² + (n₂−1)×SD₂²] / (n₁ + n₂ − 2)

Sp² = [(15−1)×5² + (15−1)×4²] / (15 + 15 − 2)

Sp² = [(14 × 25) + (14 × 16)] / 28

Sp² = [350 + 224] / 28

Sp² = 574 / 28 = **20.5**

**Step 2: Calculate Pooled Standard Deviation**

Sp = √20.5 = **4.528**

**Step 3: Calculate Standard Error of the difference**

Formula: SE = Sp × √(1/n₁ + 1/n₂)

SE = 4.528 × √(1/15 + 1/15)

SE = 4.528 × √(2/15)

SE = 4.528 × √0.1333

SE = 4.528 × 0.3651

SE = **1.654**

**Step 4: Calculate t-statistic**

Formula: t = (X̄₁ − X̄₂) / SE

t = (10 − 2) / 1.654

t = 8 / 1.654

**t = 4.837**

**Step 5: Compare with critical value**

- df = n₁ + n₂ − 2 = 15 + 15 − 2 = **28**
- t calculated = **4.837**
- t critical (α=0.05, two-tailed, df=28) = **2.048**

Since |t calculated| (4.837) **>** t critical (2.048), we **reject H₀**.

**(d) Interpretation:**

There is a **statistically significant difference** in mean BP reduction between Treatment A (10 mmHg) and Treatment B (2 mmHg) at the 5% level of significance (t = 4.837, df = 28, p < 0.05). Treatment A produced a significantly greater reduction in blood pressure.

**(e) Assumptions of Independent t-test (4 marks):**

1. **Normality:** The data in both groups should be approximately normally distributed (can be checked by Shapiro-Wilk test)
2. **Independence:** The observations in the two groups are independent (different patients)
3. **Homogeneity of variances:** The variances in both groups should be approximately equal (checked by Levene's test; here SD₁=5 and SD₂=4, which are reasonably similar)
4. **Continuous data:** The outcome variable (BP reduction) is measured on a continuous (ratio) scale
5. **Random sampling:** Patients were randomly assigned to each group

---

## MODULE 4: NON-PARAMETRIC TESTS

### M4.U1 — Non-parametric Methods ⭐⭐
> *Status: Complete (Book 1)*

---

#### 1. When to Use Non-Parametric Tests?

**Book Definition (Book 2 — Bilal):**
> "Those tests in which no constant parameters are defined and data does not follow any specific distribution and no assumptions are made, are called non-parametric tests. The non-parametric tests are: Chi-square test, Wilcoxon test, etc."

> **In Simple Words:** Non-parametric tests = Statistical tests that do NOT assume any specific distribution for the data. They work with ranks, order, or frequencies rather than the actual values.

**Use non-parametric tests when:**
1. **Small sample size** (n < 20-30)
2. **Data is non-normally distributed** (skewed, bimodal)
3. **Ordinal or nominal (categorical) data** — ranks, levels, categories
4. **Outliers are present** that cannot be removed
5. **Parametric assumptions are violated**

**Key Assumptions (all non-parametric):**
- Observations must be INDEPENDENT
- Ordinal, ranked, or categorical data

---

#### 2. Overview: Parametric vs Non-Parametric

| Situation | Parametric Test | Non-Parametric Equivalent |
|-----------|----------------|--------------------------|
| Compare ONE sample mean | One-sample Z/t | Wilcoxon One-sample Signed Rank |
| Compare TWO RELATED groups (before/after) | Paired t-test | **Wilcoxon Signed-Rank Test** |
| Compare TWO INDEPENDENT groups | Independent t-test | **Mann-Whitney U Test** |
| Compare 3+ INDEPENDENT groups | One-way ANOVA | **Kruskal-Wallis Test** |
| Compare 3+ RELATED groups | Repeated Measures ANOVA | **Friedman Test** |
| Compare proportions / categorical data | — | **Chi-square Test** |
| Small sample, 2×2 table | — | **Fisher's Exact Test** |
| Before-after categorical data (same subjects) | — | **McNemar's Test** |

---

#### 3. Chi-Square (χ²) Test ⭐⭐⭐

**Book Definition (Book 2 — Bilal):**
> "Chi-square test (χ²) — It is defined as the sum of the ratios of the squares of difference between the expected frequencies (E) and observed frequencies (O) to expected frequencies. Chi-square test is applied when data are in frequencies such as in number of responses in two or more categories. Chi-square test is basically a test for qualitative data. It can be used irrespective of sample size (small and large sample)."

**Book 1:**
> "The Chi-Square Test for Independence is used to determine whether there is a significant relationship between two categorical variables."
> "The Chi-Square Goodness of Fit Test is applied to determine whether the frequencies of a single categorical variable align with the expected distribution based on a known or theoretical distribution."

**Types:**
1. **Chi-square Goodness of Fit** — Does observed distribution match expected?
2. **Chi-square Test for Independence** — Are two categorical variables related?
3. **Chi-square Test for Homogeneity** — Are proportions same across groups?

**General Formula:**
```
χ² = Σ (O − E)² / E
```
- O = Observed frequency
- E = Expected frequency

**Degrees of Freedom:**
- Goodness of Fit: df = k − 1 (k = number of categories)
- Test for Independence: df = (r−1)(c−1) (r=rows, c=columns)

**Assumptions:**
- Observations are independent
- Expected frequency in each cell ≥ 5 (if not → use Fisher's Exact)
- Total n ≥ 20

**Chi-square Goodness of Fit Example:**
> An Ayurveda clinic hypothesizes patients are distributed as: 50% Vata, 30% Pitta, 20% Kapha. Observed in 120 patients: Vata=50, Pitta=40, Kapha=30.

| Dosha | Observed (O) | Expected (E = n×p) | (O-E)²/E |
|-------|-------------|-------------------|---------|
| Vata | 50 | 60 | (50-60)²/60 = 1.67 |
| Pitta | 40 | 36 | (40-36)²/36 = 0.44 |
| Kapha | 30 | 24 | (30-24)²/24 = 1.50 |
| **Total** | 120 | 120 | **χ² = 3.61** |

- df = 3−1 = 2
- Critical χ² (df=2, α=0.05) = 5.991
- 3.61 < 5.991 → **Fail to Reject H₀** → Observed distribution does not significantly differ from expected

**Chi-square Independence Example:**
> Is there an association between smoking (Yes/No) and lung cancer (Yes/No)?

| | Cancer Yes | Cancer No | Total |
|--|-----------|-----------|-------|
| Smoker | 40 | 60 | 100 |
| Non-smoker | 10 | 90 | 100 |
| **Total** | 50 | 150 | 200 |

- Expected values = (Row total × Column total) / Grand total
- Calculate χ² → compare with critical value at df=(2-1)(2-1)=1

---

#### 4. Fisher's Exact Test ⭐⭐

> **Use when:** Sample sizes are small AND Chi-square assumptions are violated (any expected cell frequency < 5)

**Key Features:**
- Designed for 2×2 contingency tables with SMALL samples
- Calculates EXACT probability (not approximate like chi-square)
- Does not rely on large-sample approximations

**Assumptions:**
- Independence of observations
- Categorical data (nominal), exactly 2 categories per variable
- Small sample size (preferred when any expected cell count < 5)

**Process:**
1. Construct 2×2 table
2. Calculate exact probability of observing the data
3. Compare p-value with α=0.05
4. If p < 0.05 → significant association

**Ayurveda Example:**
> 10 patients treated with Ayurveda herb, 10 without treatment:
> Treatment group: 7 cured, 3 not cured
> Control group: 2 cured, 8 not cured
> (Expected cells < 5 in some cells → use Fisher's Exact Test)

---

#### 5. McNemar's Test ⭐⭐

> **Use when:** Comparing **paired categorical data** — same subjects before AND after an intervention (matched pairs, dichotomous outcome)

**Key Features:**
- For 2×2 tables with **matched/paired data**
- Tests if there is a significant change in categorical outcome (Yes/No)
- Non-parametric equivalent for paired data with binary outcome

**Formula:**
```
χ²McNemar = (b − c)² / (b + c)
where b = number who changed from No → Yes
      c = number who changed from Yes → No
df = 1
```

**Worked Example:**
> 150 patients assessed for digestive improvement before and after Ayurveda dietary intervention:
> - Improved both before and after: 50 patients (a)
> - Improved before but NOT after: 20 patients (b) 
> - NOT improved before but improved AFTER: 60 patients (c)
> - NOT improved either time: 20 patients (d)

| | After: Improved | After: Not Improved |
|--|----------------|---------------------|
| **Before: Improved** | 50 (a) | 20 (b) |
| **Before: Not Improved** | 60 (c) | 20 (d) |

- χ²McNemar = (20 − 60)² / (20 + 60) = 1600/80 = **20**
- Critical χ² (df=1, α=0.05) = 3.841
- 20 > 3.841 → **Reject H₀** → Significant change in digestive health after dietary intervention!

---

#### 6. Wilcoxon Signed-Rank Test ⭐⭐

> **Non-parametric alternative to the Paired t-Test**

**Use when:** 
- Two related/paired samples (same subjects before/after)
- Data is ordinal OR continuous but not normally distributed

**Steps:**
1. Calculate differences (After − Before) for each pair
2. Ignore pairs where difference = 0
3. Rank the ABSOLUTE differences (smallest=1)
4. Assign the original signs (+/−) back to the ranks
5. Calculate W+ (sum of positive ranks) and W− (sum of negative ranks)
6. Test statistic W = min(W+, W−)
7. Compare W with critical W value from table; if W ≤ critical value → Reject H₀

**Handling Ties:** Average the ranks for tied differences

**Ayurveda Example:**
> Blood pressure before and after Ayurveda treatment in 10 patients → differences are not normally distributed → use Wilcoxon Signed-Rank Test

---

#### 7. Mann-Whitney U Test (Wilcoxon Rank-Sum Test) ⭐⭐

> **Non-parametric alternative to the Independent (Unpaired) t-Test**

**Use when:** Comparing TWO independent groups, data is non-normal or ordinal

**Steps:**
1. Combine all values from both groups and rank them (1=smallest)
2. Calculate sum of ranks for each group (R₁ and R₂)
3. Calculate U for each group:
   - U₁ = n₁n₂ + n₁(n₁+1)/2 − R₁
   - U₂ = n₁n₂ + n₂(n₂+1)/2 − R₂
4. Test statistic U = min(U₁, U₂)
5. Compare U with critical value from Mann-Whitney U table
6. If U ≤ critical value → Reject H₀ (significant difference)

**Example:**
> Two groups receiving different Ayurveda pain treatments:
> Group A pain reduction scores: 5, 3, 7, 4, 6
> Group B pain reduction scores: 8, 9, 6, 7, 10
> Are they significantly different? → Mann-Whitney U test

---

#### 8. Kruskal-Wallis Test ⭐⭐

> **Non-parametric alternative to One-Way ANOVA**

**Use when:** Comparing medians of THREE OR MORE independent groups, when normality assumption is violated

**Steps:**
1. Combine all values from all groups and rank them
2. Calculate sum of ranks for each group (R₁, R₂, R₃...)
3. Calculate H-statistic:

**Formula:**
```
H = [12 / N(N+1)] × Σ[Rk² / nk] − 3(N+1)
```
- N = total observations, nk = observations in group k, Rk = sum of ranks in group k

4. Compare H with Chi-square critical value at df = k−1
5. If H > critical value → Reject H₀ → At least one group differs

**Post-hoc Test after Kruskal-Wallis: Dunn's Test**
- Used to identify WHICH specific pairs of groups differ
- Applies Bonferroni correction for multiple comparisons

**Example:**
> Comparing blood pressure reduction in 3 groups (three different Ayurveda treatments):
> Group A: non-normal distribution → Use Kruskal-Wallis
> If H significant → Dunn's test to find which groups differ

---

#### 9. Friedman Test

> **Non-parametric alternative to Repeated Measures ANOVA**

**Use when:** Same subjects measured under THREE OR MORE conditions/time points, when normality assumption fails

**Example:** Same patients' pain scores measured at baseline, 1 month, 3 months after Ayurveda treatment — if not normally distributed → Friedman test

---

#### 10. Decision Flowchart for Choosing Test

```
Is data categorical (groups/proportions)?
├── YES → Chi-square test
│         ├── Small sample (expected cell <5)? → Fisher's Exact
│         └── Same subjects before/after? → McNemar's
└── NO (continuous/ordinal data)
    ├── Are assumptions of normality met?
    │   ├── YES → Use PARAMETRIC tests (Z, t, ANOVA)
    │   └── NO → Use NON-PARAMETRIC
    │             ├── 2 related groups → Wilcoxon Signed-Rank
    │             ├── 2 independent groups → Mann-Whitney U
    │             ├── 3+ independent groups → Kruskal-Wallis
    │             └── 3+ related groups → Friedman
    └── Sample size <30?
        ├── YES → Consider non-parametric or t-test (check normality)
        └── NO → Z-test or t-test applicable
```

---

> 📦 **REVISION BOX — M4.U1 Non-Parametric Tests**
> - Use non-parametric when: small n, non-normal data, ordinal data, outliers
> - Chi-square: categorical data; χ² = Σ(O-E)²/E; df=(r-1)(c-1)
> - Fisher's Exact: 2×2 table, expected cell <5, small sample
> - McNemar's: paired categorical data (same subjects, before-after); tests b vs c
> - Wilcoxon Signed-Rank: paired data, non-normal; ranks absolute differences
> - Mann-Whitney U: 2 independent groups, non-normal; ranks combined data
> - Kruskal-Wallis: 3+ independent groups, non-normal; post-hoc = Dunn's test
> - Friedman: 3+ related groups (same subjects), non-normal; post-hoc Conover's

---

### 📝 PRACTICE QUESTIONS & MODEL ANSWERS — MODULE 4

---

#### **Q1. (SAQ — 5 marks) Explain the Kruskal-Wallis test. When is it used? How does it differ from one-way ANOVA?**

**Model Answer:**

**Kruskal-Wallis Test:**
- It is a **non-parametric** alternative to one-way ANOVA
- Used to compare the **medians** (or mean ranks) of **3 or more independent groups** when the data is **not normally distributed** or is **ordinal**

**When to use Kruskal-Wallis:**
- 3 or more independent groups to compare
- Data is ordinal OR continuous but not normally distributed
- Sample size is small
- Data has outliers that would affect ANOVA

**Procedure (in brief):**
1. Combine all data and **rank** them from smallest to largest (1, 2, 3, …)
2. Calculate the **sum of ranks** for each group (R₁, R₂, R₃...)
3. Apply the formula: H = [12 / N(N+1)] × Σ(Rᵢ² / nᵢ) − 3(N+1)
4. Compare H with the **Chi-square critical value** (df = k−1, where k = number of groups)
5. If H > χ² critical → Reject H₀ → Groups differ significantly
6. If significant → Post-hoc test: **Dunn's test** for pairwise comparisons

**Kruskal-Wallis vs One-Way ANOVA:**

| Feature | Kruskal-Wallis | One-Way ANOVA |
|---------|---------------|---------------|
| Type | Non-parametric | Parametric |
| Compares | Mean ranks / medians | Means |
| Assumes normality? | No | Yes |
| Data type | Ordinal or non-normal continuous | Normal continuous |
| Test statistic | H (approx χ² distribution) | F-ratio |
| Post-hoc | Dunn's test | Tukey's / Bonferroni |

**Example:** Comparing pain relief scores (ordinal: mild/moderate/good/excellent) across 3 different Ayurvedic formulations — use Kruskal-Wallis because data is ordinal.

---

#### **Q2. (SAQ — 5 marks) Calculate the Odds Ratio from the following data and interpret the result.**

**Data:** In a case-control study of smoking and lung cancer:
- Cases (lung cancer): 60 out of 100 were smokers
- Controls (no lung cancer): 30 out of 100 were smokers

**Model Answer:**

**Step 1: Construct the 2×2 contingency table**

|  | Disease (Cases) | No Disease (Controls) | Total |
|--|----------------|----------------------|-------|
| **Exposed (Smokers)** | a = 60 | b = 30 | 90 |
| **Non-exposed (Non-smokers)** | c = 40 | d = 70 | 110 |
| **Total** | 100 | 100 | 200 |

**Step 2: Calculate Odds Ratio (OR)**

Formula: OR = (a × d) / (b × c)

OR = (60 × 70) / (30 × 40)

OR = 4200 / 1200

**OR = 3.5**

**Step 3: Interpretation**

- OR = 3.5 means that **smokers have 3.5 times higher odds** of developing lung cancer compared to non-smokers
- Since OR > 1, smoking is a **risk factor** for lung cancer
- If OR = 1 → No association; OR > 1 → Risk factor; OR < 1 → Protective factor

**Step 4: 95% CI for OR (Woolf method — for completeness)**

ln(OR) = ln(3.5) = 1.253

SE[ln(OR)] = √(1/a + 1/b + 1/c + 1/d) = √(1/60 + 1/30 + 1/40 + 1/70)

= √(0.0167 + 0.0333 + 0.025 + 0.0143) = √0.0893 = 0.299

95% CI for ln(OR) = 1.253 ± 1.96 × 0.299 = (0.667, 1.839)

95% CI for OR = (e^0.667, e^1.839) = **(1.95, 6.29)**

Since the 95% CI does **not include 1**, the association is **statistically significant** at α = 0.05.

---

#### **Q3. (LAQ — 10 marks) Explain four non-parametric tests with their applications and when they are preferred over parametric tests.**

**Model Answer:**

**Non-parametric tests** are statistical tests that do **not assume** the data follows a specific distribution (like normal distribution). They are also called **distribution-free tests**.

**When to prefer non-parametric over parametric tests:**
- Data is **not normally distributed** (Shapiro-Wilk p < 0.05)
- Sample size is **small** (n < 30)
- Data is **ordinal** (ranked data like pain scores)
- Data has **significant outliers**
- **Homogeneity of variances** assumption is violated

**Four Important Non-Parametric Tests:**

**1. Chi-Square (χ²) Test**

| Feature | Details |
|---------|---------|
| **Purpose** | Tests association between two **categorical** variables |
| **Data type** | Nominal or ordinal (categorical) |
| **Formula** | χ² = Σ[(O − E)² / E], where O = Observed, E = Expected |
| **df** | (rows − 1) × (columns − 1) |
| **Application** | Testing if there is an association between gender and disease prevalence, or between Prakriti type and treatment response |
| **Limitation** | Expected frequency in each cell should be ≥ 5 (otherwise use Fisher's exact test) |

**2. Wilcoxon Signed-Rank Test**

| Feature | Details |
|---------|---------|
| **Purpose** | Compares **two related/paired** groups (non-parametric alternative to paired t-test) |
| **Data type** | Ordinal or non-normal continuous |
| **Procedure** | Calculate differences → Rank absolute differences → Assign signs → Compare sum of positive and negative ranks |
| **Application** | Comparing pain scores before and after Panchakarma treatment in the same patients (when data is not normal) |
| **Parametric equivalent** | Paired t-test |

**3. Mann-Whitney U Test**

| Feature | Details |
|---------|---------|
| **Purpose** | Compares **two independent** groups (non-parametric alternative to independent t-test) |
| **Data type** | Ordinal or non-normal continuous |
| **Procedure** | Combine all data → Rank → Calculate sum of ranks for each group → Compute U statistic |
| **Application** | Comparing symptom improvement scores between two different Ayurvedic drug groups when data is skewed |
| **Parametric equivalent** | Independent t-test |

**4. Kruskal-Wallis Test**

| Feature | Details |
|---------|---------|
| **Purpose** | Compares **3 or more independent** groups (non-parametric alternative to one-way ANOVA) |
| **Data type** | Ordinal or non-normal continuous |
| **Test statistic** | H (follows χ² distribution approximately) |
| **Post-hoc** | Dunn's test for pairwise comparisons |
| **Application** | Comparing effectiveness of 3 Ayurvedic formulations on symptom severity scores |
| **Parametric equivalent** | One-way ANOVA |

**Summary Comparison Table:**

| Test | Groups | Related or Independent? | Parametric Equivalent |
|------|--------|------------------------|-----------------------|
| Chi-Square | 2+ | Independent | None (categorical test) |
| Wilcoxon Signed-Rank | 2 | Related (paired) | Paired t-test |
| Mann-Whitney U | 2 | Independent | Independent t-test |
| Kruskal-Wallis | 3+ | Independent | One-way ANOVA |
| Friedman | 3+ | Related (repeated) | Repeated measures ANOVA |

---

## MODULE 5: DISEASE FREQUENCY, DEMOGRAPHY & VITAL STATISTICS

### M5.U1 — Measures ⭐⭐⭐ (HIGH PRIORITY — appears in SAQ + LAQ ×4)
> *Status: Complete (Book 1)*

---

#### 1. Basic Concepts: Rate, Ratio, and Proportion

> These three are often confused — learn the differences!

| Term | Definition | Formula | Example |
|------|-----------|---------|---------|
| **Rate** | Frequency of event per population per unit time | Events / (Population × Time) | 50 new TB cases per 1,00,000 per year |
| **Ratio** | Comparison of two quantities (can be unrelated) | A / B | Sex ratio = Males:Females |
| **Proportion** | Part of a whole (numerator included in denominator) | A / (A+B) × 100 | 30/100 patients cured = 30% |

---

#### 2. Incidence vs Prevalence ⭐⭐⭐

**Book Definitions:**

**Incidence (Book 2 — Bilal):**
> "Incidence tells how often an event occurs in a population over a period of time such as week, a month, a year etc."
> "WHO expert committee on health statistics has recommended that the term incidence rate be used to measure frequency of illness that commenced during a definite period i.e. occurrence of new cases during a specified week, month or calendar year etc."

**Prevalence (Book 2 — Bilal):**
> "Prevalence is the number of all the people with disease (cases) during a period of time divided by the total number of people at risk for that disease during the same time."

**Book 1:**
> "Incidence: The rate at which new cases of a disease occur in a population during a specified time period."

> **Real-life analogy:** Solar panels in a city
> - **Incidence** = Number of NEW solar panels installed THIS YEAR
> - **Prevalence** = Total number of solar panels CURRENTLY installed (old + new)

| Measure | Definition | Formula | Study type |
|---------|-----------|---------|-----------|
| **Incidence Rate** | Rate of NEW cases in population-at-risk over time | New cases / (Population at risk × Time) | Cohort studies, RCTs |
| **Attack Rate (AR)** | Special incidence during outbreak | New cases during outbreak / Population at risk × 100 | Epidemic investigation |
| **Point Prevalence** | Existing cases at ONE point in time | Existing cases / Total population at that time | Cross-sectional studies |
| **Period Prevalence** | Cases at any time DURING a period | Cases during period / Average population × 100 | — |

**Key Relationship:**
```
Prevalence ≈ Incidence × Duration of disease
```
- Short-duration diseases: Prevalence ≈ Incidence (acute fevers)
- Long-duration diseases: Prevalence >> Incidence (diabetes, HIV)

**Ayurveda Example:**
> Study on Amavata (rheumatoid arthritis):
> - **Incidence:** How many NEW cases of Amavata occurred in 6 months per 1,000 patients
> - **Prevalence:** How many patients HAVE Amavata at any given time in the clinic

---

#### 3. Odds Ratio (OR) ⭐⭐⭐ — Used in Case-Control Studies

**Book Definition (Book 2 — Bilal):**
> "The odds ratio (OR) is a measure of association between an exposure and an outcome. The odds ratio is a measure of effect size, describing the strength of association."

**Book 1:**
> "Odds Ratio (OR) compares the odds of an event between two groups."

**What it measures:** How much more likely are cases (disease +) to have been exposed vs controls (disease −)

**Formula:**
```
OR = (a/c) / (b/d) = (a × d) / (b × c)
```
Using a 2×2 contingency table:

|  | Exposed | Unexposed |
|--|---------|-----------|
| **Disease +** (Cases) | a | b |
| **Disease −** (Controls) | c | d |

**Interpretation:**
- OR = 1 → No association
- OR > 1 → Positive association (exposure increases odds of disease)
- OR < 1 → Negative association (exposure protective)
- OR = 2 → Exposed people have TWICE the odds of disease vs unexposed

**95% CI for OR (Woolf method):**
```
ln(OR) ± 1.96 × SE[ln(OR)]
Where SE[ln(OR)] = √(1/a + 1/b + 1/c + 1/d)
Then exponentiate the limits to get CI on OR scale
```
- If 95% CI includes 1 → NOT statistically significant
- If 95% CI does NOT include 1 → Statistically significant

**Worked Example:**
> Case-control study of lung cancer: 80/100 lung cancer patients are smokers (cases); 40/100 cancer-free people are smokers (controls).

| | Smoker | Non-smoker |
|--|--------|------------|
| **Cancer +** | 80 (a) | 20 (b) |
| **Cancer −** | 40 (c) | 60 (d) |

- OR = (80 × 60) / (20 × 40) = 4800/800 = **6**
- Interpretation: Smokers have 6 TIMES the odds of getting lung cancer vs non-smokers

---

#### 4. Relative Risk (RR) ⭐⭐⭐ — Used in Cohort Studies / RCTs

**Book Definition (Book 2 — Bilal):**
> "Relative Risk — It's the risk of an event happening relative to its exposure i.e. probability of event occurring in exposed group versus non-exposed group."

**Book 1:**
> "Relative Risk (RR): The ratio of the risk of an outcome in the exposed group to the unexposed group. RR helps quantify how much more (or less) likely an exposed group is to experience an outcome compared to an unexposed group."

**What it measures:** How much more likely are exposed people to develop the disease vs unexposed

**Formula:**
```
RR = Risk in Exposed / Risk in Unexposed
   = [a/(a+b)] / [c/(c+d)]
```

|  | Disease + | Disease − | Total |
|--|-----------|-----------|-------|
| **Exposed** | a | b | a+b |
| **Unexposed** | c | d | c+d |

**Interpretation:**
- RR = 1 → No difference
- RR > 1 → Exposure increases risk
- RR < 1 → Exposure is protective (e.g., vaccination)

**95% CI for RR:**
```
ln(RR) ± 1.96 × SE[ln(RR)]
Where SE[ln(RR)] = √(1/a − 1/(a+b) + 1/c − 1/(c+d))
Then exponentiate the limits to get CI on RR scale
```
- If 95% CI includes 1 → NOT statistically significant
- If 95% CI does NOT include 1 → Statistically significant

**Example:**
> In a cohort study: smokers have 12% heart disease risk; non-smokers have 4% risk.
> RR = 12% / 4% = **3**
> Interpretation: Smokers have 3 TIMES the risk of heart disease vs non-smokers
> If 95% CI = (1.8, 5.0) → CI doesn't include 1 → **Significant!**

---

#### 5. Risk Difference (RD) / Absolute Risk Reduction (ARR)

**Formula:**
```
RD = Risk in Exposed − Risk in Unexposed
   = [a/(a+b)] − [c/(c+d)]
```

**Example:**
> Drug reduces heart attack risk from 10% (control) to 5% (treatment)
> RD = 10% − 5% = **5%** (absolute risk reduction)

**Number Needed to Treat (NNT):**
```
NNT = 1 / ARR
```
- NNT = 1/0.05 = 20 → Need to treat 20 patients to prevent 1 heart attack

---

#### 6. Summary Table: Disease Frequency Measures

| Measure | Formula | Numerator | Denominator | Study |
|---------|---------|-----------|-------------|-------|
| Incidence Rate | New cases / Pop-at-risk × Time | New cases | Pop at risk | Cohort |
| Point Prevalence | Existing cases / Total pop | Existing cases | Total population | Cross-sectional |
| OR | (a×d)/(b×c) | Odds in cases | Odds in controls | Case-control |
| RR | [a/(a+b)] / [c/(c+d)] | Risk in exposed | Risk in unexposed | Cohort/RCT |
| RD (ARR) | Risk exposed − Risk unexposed | — | — | Cohort/RCT |
| NNT | 1/ARR | — | — | Clinical trials |

---

#### 7. Sensitivity and Specificity (Diagnostic Test Evaluation)

**Book Definitions (Book 1):**
> **Sensitivity:** "In an outbreak, tests with high sensitivity are used to ensure that as many cases as possible are identified."
> **Specificity:** "High specificity in diagnostic tests ensures that those who do not have the disease are correctly identified as such, avoiding false positives."

![Diagnostic Test 2x2 Table - Sensitivity, Specificity, PPV, NPV](images/sensitivity_specificity_2x2.png)

| Term | Definition | Formula |
|------|-----------|---------|
| **Sensitivity** | Ability to detect TRUE positives — correctly identifies those WITH the disease ("Rule OUT negative") | TP/(TP+FN) × 100 |
| **Specificity** | Ability to correctly identify TRUE negatives — correctly identifies those WITHOUT the disease ("Rule IN positive") | TN/(TN+FP) × 100 |
| **PPV** (Positive Predictive Value) | If test +ve, probability patient truly has disease | TP/(TP+FP) |
| **NPV** (Negative Predictive Value) | If test −ve, probability patient truly doesn't have disease | TN/(TN+FN) |

**Mnemonic:**
> **SnNout** = High **Sn**sitivity → **N**egative test rules **out** disease
> **SpPin** = High **Sp**ecificity → **P**ositive test rules **in** disease

#### 7B. ROC Curve (Receiver Operating Characteristic)

![ROC Curve](images/roc_curve.png)

**What is it?** A graph that shows how well a diagnostic test discriminates between disease+ and disease- at ALL possible cut-off points.

| AUC Value | Interpretation |
|-----------|---------------|
| 0.9–1.0 | Excellent |
| 0.8–0.9 | Good |
| 0.7–0.8 | Fair |
| 0.5–0.7 | Poor (near random chance) |

**Youden's Index** = Sensitivity + Specificity − 1 → gives the optimal cut-off point on the ROC curve.

---

---

#### 8A. Sources of Vital Statistics ⭐⭐ (Book 2 — Bilal Addition)

**Book Definition of Vital Statistics (Book 2 — Bilal):**
> "Vital statistics is defined as the systematic collection, compilation, analysis and interpretation of numerical information relating to vital events (important events like birth, death, marriage, divorce, etc.)."
> "Vital Statistics — The application of statistical methods in demography pertaining to vital events of birth, marriage and deaths."

**Book 1:**
> "Vital Statistics: This subset of demography deals with specific life events (births, deaths, marriages, etc.) and their trends. It provides essential data that informs public health and policy decisions."

**Book Definition of Demography (Book 2 — Bilal):**
> "Demography is defined as the scientific study of human population focusing on size, composition and distribution of human population. The subject Vital Statistics is a branch of Demography."

**Book 1:**
> "Demography: This broader field involves studying the overall characteristics and changes within populations, using vital statistics and other data. Demography encompasses a wide range of factors influencing population dynamics and their societal implications."

**Two Types of Demography:**
- **Static Demography** — Study of population structure at a given point in time (anatomy of communities)
- **Dynamic Demography** — Study of population change over time (physiology of communities)

**Sources of Vital Statistics in India:**

| Source | Details |
|--------|---------|
| **1. Census** | Complete count of entire population every 10 years (India: last in 2011) |
| **2. Civil Registration System** | Compulsory registration of births (within 14 days) and deaths (within 7 days) |
| **3. Hospital Statistics** | Records of births/deaths from hospitals and maternity homes |
| **4. Sample Registration Scheme (SRS)** | Continuous dual-record system for reliable vital statistics; started 1964 |
| **5. Model Registration Scheme (MRS)** | Continuous sampling in PHC head-quarter villages |
| **6. Research Publications** | Government reports, WHO publications, state health directorates |

**Census — Important Facts:**
- Father of Vital Statistics: **John Graunt** (1620–74) — analyzed London Bills of Mortality
- India's first census: **1872** (next in 1881; thereafter every 10 years)
- Data collected: Age, sex, marital status, education, economic status, fertility, citizenship, place of birth

**Census Uses in Health:**
- Calculates population-based health indices (birth rate, death rate, morbidity)
- Basis for planning all health services
- Computes average population growth rate
- Helps plan schools, hospitals, food supplies

---

#### 8B. WHO Definitions of Vital Events ⭐⭐⭐

> These definitions are FREQUENTLY ASKED in exams. Learn them precisely!

| Event | WHO Definition |
|-------|---------------|
| **Live Birth** | Complete expulsion/extraction from mother of a product of conception, irrespective of gestational duration, which shows ANY sign of life (heartbeat, cord pulsation, voluntary muscle movement) after separation |
| **Fetal Death** | Death prior to complete expulsion from mother — the fetus does NOT breathe or show any sign of life after separation |
| **Early Fetal Death (Abortion)** | Fetal death before 20 completed weeks of gestation |
| **Intermediate Fetal Death** | Fetal death between 20–28 completed weeks |
| **Late Fetal Death (Stillbirth)** | Fetal death at 28 or more completed weeks (≥ 28 weeks) |
| **Stillbirth** | Synonymous with late fetal death; forms part of perinatal mortality |
| **Death** | Permanent disappearance of all evidence of life after live birth (post-natal cessation of vital functions without possibility of resuscitation) |
| **Infant Death** | Death occurring under 1 year of age |
| **Neonatal Death** | Death occurring under 28 days of age |
| **Perinatal Death** | Deaths occurring after 28 weeks of fetal life in labor + in first 7 days after birth |
| **Maternal Death** | Death associated with complications of pregnancy, childbirth, and puerperium (WHO TRS 25, 1950) |

**Premature Infant:** Birth weight < 500 gm (5.5 lbs) or gestation < 37 weeks

---

#### 8C. Demography

> **Demography** = Scientific study of human populations — their size, structure, distribution, and changes over time (births, deaths, migration, aging).

**Key demographic concepts:**

**Sex Ratio:**
```
Sex Ratio = (Number of Males / Number of Females) × 1000
```
- India: ~940 females per 1000 males (as per census)

**Dependency Ratio:**
```
Dependency Ratio = (Dependents 0-14 + >65 years) / Working age (15-64) × 100
```
- High dependency ratio = economic strain on working-age population

---

#### 9. Fertility Measures ⭐⭐

![Demography - Key Rates and Formulas](images/vital_statistics_rates.png)

**Book Definition of CBR (Book 2 — Bilal):**
> "The crude birth rate is defined as the ratio of total live births during one year to the mid year estimated population per 1000."

**Book Definition of CDR (Book 1):**
> "Death Rate (CDR): Measures the total number of deaths in a population over a period, expressed per 1,000 or 100,000 people. CDR = (Number of Deaths / Total Population) × 1000."

**Book Definition of MMR (Book 1):**
> "Maternal Mortality Ratio (MMR): Number of maternal deaths per 100,000 live births."

**Book Definition of MMR (Book 2 — Bilal):**
> "Maternal death is defined as obstetric deaths during pregnancy or after delivery within 42 days (post partum period). MMR = (No. of maternal deaths / Total live births in 1 year) × 100,000."

| Measure | Formula | Denominator Population |
|---------|---------|----------------------|
| **Crude Birth Rate (CBR)** | Live births / Total pop × 1000 | Total population |
| **General Fertility Rate (GFR)** | Live births / Women 15-49 years × 1000 | Women of reproductive age |
| **Age-Specific Fertility Rate (ASFR)** | Births in age group / Women in that age group × 1000 | Women in specific age group |
| **Total Fertility Rate (TFR)** | Sum of ASFRs × 5 (or interval) | Women throughout reproductive life |
| **Gross Reproduction Rate (GRR)** | TFR × Proportion of female births | — |
| **Net Reproduction Rate (NRR)** | GRR adjusted for female survival rates | — |

**TFR Interpretation:**
- TFR = 2.1 = Replacement level fertility (population stable)
- TFR > 2.1 = Population growing
- TFR < 2.1 = Population declining

**NRR Interpretation:**
- NRR = 1 → Population replacing itself
- NRR > 1 → Population growing
- NRR < 1 → Population declining

---

#### 10. Mortality Measures (Vital Statistics) ⭐⭐⭐

| Measure | Formula | Per unit |
|---------|---------|---------|
| **Crude Death Rate (CDR)** | Total deaths / Total population × 1000 | Per 1,000 |
| **Infant Mortality Rate (IMR)** | Deaths <1 year / Live births × 1000 | Per 1,000 live births |
| **Neonatal Mortality Rate (NMR)** | Deaths <28 days / Live births × 1000 | Per 1,000 live births |
| **Perinatal Mortality Rate (PMR)** | (Stillbirths + Deaths in 1st week) / Total births × 1000 | Per 1,000 births |
| **Maternal Mortality Rate (MMR)** | Maternal deaths / Live births × 100,000 | Per 100,000 live births |
| **Case Fatality Rate (CFR)** | Deaths from disease / Cases of disease × 100 | Percentage |
| **Standardized Mortality Ratio (SMR)** | Observed deaths / Expected deaths × 100 | Percentage |
| **Age-Specific Mortality Rate (ASMR)** | Deaths in age group / Population in age group × 1,000 | Per 1,000 |

**Example Calculations:**
> City with 100,000 population, 500 deaths:
> CDR = 500/100,000 × 1000 = **5 per 1,000**

> Hospital had 50 maternal deaths out of 50,000 live births:
> MMR = 50/50,000 × 100,000 = **100 per 100,000 live births**

---

#### 11. Hospital Statistics

| Measure | Formula |
|---------|---------|
| **Bed Occupancy Rate** | Total patient days / Total bed-days available × 100 |
| **Average Length of Stay (ALOS)** | Total patient days / Number of discharges |
| **Admission Rate** | Number of admissions / Total population × 1000 |
| **Readmission Rate** | Number of readmissions / Number of discharges × 1000 |
| **Case Mix Index (CMI)** | Sum of DRG weights for all cases / Total number of cases |

---

#### 12. Types of Rates & Adjustment ⭐⭐ (Book 2 — Bilal Addition)

> An extremely exam-relevant section on how health rates are classified and compared across populations.

**Rate vs Ratio vs Proportion:**
- **Rate** = Measure of speed of occurrence over time; includes a time factor  
  Formula: `Number of events in period / Population at risk × multiplier (100/1000/10,000)`
- **Ratio** = Relationship between two numbers; no time factor required
- **Proportion** = A type of ratio where numerator is part of denominator; no time factor

**Types of Rates:**

| Type | Description | Formula | Example |
|------|-------------|---------|---------|
| **Crude Rate** | Calculated for entire population; no consideration of subgroups | Total events / Total mid-year population × 1000 | Crude Death Rate (CDR) |
| **Specific Rate** | Calculated for a specific group (age, sex, disease) | Events in specific group / Population of that group × 1000 | Infant Mortality Rate |
| **Standardized Rate** | Crude rate adjusted for age/sex to allow fair comparison between populations | Adjusted using direct or indirect method | Standardized Mortality Ratio (SMR) |

**Periodic Rates:**

| Rate | Period | Formula |
|------|--------|---------|
| **Quinquennial Rate** | 5 years | Events in 5 years / Mid-5-year population × 1000 |
| **Decennial Rate** | 10 years | Events in 10 years / Mid-10-year population × 1000 |
| **Monthly Rate** | 1 month | Events in month / Mid-year population × 1000 × 12 |
| **Quarterly Rate** | 3 months | Events in quarter / Mid-year population × 1000 × 4 |
| **Half-yearly Rate** | 6 months | Events in 6 months / Mid-year population × 1000 × 2 |

---

#### 13. Adjustment of Rates ⭐⭐

> When comparing death rates or other rates between different populations, crude rates can be misleading because populations differ in age/sex structure. Standardization removes this bias.

**Why needed?** 
Two hospitals may have different CDRs not because of quality of care, but because one has older/sicker patients. Adjustment gives FAIR comparison.

**Method 1: Direct Standardization**
1. Apply the **age-specific death rates** of each population to a **standard population**
2. Calculate expected deaths for each age group
3. Sum all expected deaths = gives **adjusted/standardized rate**
- Requires: Age-specific rates of the study population + A standard population

**Method 2: Indirect Standardization**
1. Used when **age-specific death rates NOT available** for the study population
2. Apply standard population's age-specific rates to the study population
3. Calculate **expected deaths** → Compare with **observed deaths**
4. **Standardized Mortality Ratio (SMR)** = (Observed deaths / Expected deaths) × 100
- SMR > 100 → Higher mortality than standard population
- SMR < 100 → Lower mortality than standard population
- SMR = 100 → Same mortality as standard population

**Example:**
```
Hospital A has 50 observed cancer deaths.
Using standard rates, expected deaths = 40.
SMR = (50/40) × 100 = 125
Interpretation: 25% higher mortality than expected — needs investigation!
```

> **Exam Tip:** 
> - Direct method → Apply study population's rates to standard population
> - Indirect method → Apply standard population's rates to study population
> - SMR is the product of indirect standardization

---

> 📦 **REVISION BOX — M5.U1 Disease Frequency & Vital Stats**
> - Incidence = NEW cases; Prevalence = EXISTING cases
> - Prevalence ≈ Incidence × Duration
> - OR for case-control: (a×d)/(b×c)
> - RR for cohort: Risk in exposed / Risk in unexposed
> - RD = Risk exposed − Risk unexposed; NNT = 1/ARR
> - Sensitivity = TP/(TP+FN); Specificity = TN/(TN+FP)
> - SnNout = High sensitivity rules Out; SpPin = High specificity rules In
> - IMR = Deaths <1yr / Live births × 1000 (most sensitive index of healthcare!)
> - MMR = Maternal deaths / Live births × 100,000
> - TFR = 2.1 = replacement level fertility
> - NRR = 1 → stable population; >1 → growing; <1 → declining
> - **Stillbirth** = Late fetal death ≥ 28 weeks gestation
> - **Neonatal death** = Death < 28 days; **Infant death** = Death < 1 year
> - **SMR** = (Observed deaths / Expected deaths) × 100 → indirect standardization
> - **Crude rate** = no subgroup adjustment; **Specific rate** = subgroup-specific
> - **Types of probability:** Subjective (Bayesian), Relative (Frequentist), Priori (Mathematical)
> - **Bayes theorem:** P(A|B) = P(B|A) × P(A) / P(B)

---

### 📝 PRACTICE QUESTIONS & MODEL ANSWERS — MODULE 5

---

#### **Q1. (LAQ — 10 marks) Define and differentiate between Incidence and Prevalence. Calculate prevalence and incidence from the following data.**

**Data:** In a town of 50,000 population:
- 500 people had diabetes at the beginning of 2024
- 200 new cases of diabetes were diagnosed during 2024
- 50 diabetes patients died during 2024

**Model Answer:**

**Definitions:**

| Feature | Incidence | Prevalence |
|---------|-----------|------------|
| **Definition** | Number of **new cases** occurring in a specified period | **Total cases** (old + new) existing at a given point/period |
| **Measures** | Risk of **developing** disease | **Burden** of disease in a population |
| **Types** | Incidence rate, Cumulative incidence | Point prevalence, Period prevalence |
| **Numerator** | New cases only | All existing cases (new + old) |
| **Use** | Studying **causation**, evaluating prevention programs | Healthcare **planning**, resource allocation |
| **Analogy** | Water flowing INTO a bucket | Total water IN the bucket |

**Calculations:**

**A. Point Prevalence (at the beginning of 2024):**

Formula: Point Prevalence = (Number of existing cases at a point in time / Total population) × 1000

Point Prevalence = (500 / 50,000) × 1000 = **10 per 1000 population**

**B. Period Prevalence (during 2024):**

Formula: Period Prevalence = (All cases during the period / Population at mid-period) × 1000

Total cases during 2024 = Existing cases at start + New cases = 500 + 200 = 700

(Note: Deaths reduce the pool, but they were counted as cases during the period)

Period Prevalence = (700 / 50,000) × 1000 = **14 per 1000 population**

**C. Incidence Rate (during 2024):**

Formula: Incidence Rate = (New cases during the period / Population at risk at mid-period) × 1000

Population at risk = Total population − Existing cases at start = 50,000 − 500 = 49,500

Incidence Rate = (200 / 49,500) × 1000 = **4.04 per 1000 population per year**

**Interpretation:**
- The **prevalence** (14 per 1000) tells us the total burden of diabetes in the community — useful for planning healthcare services
- The **incidence** (4.04 per 1000/year) tells us the rate at which new cases are developing — useful for evaluating prevention programs
- Relationship: **Prevalence ≈ Incidence × Duration** (for stable chronic diseases)

![Vital Statistics Rates](images/vital_statistics_rates.png)

---

#### **Q2. (SAQ — 5 marks) Define sensitivity and specificity. A screening test gives: 80 true positives, 10 false positives, 5 false negatives, 905 true negatives. Calculate sensitivity, specificity, and positive predictive value.**

**Model Answer:**

**Definitions:**
- **Sensitivity** = Ability of a test to correctly identify those WITH the disease (True Positive Rate)
- **Specificity** = Ability of a test to correctly identify those WITHOUT the disease (True Negative Rate)

![Sensitivity Specificity 2×2 Table](images/sensitivity_specificity_2x2.png)

**Step 1: Construct the 2×2 table**

|  | Disease Present | Disease Absent | Total |
|--|----------------|----------------|-------|
| **Test Positive** | TP = 80 | FP = 10 | 90 |
| **Test Negative** | FN = 5 | TN = 905 | 910 |
| **Total** | 85 | 915 | 1000 |

**Step 2: Calculations**

**Sensitivity** = TP / (TP + FN) × 100 = 80 / (80 + 5) × 100 = 80/85 × 100 = **94.12%**

**Specificity** = TN / (TN + FP) × 100 = 905 / (905 + 10) × 100 = 905/915 × 100 = **98.91%**

**Positive Predictive Value (PPV)** = TP / (TP + FP) × 100 = 80 / (80 + 10) × 100 = 80/90 × 100 = **88.89%**

**Step 3: Interpretation**
- **Sensitivity 94.12%** → The test correctly identifies 94.12% of people who actually have the disease (misses only 5.88%)
- **Specificity 98.91%** → The test correctly identifies 98.91% of people who are disease-free (only 1.09% false alarm rate)
- **PPV 88.89%** → If a person tests positive, there is an 88.89% chance they truly have the disease
- This is a **good screening test** — high sensitivity (few missed cases) AND high specificity (few false alarms)

---

#### **Q3. (SAQ — 5 marks) Define and calculate the Crude Death Rate, Infant Mortality Rate, and Maternal Mortality Ratio from the following data.**

**Data for a district in 2024:**
- Mid-year population: 200,000
- Total deaths: 1,400
- Live births: 4,000
- Infant deaths (< 1 year): 60
- Maternal deaths: 8

**Model Answer:**

**1. Crude Death Rate (CDR):**

Formula: CDR = (Total deaths in a year / Mid-year population) × 1000

CDR = (1,400 / 200,000) × 1000 = **7.0 per 1000 population**

Interpretation: 7 deaths occurred per 1000 persons in the district during 2024.

**2. Infant Mortality Rate (IMR):**

Formula: IMR = (Number of infant deaths < 1 year / Total live births in the same year) × 1000

IMR = (60 / 4,000) × 1000 = **15 per 1000 live births**

Interpretation: For every 1000 babies born alive, 15 died before reaching their first birthday. (India's national IMR ≈ 28 per 1000 in 2022; this district is performing better)

**3. Maternal Mortality Ratio (MMR):**

Formula: MMR = (Number of maternal deaths / Total live births) × 100,000

MMR = (8 / 4,000) × 100,000 = **200 per 100,000 live births**

Interpretation: For every 100,000 live births, 200 mothers died due to pregnancy-related complications. (India's national MMR ≈ 97 per 100,000 in 2022; this district needs improvement)

**Key distinctions:**
- CDR uses **mid-year population** as denominator
- IMR and MMR use **live births** as denominator
- MMR is expressed per **100,000** (not per 1000) because maternal deaths are relatively rare events

---

## MODULE 6: CORRELATION & REGRESSION

### M6.U1 — Correlation & Regression Analysis ⭐
> *Status: Complete (Book 1)*

---

#### 1. What is Correlation?

**Book Definition (Book 2 — Bilal):**
> "The strength of association or relationship between quantitatively continuous variables is called correlation."

**Book 1:**
> "Regression analysis is used to explore relationships between variables, for instance, it can help researchers understand how one variable (e.g., diet or exercise) affects another variable (e.g., blood pressure or cholesterol levels)."

> **In Simple Words:** Correlation = A statistical measure that describes the **strength and direction** of the linear relationship between two continuous variables.

**Important:** Correlation does NOT imply causation! High correlation between coffee and heart disease might be confounded by smoking.

---

#### 2. Scatter Diagram

> First step in correlation analysis — plot X on x-axis, Y on y-axis, each point represents one subject.

![Types of Scatter Plots and Correlation](images/scatter_plot_types.png)

**Types of correlation patterns:**
- **Positive correlation:** Both variables increase together (upward slope)
- **Negative correlation:** One increases as the other decreases (downward slope)
- **Zero correlation:** No pattern (random scatter)
- **Strong correlation:** Points clustered close to a line
- **Weak correlation:** Points widely scattered around a line

**Ayurveda Example:**
> Scatter plot of Vata imbalance score vs digestive health score → should show negative correlation (higher Vata imbalance → worse digestive health)

---

#### 3. Karl Pearson's Correlation Coefficient (r) ⭐⭐

> The standard measure of LINEAR correlation between two CONTINUOUS, NORMALLY DISTRIBUTED variables.

**Formula:**
```
r = Σ[(X − X̄)(Y − Ȳ)] / √[Σ(X − X̄)² × Σ(Y − Ȳ)²]
```

**Range:** −1 ≤ r ≤ +1

**Interpretation:**

| Value of r | Strength | Direction |
|------------|----------|-----------|
| r = +1 | Perfect | Positive |
| r = +0.7 to +0.9 | Strong | Positive |
| r = +0.4 to +0.7 | Moderate | Positive |
| r = +0.1 to +0.4 | Weak | Positive |
| r = 0 | None | — |
| r = −0.1 to −0.4 | Weak | Negative |
| r = −0.4 to −0.7 | Moderate | Negative |
| r = −0.7 to −0.9 | Strong | Negative |
| r = −1 | Perfect | Negative |

**When to use Pearson's r:**
- Both variables are continuous
- Both are normally distributed
- Relationship is LINEAR
- Sample size ≥ 20 pairs recommended

**Assumptions:**
1. Variables are continuous, normally distributed
2. Linear relationship between variables
3. No significant outliers
4. Homoscedasticity (constant variance)

**Worked Example — Herbal supplement and Sleep Quality:**
> 5 patients rated herbal supplement use (1-5) and sleep quality (1-5):
> Supplements: 1, 2, 3, 4, 5
> Sleep Quality: 1, 2, 3, 4, 5
- Deviation products: (−2)(−2)+(−1)(−1)+(0)(0)+(1)(1)+(2)(2) = 4+1+0+1+4 = 10
- Sum of squared deviations each: also 10 and 10
- r = 10 / √(10 × 10) = 10/10 = **+1** (perfect positive correlation)

**Dosha Imbalance and Digestive Health:**
> Data shows perfectly opposite pattern → r = **−1** (perfect negative correlation)

**Applications of Correlation in Medicine:**
1. Identifying risk factors (smoking and lung cancer correlation)
2. Assessing disease relationships (Pandu and Kaamala)
3. Evaluating treatment efficacy (drug dose vs symptom reduction)
4. Predictive modeling (genetic markers and disease risk)
5. Understanding biological mechanisms

**Limitations of Correlation:**
1. **Does NOT prove causation** — correlation ≠ causality
2. **Confounding variables** can create false correlations
3. **Directionality** — cannot tell which variable causes which
4. **Spurious correlations** — can occur by chance in large datasets
5. **Only measures linear** relationships — misses non-linear patterns
6. **Sensitive to outliers** — one outlier can dramatically change r

---

#### 4. Spearman's Rank Correlation (rs) ⭐⭐

> **Non-parametric alternative to Pearson's r** — used when data is ordinal, non-normal, or has outliers.

**When to use:**
- Data is ORDINAL (ranked)
- Data is non-normal
- Outliers are present
- Monotonic (but not necessarily linear) relationship

**Formula:**
```
rs = 1 − [6 × Σd²] / [n(n² − 1)]
```
Where:
- d = difference in ranks for each pair
- n = number of pairs

**Steps:**
1. Rank each variable separately (1=lowest)
2. Find the difference (d) between ranks for each subject
3. Square the differences (d²)
4. Sum the squared differences (Σd²)
5. Apply formula

**Example (n=4):**
- X: 10, 25, 35, 50 → Ranks: 1, 2, 3, 4
- Y: 15, 30, 45, 60 → Ranks: 1, 2, 3, 4
- d = 0, 0, 0, 0 → d² = 0, 0, 0, 0 → Σd² = 0
- rs = 1 − 6(0) / 4(16-1) = 1 − 0 = **+1** (perfect positive correlation)

---

#### 5. Comparison: Pearson vs Spearman

| Feature | Pearson's r | Spearman's rs |
|---------|-------------|---------------|
| Data type | Continuous, interval, ratio | Ordinal, or non-normal continuous |
| Distribution | Normal distribution required | No distribution assumption |
| Outliers | Sensitive to outliers | More resistant to outliers |
| Relationship type | Linear | Monotonic (any consistent direction) |
| Calculation | Based on actual values | Based on ranks |

---

#### 6. Simple Linear Regression ⭐⭐

> **Regression** = Building a mathematical MODEL to PREDICT one variable (Y) from another (X).
> Goes beyond correlation — regression gives us the EQUATION to predict!

**Regression Equation:**
```
Y = a + bX
```
- **Y** = Dependent (outcome) variable — what we predict
- **X** = Independent (predictor) variable — what we use to predict
- **b** = Slope (regression coefficient) = how much Y changes per unit increase in X
- **a** = Intercept = value of Y when X = 0

**Formula for b (slope):**
```
b = Σ(X − X̄)(Y − Ȳ) / Σ(X − X̄)²   = r × (Sy/Sx)
```

**Formula for a (intercept):**
```
a = Ȳ − b × X̄
```

**R-squared (R²) — Goodness of Fit:**
- R² = r² (for simple linear regression)
- Ranges 0-1; higher = better fit
- R² = 0.80 means 80% of Y's variation is explained by X

**Worked Example — Drug Dose and Health Improvement:**
> Drug dose (mg): 10, 20, 30, 40, 50
> Health improvement (%): 5, 10, 15, 20, 25
> Regression equation: Y = 0.5X − 0.5
> Interpretation: Each additional 1 mg of drug → 0.5% more improvement

**Ayurveda Example:**
> Ashwagandha dose (mg) vs cognitive improvement score
> Regression: Score = −5 + 0.1 × Dose
> Meaning: Each additional 100 mg Ashwagandha → 10 point improvement in cognitive score

**Assumptions of Linear Regression:**
1. Linear relationship between X and Y
2. Independent observations
3. Normally distributed residuals
4. Homoscedasticity (constant variance of residuals)
5. No multicollinearity (for multiple regression)

---

#### 7. Multiple Linear Regression

> Extension of simple regression — MULTIPLE predictors (X₁, X₂, X₃...) predict ONE continuous outcome (Y)

**Equation:**
```
Y = a + b₁X₁ + b₂X₂ + b₃X₃ + ...
```

**Key feature:** Each b coefficient shows the effect of that predictor while HOLDING ALL OTHERS CONSTANT.

**Example:**
> Predicting blood pressure (Y) from age (X₁), BMI (X₂), and sodium intake (X₃)
> Y = 80 + 0.3×Age + 0.5×BMI + 0.01×Sodium
> Interpretation: Each year of age adds 0.3 mmHg BP (holding BMI and sodium constant)

---

#### 8. Logistic Regression ⭐⭐

> Used when the **dependent variable (Y) is BINARY** (Yes/No, 0/1, Cured/Not Cured)
> Cannot use linear regression for binary outcomes → use logistic regression

**Purpose:** Predicts the PROBABILITY of a binary outcome occurring

**Key Output:** **Odds Ratio** from the regression coefficients

**Logit Function:**
```
logit(p) = log[p/(1-p)] = a + b₁X₁ + b₂X₂...
```
Where p = probability of the outcome

**Example:**
> Predicting probability of heart disease (Yes/No) from age, BMI, smoking status
> Each unit increase in age → 1.05 odds ratio → 5% increased odds of heart disease per year

---

#### 9. Survival Analysis — Kaplan-Meier Method ⭐⭐

![Kaplan-Meier Survival Curve](images/kaplan_meier_survival_curve.png)

> Used for **time-to-event data** when not all subjects experience the event by end of study.

**Key terms:**
- **Event:** The outcome of interest (death, relapse, treatment failure)
- **Censoring:** Participant doesn't experience event by end of study (lost to follow-up, study ends) — still contributes information
- **Survival time:** Time from start until event occurs or censoring

**Kaplan-Meier (KM) Method:**
- Non-parametric approach
- Calculates survival probability step-by-step at each event time
- Produces a STEP-DOWN SURVIVAL CURVE

**Formula:**
```
S(t) = Π [(n_i − d_i) / n_i]
```
- n_i = number at risk just before time t_i
- d_i = number who experienced the event at time t_i

**Kaplan-Meier Curve features:**
- Starts at S(0) = 1 (100% survival)
- Steps down each time an event occurs
- Remains flat between events
- Crosses at 50% → that point = **Median Survival Time**

**Censored observations:** Marked with tick marks (|) on the curve

**Log-Rank Test:** Statistical test to compare TWO or more KM survival curves
- p < 0.05 → survival curves are significantly different

**Applications:**
1. Comparing cancer treatment A vs B survival rates
2. Time to recurrence of disease
3. Time to side-effect resolution
4. Engineering reliability analysis

**Example:**
> Two cancer treatments compared:
> KM curves show Treatment A has higher survival probability at each time point
> Log-rank test p=0.02 → Treatment A is significantly better than B

---

#### 10. Correlation vs Regression — Key Differences

| Feature | Correlation | Regression |
|---------|-------------|-----------|
| **Purpose** | Measure strength/direction of relationship | Build predictive model |
| **Output** | Single number (r or rs) | Equation (Y = a + bX) |
| **Prediction** | Cannot predict | CAN predict Y from X |
| **Variables** | Both X and Y treated symmetrically | X is predictor, Y is outcome |
| **Direction** | r same if X and Y swapped | b changes if X and Y swapped |
| **Types** | Pearson, Spearman | Linear, Multiple, Logistic, Survival |

---

> 📦 **REVISION BOX — M6.U1 Correlation & Regression**
> - Pearson's r: continuous, normal data; −1 to +1; linear only
> - Spearman's rs: ordinal/non-normal data; ranks; monotonic relationships
> - Correlation ≠ Causation!
> - Regression equation: Y = a + bX
>   - b = slope (effect of X on Y)
>   - a = intercept (Y when X=0)
> - R² = % of Y variation explained by X (higher = better model)
> - Logistic regression: binary outcome (Yes/No); gives Odds Ratio
> - Kaplan-Meier: survival analysis; handles censored data
> - Median survival = time when 50% of subjects have experienced event
> - Log-rank test compares two survival curves

---

### 📝 PRACTICE QUESTIONS & MODEL ANSWERS — MODULE 6

---

#### **Q1. (SAQ — 5 marks) Calculate Pearson's correlation coefficient (r) for the following data and interpret the result.**

**Data:** Height (cm): 150, 160, 170, 180, 190 and Weight (kg): 50, 55, 60, 65, 70

**Model Answer:**

**Given:** n = 5

| X (Height) | Y (Weight) | XY | X² | Y² |
|-----------|-----------|------|------|------|
| 150 | 50 | 7500 | 22500 | 2500 |
| 160 | 55 | 8800 | 25600 | 3025 |
| 170 | 60 | 10200 | 28900 | 3600 |
| 180 | 65 | 11700 | 32400 | 4225 |
| 190 | 70 | 13300 | 36100 | 4900 |
| **ΣX = 850** | **ΣY = 300** | **ΣXY = 51500** | **ΣX² = 145500** | **ΣY² = 18250** |

**Formula:**

r = [nΣXY − ΣXΣY] / √{[nΣX² − (ΣX)²] × [nΣY² − (ΣY)²]}

**Step 1: Calculate numerator**

nΣXY − ΣXΣY = (5 × 51500) − (850 × 300) = 257500 − 255000 = **2500**

**Step 2: Calculate denominator**

nΣX² − (ΣX)² = (5 × 145500) − (850)² = 727500 − 722500 = **5000**

nΣY² − (ΣY)² = (5 × 18250) − (300)² = 91250 − 90000 = **1250**

√(5000 × 1250) = √6250000 = **2500**

**Step 3: Calculate r**

r = 2500 / 2500 = **+1.0**

**Interpretation:**

![Scatter Plot Types](images/scatter_plot_types.png)

- r = **+1.0** indicates a **perfect positive linear correlation** between height and weight
- As height increases, weight increases **proportionally** in a perfectly linear relationship
- Range of r: −1 to +1 (where 0 = no correlation)
- In clinical practice, r > 0.7 is generally considered a strong correlation

| r value | Strength |
|---------|----------|
| 0.00 – 0.25 | No/negligible correlation |
| 0.25 – 0.50 | Weak correlation |
| 0.50 – 0.75 | Moderate correlation |
| 0.75 – 1.00 | Strong correlation |

**Note:** Correlation does NOT imply causation. Even with r = 1.0, we cannot conclude that being taller *causes* more weight without considering confounders.

---

#### **Q2. (LAQ — 10 marks) A multiple regression model for predicting weight (kg) is: Y = 45 + 0.4 × Height (cm) + 0.3 × Age (years). (a) Interpret the regression equation. (b) Predict weight for a person with Height = 160 cm and Age = 25 years. (c) What are the assumptions of linear regression?**

**Model Answer:**

**(a) Interpretation of the regression equation (4 marks):**

The equation Y = 45 + 0.4 × Height + 0.3 × Age is a **multiple linear regression** equation with:

- **Y (Dependent variable):** Weight in kg (what we are predicting)
- **Intercept (a = 45):** When both Height = 0 cm and Age = 0 years, the predicted weight would be 45 kg. (This is a mathematical baseline; clinically, it represents the theoretical starting weight)
- **Coefficient of Height (b₁ = 0.4):** For every **1 cm increase in height**, the predicted weight increases by **0.4 kg**, keeping age constant. This is a **positive relationship** — taller people weigh more.
- **Coefficient of Age (b₂ = 0.3):** For every **1 year increase in age**, the predicted weight increases by **0.3 kg**, keeping height constant. This suggests weight tends to increase slightly with age.

Both independent variables (Height and Age) are **positive predictors** of weight.

**(b) Prediction (3 marks):**

**Given:** Height = 160 cm, Age = 25 years

Y = 45 + 0.4 × Height + 0.3 × Age

Y = 45 + 0.4 × 160 + 0.3 × 25

Y = 45 + 64 + 7.5

**Y = 116.5 kg**

Wait — this seems unusually high. Let's verify: the model predicts 116.5 kg for a 160 cm, 25-year-old person. This is likely because the model intercept and coefficients are hypothetical for exam purposes. In a real scenario, the intercept would be negative.

**Predicted weight = 116.5 kg**

**(c) Assumptions of linear regression (3 marks):**

1. **Linearity:** The relationship between independent and dependent variables is linear
2. **Independence of observations:** Each observation is independent of others
3. **Normality of residuals:** The residuals (errors) should be approximately normally distributed
4. **Homoscedasticity:** The variance of residuals should be constant across all levels of the independent variable (no "fanning out" pattern)
5. **No multicollinearity:** The independent variables (Height and Age) should not be highly correlated with each other (checked by VIF — Variance Inflation Factor)
6. **No significant outliers:** Extreme values can disproportionately influence the regression line

---

#### **Q3. (SAQ — 5 marks) Explain Kaplan-Meier survival analysis. What is the log-rank test?**

**Model Answer:**

**Kaplan-Meier Survival Analysis:**

- A **non-parametric method** used to estimate the **survival function** — the probability of surviving beyond a given time point
- Particularly useful in clinical trials and cohort studies where the outcome is **time to an event** (e.g., death, relapse, recovery)

![Kaplan-Meier Survival Curve](images/kaplan_meier_survival_curve.png)

**Key features:**
- Handles **censored data** — participants who are lost to follow-up or haven't experienced the event by the end of the study
- Produces a **step-wise survival curve** (Kaplan-Meier curve) that decreases with each event
- **Median survival time** = time at which the survival probability drops to 0.50 (50%)

**Kaplan-Meier estimator formula:**

S(t) = Π [(nᵢ − dᵢ) / nᵢ] for all time points up to t

Where:
- nᵢ = number at risk just before time tᵢ
- dᵢ = number of events (deaths) at time tᵢ

**Log-Rank Test:**

- A **hypothesis test** used to compare the survival distributions of **two or more groups**
- H₀: There is no difference in survival between the groups
- H₁: There is a significant difference in survival between the groups
- Test statistic follows a **Chi-square distribution** with df = (number of groups − 1)
- If p < 0.05 → reject H₀ → survival curves are significantly different

**Example:** Comparing 5-year survival between patients receiving Ayurvedic rasayana therapy vs standard care. If the log-rank test gives p = 0.03, we conclude the survival experience is significantly different between the two groups.

---

## FORMULAS QUICK REFERENCE
*To be filled progressively as each topic is covered*

| Formula | Name | When Used |
|---------|------|-----------|
| Mean = ΣX / n | Arithmetic Mean | Average of values |
| Median = middle value when sorted | Median | Skewed data, ordinal |
| SD = √[Σ(X-X̄)² / (n-1)] | Standard Deviation | Spread of data |
| SEM = SD / √n | Standard Error of Mean | How accurate is sample mean |
| 95% CI = X̄ ± 1.96 × SEM | Confidence Interval | Range where true mean lies |
| Z = (X - μ) / σ | Z-score | Normal distribution standardization |
| t = (X̄₁ - X̄₂) / SE_diff | Independent t-test | Compare 2 group means |
| χ² = Σ(O-E)²/E | Chi-square | Categorical data comparison |
| OR = (a×d) / (b×c) | Odds Ratio | Case-control study |
| RR = (a/(a+b)) / (c/(c+d)) | Relative Risk | Cohort study |
| r = Σ(X-X̄)(Y-Ȳ) / √[Σ(X-X̄)²·Σ(Y-Ȳ)²] | Pearson's r | Correlation |

---

## PARAMETRIC vs NON-PARAMETRIC COMPARISON TABLE
*(Critical for exam — often asked in SAQ)*

| Criteria | Parametric | Non-parametric |
|----------|-----------|----------------|
| Data type | Continuous/interval | Ordinal/nominal or non-normal continuous |
| Distribution assumption | Normal distribution required | No distribution assumption |
| Sample size | Usually larger | Can work with small samples |
| Statistical power | Higher | Lower |
| 2 related groups | Paired t-test | Wilcoxon Signed Rank |
| 2 independent groups | Independent t-test | Mann-Whitney U |
| 3+ groups | ANOVA | Kruskal-Wallis |
| 3+ related groups | Repeated measures ANOVA | Friedman test |
| Categorical data | — | Chi-square / Fisher's exact |

---

## IMPORTANT TERMS GLOSSARY

| Term | Simple Definition |
|------|------------------|
| Biostatistics | Application of statistics to biological and health data |
| Population | The entire group of interest in a study |
| Sample | A subset of the population selected for study |
| Parameter | A numerical measure describing the population (e.g., μ, σ) |
| Statistic | A numerical measure describing the sample (e.g., X̄, s) |
| Null Hypothesis (H0) | Assumes no difference/no effect exists |
| Alternate Hypothesis (H1) | Assumes difference/effect exists |
| Type I Error (α) | False positive — rejecting true H0 |
| Type II Error (β) | False negative — failing to reject false H0 |
| p-value | Probability of getting results as extreme as observed if H0 is true |
| Level of significance | Threshold for rejecting H0 (usually α = 0.05) |
| Power (1-β) | Probability of correctly detecting a true effect |
| Standard Deviation (SD) | Average spread of data around the mean |
| Standard Error (SE) | Spread of sample means around the population mean |
| Confidence Interval (CI) | Range within which true population value likely falls |
| Normal distribution | Symmetric bell-shaped distribution; mean=median=mode |
| Binomial distribution | Distribution for binary outcomes (success/failure) |
| Poisson distribution | Distribution for rare events in a fixed time/space |
| Incidence | New cases occurring in a defined population over a period |
| Prevalence | All existing cases in a population at a point in time |
| Odds Ratio | Ratio of odds of exposure in cases vs controls |
| Relative Risk | Ratio of risk in exposed group vs unexposed group |
| Correlation | Measure of linear relationship between two variables |
| Regression | Equation to predict one variable from another |
| ANOVA | Analysis of Variance — compares means of 3+ groups |
| Post hoc test | Test done after ANOVA to find which specific groups differ |
| Kaplan-Meier | Non-parametric method to estimate survival probability over time |

---

## STATISTICAL SOFTWARE (Appendix — Book 2)

> Brief awareness for exams — examiners may ask "name statistical software used in research."

| Software | Developer | Key Features |
|----------|----------|-------------|
| **SPSS** (Statistical Package for Social Sciences) | IBM | Most used in medical/Ayurveda research; menu-driven; Base, Advanced, Regression modules; Data view + Variable view |
| **GraphPad Prism** | GraphPad Software | Excellent for graphs + basic stats; common in pharmacological research |
| **GraphPad InStat** | GraphPad Software | Quick non-parametric tests, Fisher, Chi-square, t-tests |
| **R** | Open source | Free; powerful; requires coding; gold standard for advanced analysis |
| **MS Excel** | Microsoft | Basic stats, graphing; limited for advanced tests but good for data entry |
| **Stata** | StataCorp | Popular in epidemiology and public health research |

**Common tests available in SPSS:**
- Descriptive statistics, frequencies, cross-tabs
- Chi-square, Fisher's exact, McNemar's
- t-tests (paired, independent), Z-test
- ANOVA (one-way, two-way, repeated measures)
- Non-parametric tests (Mann-Whitney, Wilcoxon, Kruskal-Wallis, Friedman)
- Correlation (Pearson, Spearman)
- Regression (linear, logistic, multiple)
- Survival analysis (Kaplan-Meier, Cox regression)

---

## BIOLOGICAL VARIABILITY (Appendix — Book 2)

> Understanding sources of variation is essential before conducting any statistical analysis.

| Type | What it is | Example |
|------|-----------|---------|
| **Inter-individual variability** | Differences BETWEEN different individuals | Different patients have different normal BP |
| **Intra-individual variability** | Variation WITHIN the same individual at different times | Same patient's BP varies morning vs evening |
| **Observer variability** | Differences in measurement by different observers | Two doctors measure same patient's BP differently |
| **Instrument variability** | Variations due to measurement equipment | Different sphygmomanometers give slightly different readings |
| **Sampling variability** | Variations between different samples from the same population | Different random samples from same city give slightly different mean BP |

> **Key point:** Statistical tests account for these variations. This is exactly WHY we need standard error, confidence intervals, and significance testing!

---

## RUNNING REVISION TABLE
*Use for last-day / last-hour revision*

| Topic | Key Formula/Concept | Exam Tip |
|-------|-------------------|---------|
| **Arithmetic Mean** | X̄ = ΣX/n | Best for symmetric normal data |
| **Median** | Middle value when sorted | Use for skewed data, ordinal |
| **Mode** | Most frequent value | Use for categorical/nominal data |
| **Standard Deviation** | SD = √[Σ(X-X̄)²/(n-1)] | Spread within sample |
| **Standard Error** | SE = SD/√n | Precision of sample mean estimate |
| **Normal distribution** | Mean=Median=Mode; 68-95-99.7 rule | Bell-shaped, symmetric |
| **Z-score** | Z = (X-μ)/σ | Standardize to Normal(0,1) |
| **Binomial** | Mean=np, P=C(n,k)pᵏ(1-p)ⁿ⁻ᵏ | Binary outcomes, fixed n trials |
| **Poisson** | Mean=Variance=λ | Rare events in fixed time/space |
| **95% CI** | X̄ ± 1.96 × SE | Z=1.96 for 95%; 2.576 for 99% |
| **Type I Error (α)** | False Positive = rejecting true H₀ | α=0.05 usually |
| **Type II Error (β)** | False Negative = missing real effect | Power = 1-β |
| **p-value <0.05** | Reject H₀; statistically significant | Not clinically significant! |
| **Z-test** | n≥30, known σ; Z=(X̄-μ₀)/(σ/√n) | Large sample, known population SD |
| **Paired t-test** | t=d̄/(Sd/√n); same group before/after | Pre-post design, same subjects |
| **Independent t-test** | Two different groups; pooled variance | Compare 2 independent groups |
| **F-test** | F=s₁²/s₂²; compare variances | Test if 2 groups have equal variance |
| **One-way ANOVA** | F=MSB/MSE; 3+ groups | Compare 3+ group means; post-hoc after |
| **Repeated Measures ANOVA** | Same subjects 3+ times | Within-subject; Friedman if non-normal |
| **Chi-square** | χ²=Σ(O-E)²/E; categorical | df=(r-1)(c-1); expected cell≥5 |
| **Fisher's Exact** | Exact probability; 2×2 small sample | When expected cell <5 |
| **McNemar's** | (b-c)²/(b+c); paired categories | Same subject, before-after binary |
| **Wilcoxon Signed-Rank** | Ranks paired differences | Non-parametric paired t-test |
| **Mann-Whitney U** | Ranks all values combined | Non-parametric independent t-test |
| **Kruskal-Wallis** | H-statistic + chi-square table | Non-parametric ANOVA; Dunn's post-hoc |
| **Odds Ratio (OR)** | (a×d)/(b×c) | Case-control studies |
| **Relative Risk (RR)** | [a/(a+b)] / [c/(c+d)] | Cohort studies, RCTs |
| **Risk Difference (RD)** | Risk exposed − Risk unexposed | NNT = 1/RD |
| **Incidence** | New cases / Pop-at-risk × Time | Measures disease occurrence |
| **Prevalence** | Existing cases / Total population | Measures disease burden |
| **IMR** | Deaths <1yr / Live births × 1000 | Most sensitive health index! |
| **MMR** | Maternal deaths / Live births × 100,000 | Maternal healthcare quality |
| **Stillbirth** | Late fetal death ≥ 28 weeks gestation | ≠ Neonatal death (occurs after birth) |
| **Neonatal death** | Death <28 days after live birth | Early: <7d; Late: 7–28d |
| **Infant death** | Death <1 year of age | Includes neonatal deaths |
| **SMR** | Observed deaths / Expected deaths × 100 | >100 = excess mortality |
| **Crude Rate** | Total events / Mid-year population × K | No age/sex adjustment |
| **Specific Rate** | Events in subgroup / Subgroup population × K | Age, sex, disease-specific |
| **Types of Probability** | Subjective (Bayesian), Relative (Frequentist), Priori (Mathematical) | Bayesian uses prior beliefs |
| **Bayes' Theorem** | P(A\|B) = P(B\|A)×P(A)/P(B) | Posterior = Likelihood × Prior / Evidence |
| **Pearson's r** | Formula involving deviations; -1 to +1 | Continuous, normal, linear |
| **Spearman's rs** | 1 − 6Σd²/n(n²-1); ranks | Ordinal, non-normal, outliers |
| **Linear Regression** | Y = a + bX; R² = goodness of fit | Predict continuous Y from X |
| **Logistic Regression** | Binary outcome; gives OR | Predict Yes/No outcome |
| **Kaplan-Meier** | Step-down survival curve; handles censoring | Time-to-event analysis |

---

## COMPREHENSIVE NUMERICAL EXAMPLES SUMMARY

### Sample Size Formulas:
- **For proportion:** n = Z² × p × q / d² (use p=0.5 if unknown)
- **For mean:** n = Z² × σ² / d²
- **For two means (RCT):** n = 2σ²(Zα + Zβ)² / d²

### Key Statistical Test Decision:

```
WHAT ARE YOU COMPARING?
│
├── CATEGORICAL DATA (counts, proportions)?
│   ├── Large sample → Chi-square
│   ├── Small sample / 2×2 → Fisher's Exact
│   └── Paired before-after categorical → McNemar's
│
├── 2 GROUPS?
│   ├── Same subjects (before/after)
│   │   ├── Normal data → Paired t-test
│   │   └── Non-normal → Wilcoxon Signed-Rank
│   └── Different subjects (independent)
│       ├── Normal, n≥30, known σ → Z-test
│       ├── Normal, n<30, unknown σ → Independent t-test
│       └── Non-normal → Mann-Whitney U
│
├── 3+ GROUPS?
│   ├── Independent groups
│   │   ├── Normal → One-way ANOVA
│   │   └── Non-normal → Kruskal-Wallis (+ Dunn's post-hoc)
│   └── Same subjects (repeated)
│       ├── Normal → Repeated Measures ANOVA
│       └── Non-normal → Friedman test
│
├── ASSOCIATION between 2 variables?
│   ├── Both continuous, normal → Pearson's r
│   ├── Ordinal or non-normal → Spearman's rs
│   └── Want to PREDICT → Regression
│       ├── Predict continuous outcome → Linear regression
│       ├── Predict binary outcome → Logistic regression
│       └── Time-to-event outcome → Kaplan-Meier / Cox regression
│
└── COMPARE VARIANCES (not means)?
    └── F-test
```

---

*Last updated: Book 1 + Book 2 complete. Gap analysis done. All gaps filled: Percentiles (ogive + formula + worked example), QD = (Q3-Q1)/2, Sampling Distribution concept, 95% CI for OR and RR (Woolf method), RM ANOVA post-hoc (Bonferroni/Sidak/LSD + sphericity), Biological Variability types, Statistical Software (SPSS/GraphPad/R), Types of Probability + Bayes Theorem, WHO Vital Events, Sources of Vital Stats, Types of Rates, Rate Adjustment.*

---

## SAMPLE PAPER 1 — BIOSTATISTICS (Based on Actual 2025 Paper)

**Subject:** Biostatistics | **Code:** AYPG-BS | **Time:** 3 Hours | **Max Marks:** 100
**Instructions:** All questions are compulsory.

**Blueprint Compliance Map:**

| Q# | Topic | Source Module | Syllabus Pool |
|----|-------|-------------|---------------|
| Q1 (ABQ) | Independent t-test + Paired t-test (clinical trial) | M3.U2 | ABQ pool (M2.U1/U2/M3.U1/U2) ✅ |
| Q2 (LAQ) | Sampling techniques (probability + non-probability) | M2.U2 | LAQ-1/2 pool ✅ |
| Q3 (LAQ) | Mean + SD calculation (pulse rates) | M1.U1 | LAQ-1 pool (M1.U1) ✅ |
| Q4 (LAQ) | Regression interpretation + prediction | M6.U1 | SAQ-7 pool (extended) |
| Q5 (LAQ) | Non-parametric tests (4 types) | M4.U1 | SAQ-5 pool (extended) |
| Q6 (SAQ) | Qualitative vs quantitative data + variables | M1.U1 | SAQ-1 pool ✅ |
| Q7 (SAQ) | Standard normal distribution + z-score | M2.U1 | SAQ-2 pool ✅ |
| Q8 (SAQ) | 95% CI calculation | M3.U1 | SAQ-3 pool ✅ |
| Q9 (SAQ) | p-value + statistical vs clinical significance | M3.U1 | SAQ-3 pool ✅ |
| Q10 (SAQ) | One-sample t-test numerical | M3.U2 | SAQ-4 pool ✅ |
| Q11 (SAQ) | Kruskal-Wallis test | M4.U1 | SAQ-5 pool ✅ |
| Q12 (SAQ) | Pearson's correlation numerical | M6.U1 | SAQ-7 pool ✅ |
| Q13 (SAQ) | Odds Ratio calculation | M5.U1 | SAQ-6 pool ✅ |

---

### SECTION A: APPLICATION BASED QUESTION (ABQ) — 20 Marks

---

#### **Q1. A clinical trial was conducted to compare the effectiveness of two treatments for hypertension. 30 patients were randomly assigned to two groups of 15 each. Group A received Treatment A and Group B received Treatment B. Blood pressure was measured before and after treatment.**

**Results:**
- Group A: Pre-treatment mean SBP = 150 mmHg, Post-treatment mean SBP = 140 mmHg, Mean difference = 10 mmHg, SD of difference = 5 mmHg
- Group B: Pre-treatment mean SBP = 152 mmHg, Post-treatment mean SBP = 140 mmHg, Mean difference = 12 mmHg, SD of difference = 3 mmHg

**For comparing between-group effectiveness:**
- Group A: Mean reduction = 10 mmHg, SD = 5
- Group B: Mean reduction = 2 mmHg, SD = 4
- n₁ = n₂ = 15
- Critical value of t at 5% significance level with df = 28 is 2.048

**Answer the following:**
**(a)** Identify the appropriate statistical test for comparing the two treatments. Justify. (2 marks)
**(b)** State the null and alternative hypotheses. (2 marks)
**(c)** Which test would you use to compare pre- and post-treatment BP within each group? Explain why. (4 marks)
**(d)** Calculate the independent samples t-test with pooled variance to compare mean BP reduction between the two groups. (8 marks)
**(e)** State the assumptions of the test used in part (d). (4 marks)

---

### MODEL ANSWER — Q1

---

**(a) Appropriate test (2 marks):**

The appropriate test for comparing the mean BP reduction between two independent groups is the **Independent Samples t-test (Unpaired t-test)** with pooled variance.

**Justification:**
- There are **two independent groups** (different patients in each group)
- The outcome variable (BP reduction in mmHg) is **continuous** and measured on a **ratio scale**
- We want to compare the **means** of the two groups
- Sample sizes are small (n = 15 each) but we assume normality

![Statistical Test Selection Flowchart](images/statistical_test_selection_flowchart.png)

---

**(b) Hypotheses (2 marks):**

- **H₀ (Null Hypothesis):** μ_A = μ_B — There is no significant difference in the mean BP reduction between Treatment A and Treatment B.
- **H₁ (Alternative Hypothesis):** μ_A ≠ μ_B — There is a significant difference in the mean BP reduction between Treatment A and Treatment B. (Two-tailed test)

---

**(c) Test for within-group comparison (4 marks):**

For comparing **pre- and post-treatment BP within the same group**, we use the **Paired t-test (Dependent samples t-test)**.

**Reason:**
- The **same patients** are measured at two time points (before and after treatment)
- Observations are **not independent** — each patient serves as their own control
- The data is paired (each pre-treatment value has a corresponding post-treatment value from the same patient)
- The outcome (BP) is continuous and approximately normally distributed

**Paired t-test formula:** t = d̄ / (SD_d / √n)

Where:
- d̄ = mean of the differences (pre − post)
- SD_d = standard deviation of the differences
- n = number of pairs

**Example for Group A:**
- d̄ = 10 mmHg, SD_d = 5 mmHg, n = 15
- t = 10 / (5 / √15) = 10 / (5 / 3.873) = 10 / 1.291 = **7.746**
- df = n − 1 = 14
- Since t = 7.746 is very large (critical t at df=14, α=0.05 ≈ 2.145), Treatment A produces a **statistically significant** reduction in BP within the group.

---

**(d) Independent t-test calculation with pooled variance (8 marks):**

**Given:**
- Group A: X̄₁ = 10 mmHg, SD₁ = 5, n₁ = 15
- Group B: X̄₂ = 2 mmHg, SD₂ = 4, n₂ = 15
- α = 0.05 (two-tailed), df = 28, t_critical = 2.048

**Step 1: Calculate Pooled Variance (Sp²)**

Formula: Sp² = [(n₁ − 1) × SD₁² + (n₂ − 1) × SD₂²] / (n₁ + n₂ − 2)

Sp² = [(15 − 1) × 5² + (15 − 1) × 4²] / (15 + 15 − 2)

Sp² = [(14 × 25) + (14 × 16)] / 28

Sp² = [350 + 224] / 28

Sp² = 574 / 28

**Sp² = 20.5**

**Step 2: Calculate Pooled Standard Deviation**

Sp = √20.5 = **4.528**

**Step 3: Calculate Standard Error of the difference between means**

Formula: SE = Sp × √(1/n₁ + 1/n₂)

SE = 4.528 × √(1/15 + 1/15)

SE = 4.528 × √(2/15)

SE = 4.528 × √(0.1333)

SE = 4.528 × 0.3651

**SE = 1.654**

**Step 4: Calculate the t-statistic**

Formula: t = (X̄₁ − X̄₂) / SE

t = (10 − 2) / 1.654

t = 8 / 1.654

**t = 4.837**

**Step 5: Decision Rule**

| Value | Result |
|-------|--------|
| t calculated | **4.837** |
| t critical (α=0.05, df=28, two-tailed) | **2.048** |
| Decision | t_calc (4.837) > t_crit (2.048) → **Reject H₀** |

**Step 6: Conclusion**

Since the calculated t-value (4.837) is greater than the critical t-value (2.048), we **reject the null hypothesis** at the 5% level of significance. There is a **statistically significant difference** in mean BP reduction between Treatment A (10 mmHg) and Treatment B (2 mmHg). Treatment A is significantly more effective in reducing blood pressure.

---

**(e) Assumptions (4 marks):**

1. **Normality:** The BP reduction data in both groups should follow a normal (or approximately normal) distribution. This can be checked using the Shapiro-Wilk test or by examining Q-Q plots.

2. **Homogeneity of variances (Equal variances):** The population variances of the two groups should be approximately equal. This is checked using **Levene's test**. Here, SD₁ = 5 and SD₂ = 4, which are reasonably similar, supporting this assumption. (If variances are unequal, use Welch's t-test instead.)

3. **Independence:** The observations in the two groups must be independent — different patients in each group, with no patient appearing in both groups.

4. **Continuous data on interval/ratio scale:** The outcome variable (BP reduction in mmHg) is measured on a ratio scale, satisfying this assumption.

5. **Random assignment:** Patients should be randomly assigned to the two treatment groups to ensure there is no systematic bias in group allocation.

---

### SECTION B: LONG ANSWER QUESTIONS (LAQ) — 4 × 10 = 40 Marks

---

#### **Q2. (10 marks) Explain probability and non-probability sampling techniques. Discuss different types under each with suitable examples from health research.**

---

### MODEL ANSWER — Q2

**Definition:** Sampling is the process of selecting a representative subset (sample) from a larger group (population) for study. The aim is to draw conclusions about the population without studying every individual.

![Sampling Techniques Overview](images/sampling_techniques_tree.png)

**A. PROBABILITY SAMPLING (Random Sampling)**

Each member of the population has a **known, non-zero probability** of being selected. Results can be **generalized** to the whole population.

| Type | Method | Example | Advantages | Disadvantages |
|------|--------|---------|------------|---------------|
| **Simple Random Sampling (SRS)** | Every individual has equal chance; use lottery method or random number table | Select 100 patients from 2000 OPD records using a random number generator | No bias, simple concept | Requires complete list (sampling frame), may be impractical for large populations |
| **Systematic Sampling** | Select every kᵗʰ individual (k = N/n); start with random starting point | From 1000 patients, k = 1000/100 = 10; randomly start at patient #3, then select 3, 13, 23, 33... | Easy to implement, no full list needed | Periodic patterns in list can cause bias |
| **Stratified Random Sampling** | Divide population into subgroups (strata), then SRS within each stratum | Divide patients by Prakriti (Vata/Pitta/Kapha), then randomly sample from each. Or stratify by age groups (20-40, 40-60, 60+) | Ensures representation of all subgroups, increases precision | Need to know strata in advance, more complex |
| **Cluster Sampling** | Divide into natural clusters (geographic areas), randomly select clusters, study ALL in selected clusters | Randomly select 5 PHCs from 50 in a district, study all diabetic patients in those 5 PHCs | Cost-effective for geographically spread populations | Higher sampling error than SRS, cluster homogeneity reduces precision |
| **Multistage Sampling** | Multiple levels: select clusters → sub-clusters → individuals | Select states → districts → PHCs → patients | Practical for very large populations (national surveys like NFHS) | Most complex design, cumulative errors possible |

**B. NON-PROBABILITY SAMPLING (Non-Random)**

Selection is **not random**; some individuals may have zero probability of selection. Results are **not generalizable** but useful when probability methods are impractical.

| Type | Method | Example | When to Use |
|------|--------|---------|-------------|
| **Convenience Sampling** | Select whoever is easily available | Patients who visit OPD on a particular day | Pilot studies, preliminary investigations |
| **Purposive (Judgmental)** | Researcher deliberately selects based on criteria | Selecting only experienced Vaidyas (>20 years) for a knowledge survey | When specific characteristics are needed |
| **Quota Sampling** | Non-random version of stratified; fill quotas | Recruit 50 males and 50 females (not randomly) | Quick surveys with subgroup representation needed |
| **Snowball Sampling** | Existing participants refer others | Studying patients with rare Ayurvedic drug toxicity — each patient helps find others | Rare diseases, hidden populations |

**Key Differences:**

| Feature | Probability Sampling | Non-Probability Sampling |
|---------|---------------------|--------------------------|
| Selection | Random | Non-random |
| Bias | Minimal | May have selection bias |
| Generalizability | Results generalizable | Results NOT generalizable |
| Use | Definitive studies, RCTs | Exploratory studies, pilot studies |
| Cost | Higher | Lower |

---

#### **Q3. (10 marks) The following are the pulse rates (beats/min) of 10 healthy volunteers: 74, 72, 76, 78, 80, 74, 85, 83, 77, 79. Calculate the Mean and Standard Deviation. Interpret the results.**

---

### MODEL ANSWER — Q3

**Given data:** X = 74, 72, 76, 78, 80, 74, 85, 83, 77, 79; **n = 10**

**Step 1: Calculate the Mean (X̄)**

Formula: X̄ = ΣX / n

ΣX = 74 + 72 + 76 + 78 + 80 + 74 + 85 + 83 + 77 + 79 = **778**

X̄ = 778 / 10 = **77.8 beats/min**

**Step 2: Calculate Standard Deviation (SD)**

Formula: SD = √[Σ(X − X̄)² / (n − 1)]

| X | X − X̄ | (X − X̄)² |
|---|--------|-----------|
| 74 | −3.8 | 14.44 |
| 72 | −5.8 | 33.64 |
| 76 | −1.8 | 3.24 |
| 78 | +0.2 | 0.04 |
| 80 | +2.2 | 4.84 |
| 74 | −3.8 | 14.44 |
| 85 | +7.2 | 51.84 |
| 83 | +5.2 | 27.04 |
| 77 | −0.8 | 0.64 |
| 79 | +1.2 | 1.44 |
| **Total** | **0** | **Σ(X−X̄)² = 151.60** |

Variance (s²) = 151.60 / (10 − 1) = 151.60 / 9 = **16.844**

SD = √16.844 = **4.10 beats/min**

**Step 3: Additional calculations for completeness**

Standard Error (SE) = SD / √n = 4.10 / √10 = 4.10 / 3.162 = **1.30 beats/min**

Coefficient of Variation (CV) = (SD / X̄) × 100 = (4.10 / 77.8) × 100 = **5.27%**

**Step 4: Interpretation**

- **Mean pulse rate = 77.8 beats/min:** This falls within the normal resting pulse rate range of 60–100 beats/min. The group average is healthy.
- **SD = 4.10 beats/min:** The data values are clustered relatively close to the mean. Most pulse rates fall within one SD of the mean, i.e., between 73.7 and 81.9 beats/min (X̄ ± 1 SD).
- **Range:** By the 68-95-99.7 rule:
  - 68% of values fall within 77.8 ± 4.10 = **73.7 to 81.9**
  - 95% of values fall within 77.8 ± 8.20 = **69.6 to 86.0**
- **CV = 5.27%:** Very low variability — the pulse rates are highly consistent across volunteers.
- **Clinical conclusion:** All 10 volunteers have normal resting pulse rates with minimal inter-individual variation. No abnormalities detected.

---

#### **Q4. (10 marks) A regression model for predicting weight (kg) is given by: Y = 45 + 0.4 × Height (cm) + 0.3 × Age (years). (a) Interpret the regression equation and each coefficient. (b) Predict the weight for a person with Height = 160 cm and Age = 25 years. (c) What is R² and why is it important?**

---

### MODEL ANSWER — Q4

**(a) Interpretation of the regression equation (5 marks):**

The equation **Y = 45 + 0.4 × Height + 0.3 × Age** is a **Multiple Linear Regression** equation because it uses more than one independent (predictor) variable to predict the dependent (outcome) variable.

**Components:**

| Component | Symbol | Value | Interpretation |
|-----------|--------|-------|----------------|
| Dependent variable | Y | Weight (kg) | The variable being predicted (outcome) |
| Intercept (constant) | a | 45 | Predicted weight when Height = 0 and Age = 0 (mathematical baseline) |
| Regression coefficient for Height | b₁ | 0.4 | For every 1 cm increase in height, weight increases by 0.4 kg, **holding age constant** |
| Regression coefficient for Age | b₂ | 0.3 | For every 1 year increase in age, weight increases by 0.3 kg, **holding height constant** |

**Key points of interpretation:**
- Both coefficients are **positive**, meaning both height and age are positively associated with weight
- The coefficient for height (0.4) is larger than age (0.3), suggesting height has a slightly greater effect on weight per unit change
- The phrase "holding constant" (ceteris paribus) is critical — each coefficient represents the **independent** effect of that variable

**(b) Prediction (2 marks):**

**Given:** Height = 160 cm, Age = 25 years

Y = 45 + 0.4 × 160 + 0.3 × 25

Y = 45 + 64.0 + 7.5

**Y = 116.5 kg**

The predicted weight for a person who is 160 cm tall and 25 years old is **116.5 kg** based on this model.

(Note: This value appears high, which suggests the model may have a limited range of valid predictions or the intercept may not be clinically realistic. In practice, the model should only be used within the range of data it was derived from.)

**(c) R² (Coefficient of Determination) (3 marks):**

**Definition:** R² is the proportion of the variance in the dependent variable (Y) that is explained by the independent variables in the regression model.

**Formula:** R² = Explained variance / Total variance = 1 − (Residual SS / Total SS)

**Range:** 0 to 1 (or 0% to 100%)

| R² Value | Meaning |
|----------|---------|
| R² = 0.85 | 85% of the variation in weight is explained by height and age |
| R² = 0.10 | Only 10% is explained — model is a poor fit |
| R² = 1.00 | Perfect fit (rarely occurs in real data) |

**Why R² is important:**
1. **Model fit:** Tells us how well the regression model fits the data
2. **Explained variation:** Higher R² = more of the outcome is explained by the predictors
3. **Model comparison:** Can compare models — the model with higher R² (adjusted) generally fits better
4. **Clinical utility:** If R² is low, the model's predictions are unreliable and other factors should be considered

**Adjusted R²:** In multiple regression, use **Adjusted R²** (accounts for number of predictors) rather than R², because adding more variables always increases R² even if they aren't meaningful.

---

#### **Q5. (10 marks) Describe four non-parametric tests with their applications. How do non-parametric tests differ from parametric tests?**

---

### MODEL ANSWER — Q5

**Non-parametric tests** are statistical tests that do **not require** assumptions about the population distribution (such as normality). Also called **distribution-free tests**.

**When to use non-parametric tests:**
- Data is not normally distributed
- Small sample size (n < 30)
- Data is ordinal (ranked categories)
- Significant outliers are present
- Variance homogeneity assumption is violated

**A. Four Non-Parametric Tests with Applications:**

**1. Chi-Square (χ²) Test of Association**

- **Purpose:** Tests whether there is a significant **association between two categorical variables**
- **Formula:** χ² = Σ [(O − E)² / E]
  - O = Observed frequency, E = Expected frequency = (Row total × Column total) / Grand total
- **Degrees of freedom:** df = (r − 1)(c − 1) where r = rows, c = columns
- **Application:** Testing association between Prakriti type (Vata/Pitta/Kapha) and susceptibility to diabetes (Yes/No)
- **Condition:** Expected frequency in each cell should be ≥ 5; otherwise use Fisher's Exact test

**2. Mann-Whitney U Test**

- **Purpose:** Compares **two independent groups** (non-parametric alternative to independent t-test)
- **Procedure:** Combine all data → Rank from lowest to highest → Calculate sum of ranks for each group → Compute U = n₁n₂ + [n₁(n₁+1)/2] − R₁
- **Application:** Comparing pain improvement scores (ordinal: 1–10 scale) between two different Panchakarma protocols when data is not normally distributed
- **Parametric equivalent:** Independent samples t-test

**3. Wilcoxon Signed-Rank Test**

- **Purpose:** Compares **two related/paired** measurements (non-parametric alternative to paired t-test)
- **Procedure:** Calculate differences → Remove zeros → Rank absolute values → Assign original signs → Compare T+ and T−
- **Application:** Comparing Agni (digestive fire) assessment scores before and after Deepana treatment in the same patients, when data is skewed
- **Parametric equivalent:** Paired t-test

**4. Kruskal-Wallis Test**

- **Purpose:** Compares **3 or more independent groups** (non-parametric alternative to one-way ANOVA)
- **Test statistic:** H = [12/N(N+1)] × Σ(Rᵢ²/nᵢ) − 3(N+1); approximately follows χ² distribution
- **Post-hoc test:** Dunn's test for pairwise comparisons (if H is significant)
- **Application:** Comparing effectiveness of three different Ayurvedic formulations (Ashwagandha, Brahmi, Shankhapushpi) on cognitive scores when data is ordinal or non-normal
- **Parametric equivalent:** One-way ANOVA

**B. Parametric vs Non-Parametric Tests — Key Differences:**

| Feature | Parametric Tests | Non-Parametric Tests |
|---------|-----------------|---------------------|
| **Assumptions** | Normal distribution, homogeneity of variance required | No distributional assumptions |
| **Data type** | Continuous (interval/ratio) only | Ordinal or continuous |
| **Central tendency** | Compares means | Compares medians or ranks |
| **Power** | Higher (more likely to detect true difference) | Lower (needs larger n for same power) |
| **Sample size** | Works well with any n if assumptions met | Preferred when n is small |
| **Outlier sensitivity** | Sensitive to outliers | Robust to outliers |
| **Examples** | t-test, ANOVA, Pearson's r | χ², Mann-Whitney, Wilcoxon, Kruskal-Wallis, Spearman's rs |

---

### SECTION C: SHORT ANSWER QUESTIONS (SAQ) — 8 × 5 = 40 Marks

---

#### **Q6. (5 marks) Differentiate between qualitative and quantitative data. What are variables? Explain discrete vs continuous variables with examples.**

---

### MODEL ANSWER — Q6

**A. Qualitative vs Quantitative Data:**

| Feature | Qualitative Data | Quantitative Data |
|---------|-----------------|-------------------|
| **Other name** | Categorical data | Numerical data |
| **Definition** | Describes qualities or categories | Can be measured as numbers |
| **Types** | Nominal (no order): Blood group, Gender | Discrete (whole numbers): No. of children |
|  | Ordinal (ordered): Pain mild/moderate/severe | Continuous (any value): Weight, BP |
| **Analysis** | Frequencies, chi-square test | Mean, SD, t-test, ANOVA |
| **Graphs** | Bar chart, Pie chart | Histogram, Box plot |

**B. What are Variables?**

A **variable** is any characteristic or attribute that can **vary** between individuals or over time. In research, we measure variables to test hypotheses.

| Variable Type | Role | Example |
|--------------|------|---------|
| Independent (predictor) | What we change/manipulate | Drug dosage |
| Dependent (outcome) | What we measure as the effect | Blood pressure change |
| Confounding | Hidden third variable that distorts results | Age, diet |

**C. Discrete vs Continuous Variables:**

| Feature | Discrete | Continuous |
|---------|----------|------------|
| **Values** | Whole numbers only (countable) | Any value including decimals (measurable) |
| **Gaps between values** | Yes — cannot have "in between" values | No — infinite values possible between any two points |
| **Examples** | Number of teeth, number of pregnancies, pulse rate (counted), number of hospital visits | Height (cm), weight (kg), serum creatinine, blood glucose level |
| **Measurement** | Counting | Measuring |

---

#### **Q7. (5 marks) Explain the standard normal distribution. A patient's serum cholesterol is 231.5 mg/dL. Population mean = 200 mg/dL, SD = 15 mg/dL. Calculate the z-score and interpret.**

---

### MODEL ANSWER — Q7

**Standard Normal Distribution:**

A standard normal distribution is a special case of the normal (bell-shaped) distribution where the **Mean (μ) = 0** and **Standard Deviation (σ) = 1**. Any normally distributed variable can be converted to the standard normal using the **z-transformation**.

![Normal Distribution Bell Curve](images/normal_distribution_bell_curve.png)

**Properties of Normal Distribution:**
1. Bell-shaped, symmetric about the mean
2. Mean = Median = Mode (all at the center)
3. Total area under the curve = 1 (100%)
4. **68-95-99.7 Rule:**
   - 68.27% of data falls within ±1 SD of mean
   - 95.45% falls within ±2 SD
   - 99.73% falls within ±3 SD

**Z-score Calculation:**

**Given:** X = 231.5 mg/dL, μ = 200 mg/dL, σ = 15 mg/dL

Formula: **Z = (X − μ) / σ**

Z = (231.5 − 200) / 15 = 31.5 / 15 = **+2.1**

**Interpretation:**
- The patient's cholesterol is **2.1 standard deviations above** the population mean
- From the standard normal (Z) table: P(Z < 2.1) = 0.9821
- This means **98.21%** of the population has lower cholesterol than this patient
- Only **1.79%** of the population has higher cholesterol
- The patient falls **outside the 95% range** (since Z > 1.96), indicating a significantly elevated cholesterol level
- **Clinical action:** This value is abnormally high and warrants further evaluation and possibly lipid-lowering therapy

---

#### **Q8. (5 marks) Calculate the 95% Confidence Interval for mean systolic blood pressure if n = 50, sample mean = 130 mmHg, SD = 15 mmHg. Interpret the result.**

---

### MODEL ANSWER — Q8

**Given:** n = 50, X̄ = 130 mmHg, SD = 15 mmHg, Confidence level = 95%

**Step 1: Calculate Standard Error (SE)**

Formula: SE = SD / √n

SE = 15 / √50 = 15 / 7.071 = **2.121 mmHg**

**Step 2: Determine Z-value**

For 95% CI (two-tailed): Z = **1.96**

(Note: Since n = 50 > 30, we use the Z-distribution. For n < 30, we would use the t-distribution.)

**Step 3: Calculate the 95% CI**

Formula: 95% CI = X̄ ± Z × SE

Lower limit = 130 − (1.96 × 2.121) = 130 − 4.157 = **125.84 mmHg**

Upper limit = 130 + (1.96 × 2.121) = 130 + 4.157 = **134.16 mmHg**

**95% CI = (125.84 mmHg, 134.16 mmHg)**

**Step 4: Interpretation**
- We are **95% confident** that the true population mean systolic blood pressure lies between **125.84 and 134.16 mmHg**
- If this study were repeated 100 times, approximately 95 of those confidence intervals would contain the true population mean
- A narrower CI indicates a more precise estimate — this can be achieved by increasing sample size
- **Clinical interpretation:** The CI falls in the pre-hypertension range (120–139 mmHg), suggesting this population may benefit from preventive interventions

---

#### **Q9. (5 marks) What is a p-value? Explain the difference between statistical significance and clinical significance with examples.**

---

### MODEL ANSWER — Q9

**P-value Definition:**

The p-value is the **probability of obtaining the observed result (or one more extreme) purely by chance**, assuming the null hypothesis (H₀) is true.

- p < 0.05 → Result is **statistically significant** → Reject H₀
- p ≥ 0.05 → Result is **not statistically significant** → Fail to reject H₀
- p-value is NOT the probability that H₀ is true
- A smaller p-value indicates stronger evidence against H₀

| p-value | Level of Evidence |
|---------|-------------------|
| < 0.001 | Very strong evidence against H₀ |
| 0.001–0.01 | Strong evidence |
| 0.01–0.05 | Moderate evidence |
| > 0.05 | Insufficient evidence to reject H₀ |

**Statistical Significance vs Clinical Significance:**

| Aspect | Statistical Significance | Clinical Significance |
|--------|------------------------|-----------------------|
| **Meaning** | The result is unlikely due to chance alone | The result is meaningful in clinical practice |
| **Determined by** | p-value (compared to α) | Effect size, clinical context, patient benefit |
| **Depends on** | Sample size, variability, α level | Magnitude of effect, cost-benefit |

**Examples illustrating the difference:**

**Example 1: Statistically significant but NOT clinically significant**

A study with 50,000 patients finds that Drug X reduces HbA1c by 0.05% compared to placebo (p = 0.001).
- **Statistically significant?** Yes (p < 0.05, due to very large sample size)
- **Clinically significant?** No — a 0.05% reduction in HbA1c has no meaningful benefit for the patient

**Example 2: Clinically significant but NOT statistically significant**

A pilot study with 20 patients finds that an Ayurvedic formulation reduces pain scores by 4 points on a 10-point scale (p = 0.07).
- **Statistically significant?** No (p > 0.05, likely due to small sample)
- **Clinically significant?** Yes — a 4-point reduction in pain is highly meaningful for patients

**Conclusion:** Both forms of significance should be evaluated together. The ideal result is one that is **both statistically and clinically significant**. Relying solely on p-values can be misleading, especially with very large or very small sample sizes.

---

#### **Q10. (5 marks) A researcher claims that the mean cholesterol level of a community is 180 mg/dL. A random sample of 8 individuals gives: 190, 175, 180, 178, 185, 172, 176, 183. Perform a one-sample t-test at α = 0.01. (Critical t at df = 7, α = 0.01, two-tailed = 2.998)**

---

### MODEL ANSWER — Q10

**Given:**
- H₀: μ = 180 mg/dL (population mean is 180)
- H₁: μ ≠ 180 mg/dL (two-tailed test)
- Sample: 190, 175, 180, 178, 185, 172, 176, 183
- n = 8, α = 0.01, Critical t (df=7) = 2.998

**Step 1: Calculate sample mean (X̄)**

ΣX = 190 + 175 + 180 + 178 + 185 + 172 + 176 + 183 = **1439**

X̄ = 1439 / 8 = **179.875 mg/dL**

**Step 2: Calculate sample SD**

| X | X − X̄ | (X − X̄)² |
|---|--------|-----------|
| 190 | 10.125 | 102.516 |
| 175 | −4.875 | 23.766 |
| 180 | 0.125 | 0.016 |
| 178 | −1.875 | 3.516 |
| 185 | 5.125 | 26.266 |
| 172 | −7.875 | 62.016 |
| 176 | −3.875 | 15.016 |
| 183 | 3.125 | 9.766 |
| **Total** | | **Σ = 242.878** |

Variance = 242.878 / 7 = **34.697**

SD = √34.697 = **5.89 mg/dL**

**Step 3: Calculate t-statistic**

Formula: t = (X̄ − μ₀) / (SD / √n)

t = (179.875 − 180) / (5.89 / √8) = (−0.125) / (5.89 / 2.828) = −0.125 / 2.083

**t = −0.06**

**Step 4: Decision**

|t calculated| = **0.06** < t critical = **2.998**

Since |t| < t critical → **Fail to reject H₀**

**Conclusion:** At α = 0.01, there is **no statistically significant evidence** to conclude that the mean cholesterol level of this community differs from 180 mg/dL. The sample mean (179.875) is essentially equal to the hypothesized mean.

---

#### **Q11. (5 marks) Explain the Kruskal-Wallis test. When is it used? State its assumptions, advantages, and post-hoc test.**

---

### MODEL ANSWER — Q11

**Kruskal-Wallis Test:**

A **non-parametric test** used to compare the distributions (medians/mean ranks) of **three or more independent groups**. It is the non-parametric alternative to **one-way ANOVA**.

**When to use:**
- Comparing 3+ independent groups
- Data is ordinal OR continuous but not normally distributed
- Sample sizes are small
- Outliers are present that would affect ANOVA

**Test Procedure:**
1. Combine all observations from all groups
2. Rank all values from 1 to N (lowest to highest)
3. Sum the ranks for each group (R₁, R₂, R₃...)
4. Calculate: H = [12 / N(N+1)] × Σ(Rᵢ² / nᵢ) − 3(N+1)
5. Compare H with χ² critical value (df = k − 1, where k = number of groups)

**Hypotheses:**
- H₀: The distributions of all groups are equal (no difference in medians)
- H₁: At least one group distribution differs

**Assumptions:**
1. The dependent variable is ordinal or continuous
2. The independent variable consists of 3 or more **independent** (unrelated) groups
3. Observations are independent of each other
4. The distributions in all groups should have similar shapes (for median comparison)

**Advantages:**
- No assumption of normality required
- Can handle ordinal data
- Robust to outliers
- Simple to compute manually for small datasets

**Post-hoc test:**
If H is significant (p < 0.05), use **Dunn's test** for pairwise comparisons between groups to identify which specific groups differ.

**Example:** Testing whether three Ayurvedic therapies (Vamana, Virechana, Basti) differ in symptom relief scores (rated as mild/moderate/good/excellent → ordinal data) across three independent patient groups.

---

#### **Q12. (5 marks) Calculate Pearson's correlation coefficient for the following data. Interpret the result.**

**Height (cm):** 150, 160, 170, 180, 190
**Weight (kg):** 50, 55, 60, 65, 70

---

### MODEL ANSWER — Q12

**Given:** n = 5

| X (Height) | Y (Weight) | XY | X² | Y² |
|-----------|-----------|------|------|------|
| 150 | 50 | 7,500 | 22,500 | 2,500 |
| 160 | 55 | 8,800 | 25,600 | 3,025 |
| 170 | 60 | 10,200 | 28,900 | 3,600 |
| 180 | 65 | 11,700 | 32,400 | 4,225 |
| 190 | 70 | 13,300 | 36,100 | 4,900 |
| **ΣX = 850** | **ΣY = 300** | **ΣXY = 51,500** | **ΣX² = 145,500** | **ΣY² = 18,250** |

**Formula:** r = [nΣXY − ΣXΣY] / √{[nΣX² − (ΣX)²] × [nΣY² − (ΣY)²]}

**Numerator:**
nΣXY − ΣXΣY = (5 × 51,500) − (850 × 300) = 257,500 − 255,000 = **2,500**

**Denominator:**
nΣX² − (ΣX)² = (5 × 145,500) − (850²) = 727,500 − 722,500 = **5,000**
nΣY² − (ΣY)² = (5 × 18,250) − (300²) = 91,250 − 90,000 = **1,250**
√(5,000 × 1,250) = √6,250,000 = **2,500**

**r = 2,500 / 2,500 = +1.0**

**Interpretation:**

- r = **+1.0** indicates a **perfect positive linear correlation** between height and weight
- As height increases, weight increases in a perfectly proportional manner
- Correlation strength: |r| > 0.75 = strong; 0.50–0.75 = moderate; 0.25–0.50 = weak; < 0.25 = negligible
- **Important caveat:** Correlation does NOT prove causation. Other factors (diet, genetics) also influence weight.

![Scatter Plot Types](images/scatter_plot_types.png)

---

#### **Q13. (5 marks) Calculate the Odds Ratio from the following data and interpret. In a case-control study: 60 of 100 cases were exposed to the risk factor, and 30 of 100 controls were exposed.**

---

### MODEL ANSWER — Q13

**Step 1: Construct the 2×2 table**

|  | Cases (Disease +) | Controls (Disease −) | Total |
|--|-------------------|---------------------|-------|
| **Exposed** | a = 60 | b = 30 | 90 |
| **Not Exposed** | c = 40 | d = 70 | 110 |
| **Total** | 100 | 100 | 200 |

**Step 2: Calculate Odds Ratio (OR)**

Formula: **OR = (a × d) / (b × c)**

OR = (60 × 70) / (30 × 40)

OR = 4,200 / 1,200

**OR = 3.5**

**Step 3: Calculate 95% CI for OR**

ln(OR) = ln(3.5) = 1.2528

SE[ln(OR)] = √(1/a + 1/b + 1/c + 1/d) = √(1/60 + 1/30 + 1/40 + 1/70)

= √(0.0167 + 0.0333 + 0.025 + 0.0143) = √0.0893 = **0.2988**

95% CI for ln(OR) = 1.2528 ± 1.96 × 0.2988 = (0.6672, 1.8384)

95% CI for OR = (e^0.6672, e^1.8384) = **(1.95, 6.28)**

**Step 4: Interpretation**

- **OR = 3.5** means that those **exposed** to the risk factor have **3.5 times higher odds** of having the disease compared to those not exposed
- Since **OR > 1**, the exposure is a **risk factor** for the disease
- The **95% CI is (1.95, 6.28)** — since it does not include 1, the association is **statistically significant**
- **OR interpretation guide:** OR = 1 → no association; OR > 1 → risk factor; OR < 1 → protective factor

---
---

## SAMPLE PAPER 2 — BIOSTATISTICS (Practice Paper with New Questions)

**Subject:** Biostatistics | **Code:** AYPG-BS | **Time:** 3 Hours | **Max Marks:** 100
**Instructions:** All questions are compulsory.

**Blueprint Compliance Map:**

| Q# | Topic | Source Module | Syllabus Pool |
|----|-------|-------------|---------------|
| Q1 (ABQ) | Independent t-test (Triphala vs Placebo) | M3.U2 | ABQ pool (M3.U2) ✅ |
| Q2 (LAQ) | Hypothesis testing + Type I/II errors + Power | M3.U1 | LAQ-1/4 pool (M3.U1) ✅ |
| Q3 (LAQ) | Vital statistics (CBR, IMR, NMR, MMR) | M5.U1 | LAQ-4 pool (M5.U1) ✅ |
| Q4 (LAQ) | Chi-square test numerical | M4.U1 | SAQ-5 pool (extended) |
| Q5 (LAQ) | Spearman's correlation numerical | M6.U1 | SAQ-7 pool (extended) |
| Q6 (SAQ) | Population, Sample, Sampling error | M2.U2 | SAQ-1 pool ✅ |
| Q7 (SAQ) | Binomial distribution | M2.U1 | SAQ-2 pool ✅ |
| Q8 (SAQ) | Sample size calculation | M2.U2 | SAQ-2 pool ✅ |
| Q9 (SAQ) | Paired t-test numerical | M3.U2 | SAQ-4 pool ✅ |
| Q10 (SAQ) | ANOVA + post-hoc tests | M3.U2 | SAQ-8 pool ✅ |
| Q11 (SAQ) | Sensitivity, Specificity, PPV | M5.U1 | SAQ-6 pool ✅ |
| Q12 (SAQ) | Logistic regression | M6.U1 | SAQ-7 pool ✅ |
| Q13 (SAQ) | Poisson distribution | M2.U1 | SAQ-2 pool ✅ |

> **Note:** Paper 2 covers different question pools than Paper 1, together giving comprehensive coverage of ALL syllabus modules.

---

### SECTION A: APPLICATION BASED QUESTION (ABQ) — 20 Marks

---

#### **Q1. A researcher conducted a study to evaluate the effectiveness of an Ayurvedic formulation (Triphala) on reducing fasting blood sugar (FBS) in Type 2 diabetic patients. 24 patients were randomly divided into two groups of 12 each. Group A received Triphala and Group B received placebo for 3 months.**

**Results:**
- Group A (Triphala): Mean FBS reduction = 18 mg/dL, SD = 6 mg/dL, n = 12
- Group B (Placebo): Mean FBS reduction = 8 mg/dL, SD = 5 mg/dL, n = 12
- Critical t-value at α = 0.05 (two-tailed), df = 22, is 2.074

**Answer the following:**
**(a)** State the null and alternative hypotheses. (2 marks)
**(b)** Which statistical test should be used? Justify. (2 marks)
**(c)** Calculate the test statistic using pooled variance. Show all steps. (10 marks)
**(d)** Interpret the result and state your conclusion. (3 marks)
**(e)** If the data were not normally distributed, which alternative test would you use? (3 marks)

---

### MODEL ANSWER — Q1

**(a) Hypotheses (2 marks):**

- **H₀ (Null Hypothesis):** μ_A = μ_B — There is no significant difference in mean FBS reduction between the Triphala group and the Placebo group.
- **H₁ (Alternative Hypothesis):** μ_A ≠ μ_B — There is a significant difference in mean FBS reduction between the Triphala group and the Placebo group. (Two-tailed)

---

**(b) Appropriate test (2 marks):**

**Independent samples t-test (Unpaired t-test)** with pooled variance.

**Justification:**
- Two **independent** groups (different patients in each group)
- Outcome variable (FBS reduction in mg/dL) is **continuous** on a ratio scale
- Comparing **two means**
- Sample size is small (n = 12 each), but we assume normality of data
- Variances appear similar (SD = 6 and 5), supporting the use of pooled variance

---

**(c) Calculation of test statistic (10 marks):**

**Given:**
- Group A: X̄₁ = 18, SD₁ = 6, n₁ = 12
- Group B: X̄₂ = 8, SD₂ = 5, n₂ = 12
- α = 0.05, df = 22, t_critical = 2.074

**Step 1: Calculate Pooled Variance (Sp²)**

Formula: Sp² = [(n₁ − 1) × SD₁² + (n₂ − 1) × SD₂²] / (n₁ + n₂ − 2)

Sp² = [(12 − 1) × 6² + (12 − 1) × 5²] / (12 + 12 − 2)

Sp² = [(11 × 36) + (11 × 25)] / 22

Sp² = [396 + 275] / 22

Sp² = 671 / 22

**Sp² = 30.5**

**Step 2: Calculate Pooled Standard Deviation**

Sp = √30.5 = **5.523**

**Step 3: Calculate Standard Error (SE)**

Formula: SE = Sp × √(1/n₁ + 1/n₂)

SE = 5.523 × √(1/12 + 1/12)

SE = 5.523 × √(2/12)

SE = 5.523 × √(0.1667)

SE = 5.523 × 0.4083

**SE = 2.255**

**Step 4: Calculate t-statistic**

Formula: t = (X̄₁ − X̄₂) / SE

t = (18 − 8) / 2.255

t = 10 / 2.255

**t = 4.435**

**Step 5: Summary Table**

| Parameter | Value |
|-----------|-------|
| X̄₁ − X̄₂ | 10 mg/dL |
| Sp² | 30.5 |
| SE | 2.255 |
| t calculated | **4.435** |
| t critical (α=0.05, df=22) | **2.074** |
| df | 22 |

---

**(d) Interpretation (3 marks):**

Since **t calculated (4.435) > t critical (2.074)**, we **reject the null hypothesis** at the 5% level of significance.

**Conclusion:** There is a **statistically significant difference** in the mean fasting blood sugar reduction between the Triphala group (18 mg/dL) and the Placebo group (8 mg/dL), with p < 0.05. Triphala is significantly more effective than placebo in reducing fasting blood sugar in Type 2 diabetic patients.

**Clinical significance:** The Triphala group showed a 10 mg/dL greater reduction than placebo, which is clinically meaningful as it represents a substantial improvement in glycemic control.

---

**(e) Non-parametric alternative (3 marks):**

If the data were **not normally distributed**, the appropriate alternative would be the **Mann-Whitney U Test** (also called Wilcoxon Rank-Sum Test).

**Reasons for choosing Mann-Whitney U:**
- It is the non-parametric alternative to the independent samples t-test
- It compares **ranks** (medians) rather than means, so it does not require normality
- It works well with small sample sizes and ordinal data
- Procedure: Combine all data → Rank → Compare rank sums between groups
- It is robust to outliers

Other non-parametric alternatives:
- If the data were **paired** (same patients measured twice), we would use the **Wilcoxon Signed-Rank test** instead

---

### SECTION B: LONG ANSWER QUESTIONS (LAQ) — 4 × 10 = 40 Marks

---

#### **Q2. (10 marks) Explain the concept of hypothesis testing. Define Type I error, Type II error, and power of a test. Describe the steps of hypothesis testing with an example.**

---

### MODEL ANSWER — Q2

**Hypothesis Testing:**

Hypothesis testing is a **formal statistical procedure** used to decide whether the results of a study provide enough evidence to reject a claim about a population parameter. It is the foundation of inferential statistics.

![Hypothesis Testing Decision Flowchart](images/hypothesis_testing_flowchart.png)

**Key Terms:**

| Term | Symbol | Definition |
|------|--------|-----------|
| **Null Hypothesis** | H₀ | The "no effect/no difference" statement. Assumed true until evidence proves otherwise. |
| **Alternative Hypothesis** | H₁ or Hₐ | The research claim. Accepted when H₀ is rejected. |
| **Level of Significance** | α | Pre-set threshold for rejecting H₀ (usually 0.05 or 0.01) |
| **p-value** | p | Probability of getting the observed result (or more extreme) by chance if H₀ is true |

**Type I Error, Type II Error, and Power:**

|  | H₀ is TRUE (No real difference) | H₀ is FALSE (Real difference exists) |
|--|----------------------------------|---------------------------------------|
| **Reject H₀** | **Type I Error (α)** — False positive | **Correct decision** — True positive (Power = 1−β) |
| **Fail to reject H₀** | **Correct decision** — True negative | **Type II Error (β)** — False negative |

![Type I and Type II Errors](images/type1_type2_errors.png)

- **Type I Error (α):** Concluding there IS a difference when there is NONE (false alarm). Probability = α (usually 5%)
  - *Example:* Declaring a drug effective when it actually isn't → patients receive useless treatment
- **Type II Error (β):** Concluding there is NO difference when there actually IS one (missed finding). Probability = β (usually 20%)
  - *Example:* Declaring a truly effective drug as ineffective → patients miss beneficial treatment
- **Power (1 − β):** The probability of correctly detecting a true effect. Typically set at 0.80 (80%)
  - Power increases with: larger sample size, larger effect size, higher α, lower variability

**Steps of Hypothesis Testing (with example):**

**Research question:** Does Ashwagandha reduce anxiety scores compared to baseline?

**Step 1: State the hypotheses**
- H₀: μ = 50 (mean anxiety score after treatment = baseline of 50)
- H₁: μ ≠ 50 (mean anxiety score after treatment ≠ 50) — two-tailed

**Step 2: Choose significance level**
- α = 0.05

**Step 3: Select the appropriate test**
- One-sample t-test (comparing sample mean to known value, small sample)

**Step 4: Collect data and calculate test statistic**
- Sample: n = 25, X̄ = 44, SD = 10
- t = (44 − 50) / (10/√25) = −6 / 2 = **−3.0**

**Step 5: Find critical value and/or p-value**
- df = 24, critical t (α=0.05, two-tailed) = ±2.064
- |t| = 3.0 > 2.064

**Step 6: Make a decision**
- Since |t calculated| > t critical → **Reject H₀**

**Step 7: State the conclusion**
- There is statistically significant evidence (t = −3.0, df = 24, p < 0.05) that Ashwagandha significantly reduces anxiety scores below the baseline of 50.

---

#### **Q3. (10 marks) Define the following vital statistics indicators and calculate them from the given data: Crude Birth Rate, Infant Mortality Rate, Neonatal Mortality Rate, and Maternal Mortality Ratio.**

**Data for a district (Year 2024):**
- Mid-year population: 500,000
- Total live births: 12,000
- Total deaths: 3,500
- Infant deaths (< 1 year): 180
- Neonatal deaths (< 28 days): 108
- Maternal deaths: 18

---

### MODEL ANSWER — Q3

**Definitions and Calculations:**

**1. Crude Birth Rate (CBR):**

**Definition:** Number of live births per 1000 population per year.

Formula: CBR = (Total live births / Mid-year population) × 1000

CBR = (12,000 / 500,000) × 1000 = **24.0 per 1000 population**

**Interpretation:** There were 24 live births for every 1000 people in the district during 2024. India's CBR ≈ 19.5 (2022); this district has a higher birth rate.

---

**2. Infant Mortality Rate (IMR):**

**Definition:** Number of deaths of infants under 1 year of age per 1000 live births in the same year. It is the **single most sensitive indicator** of the health status of a community.

Formula: IMR = (Deaths of infants < 1 year / Total live births) × 1000

IMR = (180 / 12,000) × 1000 = **15.0 per 1000 live births**

**Interpretation:** For every 1000 babies born alive, 15 died before their first birthday. India's national IMR ≈ 28 (2022); this district performs well.

**Components of IMR:**
- Neonatal mortality (< 28 days) + Post-neonatal mortality (28 days to <1 year) = IMR

---

**3. Neonatal Mortality Rate (NMR):**

**Definition:** Number of deaths of newborns within the first 28 days of life per 1000 live births.

Formula: NMR = (Deaths of neonates < 28 days / Total live births) × 1000

NMR = (108 / 12,000) × 1000 = **9.0 per 1000 live births**

**Interpretation:** For every 1000 live births, 9 newborns died within 28 days. NMR contributes the majority of IMR (9 out of 15 = 60%), indicating the need for better perinatal and neonatal care.

**Post-neonatal mortality rate** = IMR − NMR = 15 − 9 = **6 per 1000 live births**

---

**4. Maternal Mortality Ratio (MMR):**

**Definition:** Number of maternal deaths (due to pregnancy-related causes) per 100,000 live births.

Formula: MMR = (Maternal deaths / Total live births) × 100,000

MMR = (18 / 12,000) × 100,000 = **150 per 100,000 live births**

**Interpretation:** For every 100,000 live births, 150 mothers died from pregnancy-related complications. India's MMR ≈ 97 (2022); this district needs improvement in maternal healthcare.

![Vital Statistics Rates](images/vital_statistics_rates.png)

**Summary Table:**

| Indicator | Formula | Calculated Value | National Reference |
|-----------|---------|-----------------|-------------------|
| CBR | Live births / Mid-year pop × 1000 | 24.0/1000 | ~19.5/1000 |
| IMR | Infant deaths / Live births × 1000 | 15.0/1000 | ~28/1000 |
| NMR | Neonatal deaths / Live births × 1000 | 9.0/1000 | ~20/1000 |
| MMR | Maternal deaths / Live births × 100,000 | 150/100,000 | ~97/100,000 |

---

#### **Q4. (10 marks) Explain the Chi-square test of association. Calculate χ² for the following data and interpret.**

**Data:** A study examined the association between Prakriti type and hypertension.

|  | Hypertensive | Normotensive | Total |
|--|-------------|-------------|-------|
| **Vata** | 30 | 50 | 80 |
| **Pitta** | 45 | 35 | 80 |
| **Kapha** | 25 | 15 | 40 |
| **Total** | 100 | 100 | 200 |

**(Critical χ² at df = 2, α = 0.05 is 5.991)**

---

### MODEL ANSWER — Q4

**Chi-Square (χ²) Test of Association:**

The Chi-square test of association (also called test of independence) is used to determine whether there is a **significant association between two categorical variables**. It compares **observed frequencies** with **expected frequencies** (what we would expect if there were no association).

**Hypotheses:**
- H₀: There is no association between Prakriti type and hypertension status (the variables are independent)
- H₁: There is a significant association between Prakriti type and hypertension status

**Step 1: Calculate Expected Frequencies (E)**

Formula: E = (Row Total × Column Total) / Grand Total

| Cell | Calculation | Expected (E) |
|------|-------------|-------------|
| Vata-Hypertensive | (80 × 100) / 200 | **40** |
| Vata-Normotensive | (80 × 100) / 200 | **40** |
| Pitta-Hypertensive | (80 × 100) / 200 | **40** |
| Pitta-Normotensive | (80 × 100) / 200 | **40** |
| Kapha-Hypertensive | (40 × 100) / 200 | **20** |
| Kapha-Normotensive | (40 × 100) / 200 | **20** |

**Step 2: Calculate χ² statistic**

Formula: **χ² = Σ [(O − E)² / E]**

| Cell | O | E | O − E | (O − E)² | (O − E)²/E |
|------|---|---|-------|----------|-------------|
| Vata-Hypertensive | 30 | 40 | −10 | 100 | 2.500 |
| Vata-Normotensive | 50 | 40 | +10 | 100 | 2.500 |
| Pitta-Hypertensive | 45 | 40 | +5 | 25 | 0.625 |
| Pitta-Normotensive | 35 | 40 | −5 | 25 | 0.625 |
| Kapha-Hypertensive | 25 | 20 | +5 | 25 | 1.250 |
| Kapha-Normotensive | 15 | 20 | −5 | 25 | 1.250 |
| | | | | | **Σ = 8.750** |

**χ² = 8.750**

**Step 3: Determine degrees of freedom**

df = (r − 1)(c − 1) = (3 − 1)(2 − 1) = 2 × 1 = **2**

**Step 4: Decision**

χ² calculated = **8.750** > χ² critical (df=2, α=0.05) = **5.991**

Since χ² calculated > χ² critical → **Reject H₀**

**Step 5: Conclusion and Interpretation**

There is a **statistically significant association** between Prakriti type and hypertension status (χ² = 8.750, df = 2, p < 0.05).

**Observations from the data:**
- **Vata** Prakriti: Lower than expected proportion of hypertension (30/80 = 37.5% vs expected 50%)
- **Pitta** Prakriti: Higher than expected proportion of hypertension (45/80 = 56.25% vs expected 50%)
- **Kapha** Prakriti: Higher than expected proportion of hypertension (25/40 = 62.5% vs expected 50%)

This suggests Pitta and Kapha Prakriti types may have a higher susceptibility to hypertension, which aligns with classical Ayurvedic understanding.

**Conditions for χ² test:**
- All expected frequencies should be ≥ 5 (satisfied here — minimum E = 20)
- If any E < 5, use Fisher's Exact test (for 2×2 table) or combine categories
- Data must be in the form of frequencies (counts), not percentages

---

#### **Q5. (10 marks) What is correlation? Differentiate between Pearson's and Spearman's correlation. Calculate Spearman's rank correlation coefficient for the following data on knowledge scores and practice scores of 6 Ayurvedic practitioners.**

| Practitioner | Knowledge Score | Practice Score |
|-------------|----------------|---------------|
| A | 85 | 78 |
| B | 92 | 89 |
| C | 78 | 72 |
| D | 95 | 92 |
| E | 70 | 68 |
| F | 88 | 82 |

---

### MODEL ANSWER — Q5

**Correlation:**

Correlation measures the **strength and direction of the linear relationship** between two variables. It is quantified by the correlation coefficient (r or rs), which ranges from **−1 to +1**.

| r value | Interpretation |
|---------|---------------|
| +1 | Perfect positive correlation |
| 0 | No correlation |
| −1 | Perfect negative correlation |
| 0.75–1.0 | Strong |
| 0.50–0.75 | Moderate |
| 0.25–0.50 | Weak |
| 0–0.25 | Negligible |

**Pearson's vs Spearman's Correlation:**

| Feature | Pearson's r | Spearman's rs |
|---------|------------|---------------|
| **Type** | Parametric | Non-parametric |
| **Data** | Continuous, normally distributed | Ordinal, or non-normal continuous |
| **Measures** | Linear relationship between actual values | Monotonic relationship between ranks |
| **Sensitive to outliers?** | Yes | No (uses ranks) |
| **Formula** | Complex (uses actual values) | rs = 1 − [6Σd² / n(n²−1)] |
| **When to use** | Both variables continuous and normal | Ordinal data, small n, non-normal data |

**Spearman's Rank Correlation Calculation:**

**Step 1: Assign ranks to each variable**

| Practitioner | Knowledge (X) | Rank X | Practice (Y) | Rank Y | d = Rank X − Rank Y | d² |
|-------------|--------------|--------|-------------|--------|---------------------|-----|
| A | 85 | 4 | 78 | 4 | 0 | 0 |
| B | 92 | 2 | 89 | 2 | 0 | 0 |
| C | 78 | 5 | 72 | 5 | 0 | 0 |
| D | 95 | 1 | 92 | 1 | 0 | 0 |
| E | 70 | 6 | 68 | 6 | 0 | 0 |
| F | 88 | 3 | 82 | 3 | 0 | 0 |
| | | | | | **Σd²** | **0** |

(Ranking: Highest value = Rank 1)

**Step 2: Apply the formula**

Formula: **rs = 1 − [6Σd² / n(n² − 1)]**

rs = 1 − [6 × 0 / 6 × (36 − 1)]

rs = 1 − [0 / 210]

rs = 1 − 0

**rs = +1.0**

**Interpretation:**
- rs = **+1.0** indicates a **perfect positive monotonic correlation** between knowledge scores and practice scores
- Every practitioner who scored higher on knowledge also scored proportionally higher on practice — the rank ordering is identical
- This suggests a very strong relationship: **better knowledge is associated with better clinical practice**
- **Clinical relevance:** This finding supports the importance of theoretical education in improving clinical practice among Ayurvedic practitioners

---

### SECTION C: SHORT ANSWER QUESTIONS (SAQ) — 8 × 5 = 40 Marks

---

#### **Q6. (5 marks) Define the following: (a) Population and Sample, (b) Parameter and Statistic, (c) Sampling error. Why is sampling necessary?**

---

### MODEL ANSWER — Q6

**(a) Population and Sample:**

| Term | Definition | Example |
|------|-----------|---------|
| **Population** | The **entire group** of individuals that the researcher wants to study and draw conclusions about | All diabetic patients in India |
| **Sample** | A **subset** of the population that is actually studied | 200 diabetic patients selected from a hospital |

**(b) Parameter and Statistic:**

| Term | Definition | Notation | Example |
|------|-----------|----------|---------|
| **Parameter** | A numerical measure describing a **population** (fixed, usually unknown) | μ (mean), σ (SD) | True average BP of all Indians |
| **Statistic** | A numerical measure describing a **sample** (varies from sample to sample) | X̄ (mean), s (SD) | Average BP of 200 sampled patients |

**(c) Sampling Error:**

**Sampling error** is the **difference between the sample statistic and the true population parameter** that occurs purely because we studied a sample, not the entire population.

- Sampling error = X̄ − μ
- It is **not a mistake** — it is a natural consequence of sampling
- It **decreases** as sample size increases
- Standard Error (SE = SD/√n) quantifies the expected sampling error

**Why sampling is necessary:**
1. **Practical:** Studying the entire population is impossible (cost, time, logistics)
2. **Economic:** Sampling is cheaper and faster
3. **Feasibility:** Some tests are destructive (e.g., blood tests — cannot test everyone)
4. **Sufficient:** A well-chosen sample provides reliable estimates of population parameters
5. **Quality:** Smaller sample allows more careful data collection and quality control

---

#### **Q7. (5 marks) Explain the Binomial distribution. Under what conditions is it applicable? Give a clinical example.**

---

### MODEL ANSWER — Q7

**Binomial Distribution:**

The binomial distribution is a **discrete probability distribution** that describes the number of successes in a **fixed number of independent trials**, where each trial has only **two possible outcomes** (success or failure).

**Formula:** P(X = k) = ⁿCₖ × pᵏ × (1−p)ⁿ⁻ᵏ

Where:
- n = number of trials
- k = number of successes
- p = probability of success in each trial
- (1−p) = q = probability of failure
- ⁿCₖ = n! / [k!(n−k)!]

**Conditions for Binomial Distribution (must ALL be met):**
1. **Fixed number of trials** (n is predetermined)
2. **Two outcomes only** (success/failure, yes/no, cured/not cured)
3. **Constant probability** (p remains same for each trial)
4. **Independent trials** (outcome of one trial does not affect another)

**Mean and SD of Binomial Distribution:**
- Mean = n × p
- SD = √(n × p × q)

**Clinical Example:**

A drug cures a disease with probability p = 0.7. If 10 patients are treated, what is the probability that exactly 8 are cured?

Given: n = 10, k = 8, p = 0.7, q = 0.3

P(X = 8) = ¹⁰C₈ × (0.7)⁸ × (0.3)²

= 45 × 0.05765 × 0.09

= 45 × 0.005188

= **0.2335** or **23.35%**

Mean number cured = 10 × 0.7 = **7 patients**

**Other clinical applications:**
- Probability of male/female birth in n deliveries
- Number of patients showing adverse drug reaction out of n treated
- Success rate of a surgical procedure across n operations

---

#### **Q8. (5 marks) Calculate the sample size required for a study to estimate the mean serum cholesterol of a population. Given: SD = 30 mg/dL (from pilot study), Desired precision (d) = 5 mg/dL, Confidence level = 95%.**

---

### MODEL ANSWER — Q8

**Given:**
- σ (estimated SD) = 30 mg/dL
- d (margin of error / desired precision) = 5 mg/dL
- Confidence level = 95% → Z = 1.96

**Formula for sample size (estimating a mean):**

**n = (Z × σ / d)²**

Or equivalently: n = Z² × σ² / d²

**Step 1: Substitute values**

n = (1.96 × 30 / 5)²

n = (58.8 / 5)²

n = (11.76)²

**n = 138.30**

**Step 2: Round up**

Always round up to the next whole number: **n = 139 patients**

**Step 3: Adjust for non-response (practical consideration)**

If expected non-response rate is 10%:

Adjusted n = 139 / (1 − 0.10) = 139 / 0.90 = 154.4 ≈ **155 patients**

**Interpretation:**
- A minimum of **139 patients** (or 155 after adjusting for 10% non-response) are needed to estimate the mean serum cholesterol of the population with a margin of error of ±5 mg/dL at 95% confidence
- If we want more precision (smaller d), we need a larger n
- If population variability is higher (larger σ), we need a larger n

**Factors affecting sample size:**

| Factor | Effect on n |
|--------|-------------|
| Higher confidence (99% vs 95%) | n increases |
| Smaller margin of error (d) | n increases |
| Higher variability (σ) | n increases |
| Larger effect size | n decreases |

---

#### **Q9. (5 marks) What is the paired t-test? A group of 6 patients had their blood sugar measured before and after Ayurvedic treatment. Calculate the paired t-test and interpret.**

**Data:**

| Patient | Before | After | Difference (d) |
|---------|--------|-------|----------------|
| 1 | 140 | 125 | 15 |
| 2 | 155 | 142 | 13 |
| 3 | 130 | 120 | 10 |
| 4 | 148 | 130 | 18 |
| 5 | 160 | 150 | 10 |
| 6 | 135 | 128 | 7 |

**(Critical t at df = 5, α = 0.05, two-tailed = 2.571)**

---

### MODEL ANSWER — Q9

**Paired t-test:**
- Used to compare **two related measurements** on the **same subjects** (before vs after, left vs right)
- Non-parametric alternative: Wilcoxon Signed-Rank test

**Step 1: State hypotheses**
- H₀: μd = 0 (no difference in blood sugar before and after treatment)
- H₁: μd ≠ 0 (there is a significant difference)

**Step 2: Calculate mean difference (d̄)**

Differences (d): 15, 13, 10, 18, 10, 7

Σd = 15 + 13 + 10 + 18 + 10 + 7 = **73**

d̄ = 73 / 6 = **12.17 mg/dL**

**Step 3: Calculate SD of differences**

| d | d − d̄ | (d − d̄)² |
|---|--------|-----------|
| 15 | 2.83 | 8.01 |
| 13 | 0.83 | 0.69 |
| 10 | −2.17 | 4.71 |
| 18 | 5.83 | 33.99 |
| 10 | −2.17 | 4.71 |
| 7 | −5.17 | 26.73 |
| **Total** | | **Σ = 78.84** |

SD_d = √[78.84 / (6−1)] = √(78.84/5) = √15.768 = **3.971**

**Step 4: Calculate t-statistic**

Formula: t = d̄ / (SD_d / √n)

t = 12.17 / (3.971 / √6) = 12.17 / (3.971 / 2.449)

t = 12.17 / 1.621

**t = 7.509**

**Step 5: Decision**

| Value | Result |
|-------|--------|
| t calculated | **7.509** |
| t critical (df=5, α=0.05) | **2.571** |
| Decision | t_calc > t_crit → **Reject H₀** |

**Conclusion:** The Ayurvedic treatment produced a **statistically significant reduction** in blood sugar levels (mean reduction = 12.17 mg/dL, t = 7.509, df = 5, p < 0.05). The treatment is effective.

---

#### **Q10. (5 marks) What is ANOVA? When is it used? What are its assumptions? Name the post-hoc tests used after significant ANOVA.**

---

### MODEL ANSWER — Q10

**ANOVA (Analysis of Variance):**

ANOVA is a parametric test used to compare the **means of three or more independent groups** simultaneously. It tests whether at least one group mean is significantly different from the others.

**When to use ANOVA:**
- Comparing means of **3 or more independent groups**
- Outcome variable is **continuous** and **normally distributed**
- Example: Comparing the effect of 3 drugs (Drug A, Drug B, Placebo) on blood pressure reduction

**Why not use multiple t-tests?**
- Comparing 3 groups with separate t-tests (A vs B, B vs C, A vs C) inflates **Type I error**
- With 3 comparisons at α = 0.05: overall error rate = 1 − (0.95)³ = 14.3% (not 5%)
- ANOVA controls for this inflated error

**How ANOVA works:**
- Compares **between-group variance** (differences between group means) to **within-group variance** (variability within each group)
- **F-statistic = MSB / MSE** (Mean Square Between / Mean Square Error)
- If F > F critical → at least one group is different

**Assumptions of ANOVA:**
1. **Normality:** Data within each group should be normally distributed
2. **Homogeneity of variances:** Variances across groups should be equal (Levene's test)
3. **Independence:** Observations are independent of each other
4. **Continuous outcome:** Dependent variable is measured on an interval/ratio scale

**Post-hoc Tests (after significant ANOVA):**

ANOVA only tells us that groups differ — **not which groups differ**. Post-hoc tests perform pairwise comparisons:

| Post-hoc Test | When to Use |
|--------------|-------------|
| **Tukey's HSD** | Equal sample sizes, compare all pairs (most common) |
| **Bonferroni correction** | Conservative; adjusts α for multiple comparisons (α/k) |
| **Scheffé's test** | Most conservative; for unequal sample sizes |
| **LSD (Fisher's)** | Least conservative; only when ANOVA is significant |
| **Dunnett's test** | Compare all groups against a single control group |

---

#### **Q11. (5 marks) Define Sensitivity, Specificity, PPV, and NPV. Why can a highly sensitive test have a low PPV in a population with low disease prevalence?**

---

### MODEL ANSWER — Q11

**Definitions (from a 2×2 table):**

|  | Disease + | Disease − |
|--|-----------|-----------|
| **Test +** | True Positive (TP) | False Positive (FP) |
| **Test −** | False Negative (FN) | True Negative (TN) |

| Measure | Formula | What it Answers |
|---------|---------|-----------------|
| **Sensitivity** | TP / (TP + FN) | "If diseased, what's the chance of testing positive?" |
| **Specificity** | TN / (TN + FP) | "If healthy, what's the chance of testing negative?" |
| **PPV** | TP / (TP + FP) | "If test positive, what's the chance of truly having disease?" |
| **NPV** | TN / (TN + FN) | "If test negative, what's the chance of truly being healthy?" |

![Sensitivity Specificity 2×2 Table](images/sensitivity_specificity_2x2.png)

**Key points:**
- **Sensitivity and Specificity** are properties of the **test itself** — they do not change with prevalence
- **PPV and NPV** depend on **disease prevalence** in the population

**Why high sensitivity can give low PPV in low prevalence:**

In a population with **low disease prevalence** (e.g., 1%), most people are healthy. Even with a highly sensitive test:
- The few true positives (from the small number of diseased individuals) are **overwhelmed** by the large number of false positives (from the many healthy individuals)
- Result: PPV drops because FP >> TP

**Numerical illustration:**

Test: Sensitivity = 99%, Specificity = 95%
Population: 10,000 people, Prevalence = 1% (100 diseased, 9,900 healthy)

| | Disease + | Disease − | Total |
|--|-----------|-----------|-------|
| Test + | TP = 99 | FP = 495 | 594 |
| Test − | FN = 1 | TN = 9,405 | 9,406 |

PPV = 99 / 594 = **16.7%** — despite 99% sensitivity!

This means 83.3% of positive results are false alarms. This is why **screening tests in low-prevalence populations** produce many false positives, and confirmatory testing is always needed.

---

#### **Q12. (5 marks) What is logistic regression? How does it differ from linear regression? When is it used in medical research?**

---

### MODEL ANSWER — Q12

**Logistic Regression:**

Logistic regression is a **regression technique** used when the **dependent (outcome) variable is binary** (dichotomous) — i.e., it has only two categories (e.g., Yes/No, Disease/No Disease, Cured/Not Cured).

**Equation:** log(p / 1−p) = a + b₁X₁ + b₂X₂ + ...

Where p/(1−p) = **odds** of the outcome, and log(odds) = **logit**

**Linear vs Logistic Regression:**

| Feature | Linear Regression | Logistic Regression |
|---------|------------------|---------------------|
| **Outcome variable** | Continuous (e.g., BP in mmHg) | Binary (e.g., Diseased / Not diseased) |
| **Equation** | Y = a + bX | log(odds) = a + bX |
| **Output** | Predicted value of Y | Predicted probability and **Odds Ratio** |
| **Coefficients** | b = change in Y per unit change in X | e^b = Odds Ratio |
| **Assumptions** | Normality, linearity, homoscedasticity | No normality assumed; needs large n |
| **Example** | Predict BP from age and weight | Predict diabetes (Yes/No) from BMI and age |

**When to use in medical research:**
1. **Disease prediction:** Predicting probability of disease based on risk factors (e.g., probability of diabetes given BMI, family history, diet)
2. **Risk factor identification:** Identifying which factors are significant predictors (each coefficient gives an Odds Ratio)
3. **Case-control studies:** Estimating adjusted Odds Ratios after controlling for confounders
4. **Diagnostic models:** Developing clinical prediction rules (e.g., predicting stroke risk)

**Example in Ayurveda:**
- Outcome: Hypertension (Yes/No)
- Predictors: Prakriti type, BMI, Age, Salt intake
- Result: log(odds of hypertension) = −5.2 + 0.8(Kapha) + 0.12(BMI) + 0.05(Age) + 0.3(Salt)
- OR for Kapha Prakriti = e^0.8 = 2.23 → Kapha individuals have 2.23× higher odds of hypertension

---

#### **Q13. (5 marks) Explain the Poisson distribution. Under what conditions is it used? Give two clinical examples with calculations.**

---

### MODEL ANSWER — Q13

**Poisson Distribution:**

The Poisson distribution is a **discrete probability distribution** that describes the probability of a given number of **rare events** occurring in a **fixed interval** of time, area, or volume.

**Formula:** P(X = k) = (e^−λ × λᵏ) / k!

Where:
- λ (lambda) = average number of events per interval (both the mean and variance of the distribution)
- k = number of events we want to find the probability for
- e = 2.71828 (Euler's number)

**Conditions for Poisson Distribution:**
1. Events are **rare** (low probability of occurrence)
2. Events are **independent** (one event does not affect another)
3. Events occur in a **fixed interval** (time, space, volume)
4. The **average rate (λ) is constant**
5. Two events cannot occur at exactly the same instant

**Mean and Variance:** Mean = Variance = **λ** (this is a unique property of Poisson)

**Clinical Example 1:**

A hospital ICU records an average of 3 deaths per week (λ = 3). What is the probability of exactly 5 deaths in a given week?

P(X = 5) = (e^−3 × 3⁵) / 5!

= (0.04979 × 243) / 120

= 12.10 / 120

= **0.1008 or 10.08%**

**Clinical Example 2:**

On average, 2 adverse drug reactions (ADRs) are reported per month in a hospital pharmacy (λ = 2). What is the probability of zero ADRs in a month?

P(X = 0) = (e^−2 × 2⁰) / 0!

= (0.1353 × 1) / 1

= **0.1353 or 13.53%**

**Other applications in medicine:**
- Number of mutations per gene segment
- Number of hospital admissions per day for a rare condition
- Number of bacterial colonies per microscopic field
- Radioactive decay counts in a fixed time period

---

*End of Sample Paper 2*
