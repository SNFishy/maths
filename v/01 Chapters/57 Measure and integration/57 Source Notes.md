---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 57
page: "source"
tags: ["oc/ch57", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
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
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 57, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 57})
```

## Contents
[[#57.1 σ-algebras and measures|57.1]] · [[#57.2 Null sets|57.2]] · [[#57.3 Measurable functions and the integral|57.3]] · [[#57.4 Convergence theorems|57.4]] · [[#57.5 $L^p$ spaces and product measures|57.5]]

## 57.1 σ-algebras and measures

> [!sec]- Read 57.1
> A **σ-algebra** $\mathcal F$ on $X$ contains $X$, is closed under complements and countable unions. A **measure** $\mu: \mathcal F \to [0, \infty]$ has $\mu(\emptyset) = 0$ and countable additivity. Probability is a measure with $\mu(X) = 1$. **Lebesgue measure** $\lambda$ on $\mathbb R$ extends length: $\lambda([a, b]) = b - a$.
>
> Lebesgue measure extends length to a huge class of sets: $\lambda([a, b]) = b - a$, translation invariant, countably additive. It cannot measure *every* subset of $\mathbb R$ (Vitali's non-measurable set), which is why we work with a **σ-algebra**: a collection closed under complements and countable unions. The **Borel** σ-algebra is the smallest containing the open sets.


## 57.2 Null sets

> [!sec]- Read 57.2
> A **null set** has measure 0. Every countable set (e.g. $\mathbb Q$) is null; the **Cantor set** is uncountable but null (we remove total length $\sum\frac{2^{n-1}}{3^n} = 1$). A property holds **almost everywhere** (a.e.) if it fails only on a null set.
>
> A set has measure zero if it can be covered by intervals of arbitrarily small total length. Every countable set is null: cover the $n$th point by an interval of length $\frac{\varepsilon}{2^n}$. So $\mathbb Q$ is null though dense. The **Cantor set** is uncountable but null: after removing middle thirds the remaining length is $\left(\frac23\right)^n \to 0$. "Almost everywhere" means "except on a null set".


## 57.3 Measurable functions and the integral

> [!sec]- Read 57.3
> $f$ is **measurable** if $\{f > c\} \in \mathcal F$ for all $c$. A **simple function** $\sum a_i\mathbb 1_{A_i}$ has $\int = \sum a_i\mu(A_i)$. For $f \ge 0$, $\int f = \sup\{\int s : 0 \le s \le f,\ s\text{ simple}\}$; in general $\int f = \int f^+ - \int f^-$ if finite. $\int\mathbb 1_{\mathbb Q} = 0$ (Lebesgue) though the Dirichlet function is not Riemann integrable. Riemann integrable functions have equal Lebesgue integrals.
>
> The Lebesgue integral splits the **range** rather than the domain: $\int f = \sup\{\int s : s \le f \text{ simple}\}$ for $f \ge 0$. Every Riemann-integrable function is Lebesgue integrable with the same value, but more functions are integrable.
>
> > [!example] Dirichlet's function
> > $f = 1$ on $\mathbb Q \cap [0, 1]$, $0$ elsewhere, is not Riemann integrable (every upper sum is $1$, every lower sum $0$). It is $0$ almost everywhere, so its Lebesgue integral is $0$.


## 57.4 Convergence theorems

> [!sec]- Read 57.4
> **Monotone convergence**: if $0 \le f_n \uparrow f$ then $\int f_n \to \int f$. **Fatou's lemma**: $\int\liminf f_n \le \liminf\int f_n$. **Dominated convergence**: if $f_n \to f$ a.e. and $|f_n| \le g$ with $\int g < \infty$ then $\int f_n \to \int f$.
>
> > [!example] $\lim\int_0^1\frac{n x}{1 + n^2x^2}dx$
> > For each $x > 0$ the integrand tends to 0, and $\frac{nx}{1 + n^2x^2} \le \frac12$ (AM–GM), an integrable bound on $[0, 1]$. By DCT the limit is 0 (check: the integral is $\frac{\ln(1 + n^2)}{2n} \to 0$).
>
> **Monotone convergence**: $0 \le f_n \uparrow f$ ⇒ $\int f_n \to \int f$. **Dominated convergence**: $f_n \to f$ a.e. and $|f_n| \le g$ with $\int g < \infty$ ⇒ $\int f_n \to \int f$. **Fatou**: $\int\liminf f_n \le \liminf\int f_n$. Without domination the limit and integral can disagree.
>
> > [!example] Mass escaping
> > $f_n = n\mathbf 1_{(0, 1/n)}$ has $\int f_n = 1$ for all $n$ but $f_n \to 0$ pointwise. No integrable function dominates all $f_n$, so DCT does not apply.
>
> > [!example] Using DCT
> > $\int_0^\infty\frac{n\sin(x/n)}{x(1 + x^2)}dx \to \int_0^\infty\frac{dx}{1 + x^2} = \frac\pi2$, since the integrand tends to $\frac{1}{1 + x^2}$ and is bounded by it (as $|\sin t| \le |t|$).


## 57.5 $L^p$ spaces and product measures

> [!sec]- Read 57.5
> $L^p = \{f : \int|f|^p < \infty\}$ with $\|f\|_p = (\int|f|^p)^{1/p}$, identifying functions equal a.e. **Hölder** $\|fg\|_1 \le \|f\|_p\|g\|_q$ ($\frac1p + \frac1q = 1$), **Minkowski** (triangle inequality). $L^p$ is complete (**Riesz–Fischer**). **Fubini–Tonelli**: for non-negative or integrable functions, iterated integrals over product measures agree.
>
> $L^p$ is the space of functions with $\int|f|^p < \infty$, with norm $\|f\|_p = (\int|f|^p)^{1/p}$ (functions equal a.e. identified). **Hölder**: $\|fg\|_1 \le \|f\|_p\|g\|_q$ for $\frac1p + \frac1q = 1$; **Minkowski** is the triangle inequality. $L^p$ is complete (Riesz–Fischer), and $L^2$ is a Hilbert space, where Fourier series live. **Fubini–Tonelli**: for non-negative or absolutely integrable functions on a product space, iterated integrals can be taken in either order.

## Key Terms

[[57 Definitions#Sigma-algebra|sigma-algebra]], [[57 Definitions#Measure|measure]], [[57 Definitions#Lebesgue measure|lebesgue measure]], [[57 Definitions#Null set|null set]], [[57 Definitions#Almost everywhere|almost everywhere]], [[57 Definitions#Measurable function|measurable function]], [[57 Definitions#Simple function|simple function]], [[57 Definitions#Monotone convergence theorem|monotone convergence theorem]], [[57 Definitions#Dominated convergence theorem|dominated convergence theorem]]

## Summary

Lebesgue measure assigns size to sets; the Lebesgue integral handles limits well, via the monotone and dominated convergence theorems, and leads to $L^p$ spaces.

---
Worked problems are in [[57 Practice Questions]] and the chapter paper is [[57 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 57})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 57, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
