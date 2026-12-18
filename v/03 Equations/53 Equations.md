---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 53
page: "eqns"
tags: ["oc/ch53", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> [[53 Source Notes|Source]] [[53 Simple Notes|Simple]] [[53 Derivations|Proofs]] [[53 Flashcards|Flashcards]] [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] **Eqns** [[52 Equations|◀ 52]] [[54 Equations|54 ▶]]

# 53 · Equations

> [!hero] Chapter 53: Statistical inference

> [!lede]
> Chapter 53: Statistical inference

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Unbiased sample variance
$$ S^2 = \frac{1}{n - 1}\sum_{i=1}^n(X_i - \bar X)^2 $$
where $n$ is the sample size.
Use to estimate $\sigma^2$.

### $t$ confidence interval
$$ \bar x \pm t_{n-1,\,\alpha/2}\frac{s}{\sqrt n} $$
where the data are approximately normal.
Use for a mean with unknown variance.

### Chi-squared statistic
$$ X^2 = \sum\frac{(O - E)^2}{E} $$
where $O$ and $E$ are observed and expected counts.
Use for goodness of fit and contingency tables.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
