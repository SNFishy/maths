---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 52
page: "defs"
tags: ["oc/ch52", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] [[52 Simple Notes|Simple]] [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] **Defs** [[52 Equations|Eqns]] [[51 Definitions|◀ 51]] [[53 Definitions|53 ▶]]

# 52 · Definitions

> [!hero] Chapter 52: Joint distributions and limit theorems

> [!lede]
> Chapter 52: Joint distributions and limit theorems

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Joint distribution
The distribution of a pair $(X, Y)$, given by a joint pmf or pdf.

### Marginal distribution
The distribution of one variable, found by summing or integrating out the others.

### Conditional distribution
The distribution of $Y$ given $X = x$, $f(x, y)/f_X(x)$.

### Covariance
$\mathrm{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$.

### Correlation coefficient
$\rho = \frac{\mathrm{Cov}(X, Y)}{\sigma_X\sigma_Y}$.

### Convolution
The density of a sum of independent variables, $\int f_X(x)f_Y(z - x)\,dx$.

### Law of large numbers
The sample mean converges to the population mean.

### Central limit theorem
Standardised sample means converge in distribution to $N(0, 1)$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
