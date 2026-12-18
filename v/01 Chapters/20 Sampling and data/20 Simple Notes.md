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
> Short notes for chapter 20: the key ideas in plain words, then the common mistakes.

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

## Sampling (20.1)
- [[20 Definitions#Stratified sampling|Stratified]] is proportional; [[20 Definitions#Opportunity sampling|opportunity]] is quick but biased.

## Summaries (20.2–20.3)
- [[20 Definitions#Variance|Variance]] from $S_{xx}$; coding scales SD by $\frac1b$.

## Diagrams (20.4–20.5)
- Histogram area ∝ frequency.
- Outliers: beyond $1.5\times$IQR or $2$SD.
- Interpolate within the data only.

## Common mistakes
- Plotting frequency (not density) on a histogram with unequal widths.
- Saying correlation proves cause.

## Links to related chapters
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
