---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 20
page: "eqns"
tags: ["oc/ch20", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] **Eqns** [[19 Equations|◀ 19]] [[21 Equations|21 ▶]]

# 20 · Equations

> [!hero] Chapter 20: Sampling and data

> [!lede]
> Chapter 20: Sampling and data

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Mean and variance
$$ \bar x = \frac{\sum x}{n}, \qquad s^2 = \frac{1}{n - 1}\Big(\sum x^2 - \frac{(\sum x)^2}{n}\Big) $$
where $n$ is the sample size.
Use for summary statistics.

### Coding
$$ y = \frac{x - a}{b} \Rightarrow \bar y = \frac{\bar x - a}{b}, \quad s_y = \frac{s_x}{|b|} $$
where $a$, $b$ are constants.
Use to simplify calculations.

### Frequency density
$$ \text{frequency density} = \frac{\text{frequency}}{\text{class width}} $$
where classes may have unequal width.
Use for histogram bar heights.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
