---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "simple"
tags: ["oc/ch20", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] **Simple** [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Simple Notes|◀ 19]] [[21 Simple Notes|21 ▶]]

# 20 · Sampling and data (simple)

> [!lede]
> Chapter 20 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 20})
```

> [!oneline] In one sentence
> Sample randomly to avoid bias, summarise with mean/median and SD/IQR, plot frequency density in histograms, and never read causation into correlation.

## What this chapter is about
Statistics starts with collecting data fairly and summarising it clearly. This chapter covers sampling methods, averages and spread, coding, diagrams and scatter graphs, and the large data set your exam board uses.

## The ideas in plain words
### 20.1 Populations and samples
A **population** is everyone you are interested in; a **sample** is the part you actually measure. Methods: simple random, systematic (every $k$th), stratified (in proportion to groups), quota, opportunity and cluster. Each has an advantage and a source of bias you should be able to name.

### 20.2 Measures of location and spread
Mean, median and mode measure the centre. Range, interquartile range and standard deviation measure spread. $\sigma^2 = \frac{\sum x^2}{n} - \bar x^2$. The median and IQR are not affected by outliers; the mean and standard deviation are.

### 20.3 Coding
If $y = \frac{x - a}{b}$, then $\bar y = \frac{\bar x - a}{b}$ and $\sigma_y = \frac{\sigma_x}{b}$. Adding or subtracting changes the mean but **not** the spread.

### 20.4 Diagrams and outliers
Histograms use **area** for frequency, so height is frequency density $= \frac{\text{frequency}}{\text{class width}}$. Box plots show the five-number summary. A common outlier rule: more than $1.5 \times \text{IQR}$ beyond a quartile.

### 20.5 Bivariate data
Scatter diagrams show correlation between two variables. Correlation does not mean causation. Use a regression line only to **interpolate** (within the data); extrapolation is unreliable.

## Worked example
> [!example] Data: $2, 4, 4, 5, 7, 8$. Find the mean and standard deviation.
> $\bar x = \frac{30}{6} = 5$. $\sum x^2 = 4 + 16 + 16 + 25 + 49 + 64 = 174$. $\sigma^2 = \frac{174}{6} - 25 = 4$, so $\sigma = 2$.

> [!example] Histogram: a class $10 \le x < 25$ has frequency $30$
> Frequency density $= \frac{30}{15} = 2$.

## How exams test it
- Describe a sampling method and give one advantage and one disadvantage.
- Coding questions: recover $\bar x$ and $\sigma_x$ from coded sums.
- Compare two distributions using one measure of location and one of spread, **in context**.
- Interpret a correlation or regression coefficient in words.

## Quick summary

### Sampling (20.1)
- [[20 Definitions#Stratified sampling|Stratified]] is proportional; [[20 Definitions#Opportunity sampling|opportunity]] is quick but biased.

### Summaries (20.2–20.3)
- [[20 Definitions#Variance|Variance]] from $S_{xx}$; coding scales SD by $\frac1b$.

### Diagrams (20.4–20.5)
- Histogram area ∝ frequency.
- Outliers: beyond $1.5\times$IQR or $2$SD.
- Interpolate within the data only.

### Common mistakes
- Plotting frequency (not density) on a histogram with unequal widths.
- Saying correlation proves cause.

### Links to related chapters
- [[21 Simple Notes|21 · Probability]]: the theory under the data.
- [[61 Simple Notes|61 · Linear models]]: regression properly.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 20})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
