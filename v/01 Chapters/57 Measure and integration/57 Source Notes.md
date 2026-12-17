---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 57
page: "source"
tags: ["oc/ch57", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> **Source** [[57 Simple Notes|Simple]] [[57 Derivations|Proofs]] [[57 Flashcards|Flashcards]] [[57 Practice Questions|Questions]] [[57 Exam Paper|Paper]] [[57 Definitions|Defs]] [[57 Equations|Eqns]] [[56 Source Notes|◀ 56]] [[58 Source Notes|58 ▶]]

# 57 · Measure and integration

> [!lede]
> The full notes for chapter 57, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 57 · Source Notes
> Written for this site from standard third-year measure theory courses and Wasserman's All of Statistics, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 57, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 57})
```

## Contents
[[#57.1 σ-algebras and measures|57.1]] · [[#57.2 Null sets|57.2]] · [[#57.3 Measurable functions and the integral|57.3]] · [[#57.4 Convergence theorems|57.4]] · [[#57.5 $L^p$ spaces and product measures|57.5]]

## 57.1 σ-algebras and measures

> [!sec]- Read 57.1
> A **σ-algebra** $\mathcal F$ on $X$ contains $X$, is closed under complements and countable unions. A **measure** $\mu: \mathcal F \to [0, \infty]$ has $\mu(\emptyset) = 0$ and countable additivity. Probability is a measure with $\mu(X) = 1$. **Lebesgue measure** $\lambda$ on $\mathbb R$ extends length: $\lambda([a, b]) = b - a$.


## 57.2 Null sets

> [!sec]- Read 57.2
> A **null set** has measure 0. Every countable set (e.g. $\mathbb Q$) is null; the **Cantor set** is uncountable but null (we remove total length $\sum\frac{2^{n-1}}{3^n} = 1$). A property holds **almost everywhere** (a.e.) if it fails only on a null set.


## 57.3 Measurable functions and the integral

> [!sec]- Read 57.3
> $f$ is **measurable** if $\{f > c\} \in \mathcal F$ for all $c$. A **simple function** $\sum a_i\mathbb 1_{A_i}$ has $\int = \sum a_i\mu(A_i)$. For $f \ge 0$, $\int f = \sup\{\int s : 0 \le s \le f,\ s\text{ simple}\}$; in general $\int f = \int f^+ - \int f^-$ if finite. $\int\mathbb 1_{\mathbb Q} = 0$ (Lebesgue) though the Dirichlet function is not Riemann integrable. Riemann integrable functions have equal Lebesgue integrals.


## 57.4 Convergence theorems

> [!sec]- Read 57.4
> **Monotone convergence**: if $0 \le f_n \uparrow f$ then $\int f_n \to \int f$. **Fatou's lemma**: $\int\liminf f_n \le \liminf\int f_n$. **Dominated convergence**: if $f_n \to f$ a.e. and $|f_n| \le g$ with $\int g < \infty$ then $\int f_n \to \int f$.
>
> > [!example] $\lim\int_0^1\frac{n x}{1 + n^2x^2}dx$
> > For each $x > 0$ the integrand tends to 0, and $\frac{nx}{1 + n^2x^2} \le \frac12$ (AM–GM), an integrable bound on $[0, 1]$. By DCT the limit is 0 (check: the integral is $\frac{\ln(1 + n^2)}{2n} \to 0$).


## 57.5 $L^p$ spaces and product measures

> [!sec]- Read 57.5
> $L^p = \{f : \int|f|^p < \infty\}$ with $\|f\|_p = (\int|f|^p)^{1/p}$, identifying functions equal a.e. **Hölder** $\|fg\|_1 \le \|f\|_p\|g\|_q$ ($\frac1p + \frac1q = 1$), **Minkowski** (triangle inequality). $L^p$ is complete (**Riesz–Fischer**). **Fubini–Tonelli**: for non-negative or integrable functions, iterated integrals over product measures agree.

## Key Terms

[[57 Definitions#Sigma-algebra|sigma-algebra]], [[57 Definitions#Measure|measure]], [[57 Definitions#Lebesgue measure|lebesgue measure]], [[57 Definitions#Null set|null set]], [[57 Definitions#Almost everywhere|almost everywhere]], [[57 Definitions#Measurable function|measurable function]], [[57 Definitions#Simple function|simple function]], [[57 Definitions#Monotone convergence theorem|monotone convergence theorem]], [[57 Definitions#Dominated convergence theorem|dominated convergence theorem]]

## Summary

Lebesgue measure assigns size to sets; the Lebesgue integral handles limits well, via the monotone and dominated convergence theorems, and leads to $L^p$ spaces.

---
Worked problems are in [[57 Practice Questions]] and the chapter paper is [[57 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 57})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 57, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
