---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 52
page: "eqns"
tags: ["oc/ch52", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] [[52 Simple Notes|Simple]] [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] **Eqns** [[51 Equations|◀ 51]] [[53 Equations|53 ▶]]

# 52 · Equations

> [!hero] Chapter 52: Joint distributions and limit theorems

> [!lede]
> Chapter 52: Joint distributions and limit theorems

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Covariance
$$ \mathrm{Cov}(X, Y) = E[XY] - E[X]E[Y] $$
where the moments exist.
Use to measure linear dependence.

### Variance of a sum
$$ \mathrm{Var}(aX + bY) = a^2\mathrm{Var}X + b^2\mathrm{Var}Y + 2ab\,\mathrm{Cov}(X, Y) $$
where $a, b$ are constants.
Use for portfolios and combinations.

### Central limit theorem
$$ \frac{\bar X_n - \mu}{\sigma/\sqrt n} \xrightarrow{d} N(0, 1) $$
where $X_i$ are i.i.d. with finite variance.
Use to approximate distributions of means and sums.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
