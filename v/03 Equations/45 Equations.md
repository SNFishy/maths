---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 45
page: "eqns"
tags: ["oc/ch45", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] **Eqns** [[44 Equations|◀ 44]] [[46 Equations|46 ▶]]

# 45 · Equations

> [!hero] Chapter 45: Probability and random variables

> [!lede]
> Chapter 45: Probability and random variables

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Variance
$$ \mathrm{Var}(X) = E[X^2] - \big(E[X]\big)^2 $$
where the moments exist.
Use to compute variances.

### Poisson pmf
$$ P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!} $$
where $k = 0, 1, 2, \ldots$.
Use for counts of rare events.

### Change of variables
$$ f_Y(y) = f_X\big(g^{-1}(y)\big)\left|\frac{d}{dy}g^{-1}(y)\right| $$
where $Y = g(X)$ with $g$ monotone.
Use to find the density of a transformed variable.

### Chebyshev's inequality
$$ P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2} $$
where $k > 0$.
Use to bound tail probabilities without knowing the distribution.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
