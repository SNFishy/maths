---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 57
page: "eqns"
tags: ["oc/ch57", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> [[57 Source Notes|Source]] [[57 Simple Notes|Simple]] [[57 Derivations|Proofs]] [[57 Flashcards|Flashcards]] [[57 Practice Questions|Questions]] [[57 Exam Paper|Paper]] [[57 Definitions|Defs]] **Eqns** [[56 Equations|◀ 56]] [[58 Equations|58 ▶]]

# 57 · Equations

> [!hero] Chapter 57: Measure and integration

> [!lede]
> Chapter 57: Measure and integration

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Integral of a simple function
$$ \int\sum_{i=1}^na_i\mathbb 1_{A_i}\,d\mu = \sum_{i=1}^na_i\mu(A_i) $$
where the $A_i$ are measurable.
Use as the building block of the integral.

### Dominated convergence
$$ f_n \to f\ \text{a.e.},\ |f_n| \le g,\ \int g < \infty \Rightarrow \int f_n \to \int f $$
where $g$ is integrable.
Use to swap limits and integrals.

### Hölder's inequality
$$ \int|fg| \le \left(\int|f|^p\right)^{1/p}\left(\int|g|^q\right)^{1/q} $$
where $\frac1p + \frac1q = 1$.
Use to bound integrals of products.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
