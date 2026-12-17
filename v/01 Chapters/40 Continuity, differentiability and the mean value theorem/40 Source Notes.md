---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "source"
tags: ["oc/ch40", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> **Source** [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Source Notes|◀ 39]] [[41 Source Notes|41 ▶]]

# 40 · Continuity, differentiability and the mean value theorem

> [!lede]
> The full notes for chapter 40, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 40 · Source Notes
> Written for this site from the Open University M103 text, the CLP-2 text and standard first-year analysis courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 40})
```

## Contents
[[#40.1 Limits of functions and continuity|40.1]] · [[#40.2 Big theorems on continuity|40.2]] · [[#40.3 Differentiability|40.3]] · [[#40.4 Rolle and the mean value theorem|40.4]] · [[#40.5 L'Hôpital and Taylor|40.5]]

## 40.1 Limits of functions and continuity

> [!sec]- Read 40.1
> $\lim_{x\to a}f(x) = L$ means: $\forall\varepsilon > 0\ \exists\delta > 0$: $0 < |x - a| < \delta \Rightarrow |f(x) - L| < \varepsilon$. $f$ is **continuous** at $a$ if $\lim_{x\to a}f(x) = f(a)$. Equivalently, $x_n \to a \Rightarrow f(x_n) \to f(a)$. Sums, products, quotients and compositions of continuous functions are continuous.


## 40.2 Big theorems on continuity

> [!sec]- Read 40.2
> **Intermediate value theorem (IVT)**: if $f$ is continuous on $[a, b]$ and $k$ lies between $f(a)$ and $f(b)$, then $f(c) = k$ for some $c$. **Extreme value theorem**: a continuous function on a closed bounded interval is bounded and attains its max and min.


## 40.3 Differentiability

> [!sec]- Read 40.3
> $f'(a) = \lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ if it exists. Differentiable ⇒ continuous, but not conversely: $|x|$ is continuous but not differentiable at 0.


## 40.4 Rolle and the mean value theorem

> [!sec]- Read 40.4
> **Rolle**: if $f$ is continuous on $[a, b]$, differentiable on $(a, b)$ and $f(a) = f(b)$, then $f'(c) = 0$ for some $c \in (a, b)$. **MVT**: under the same conditions without $f(a) = f(b)$, $f'(c) = \frac{f(b) - f(a)}{b - a}$. Consequences: $f' = 0$ ⇒ constant; $f' > 0$ ⇒ strictly increasing; inequalities like $|\sin x - \sin y| \le |x - y|$.


## 40.5 L'Hôpital and Taylor

> [!sec]- Read 40.5
> **L'Hôpital's rule**: for $\frac00$ or $\frac\infty\infty$ forms, $\lim\frac fg = \lim\frac{f'}{g'}$ if the latter exists. **Taylor's theorem**: $f(x) = \sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x - a)^k + R_n$ with Lagrange remainder $R_n = \frac{f^{(n+1)}(\xi)}{(n + 1)!}(x - a)^{n+1}$ for some $\xi$ between $a$ and $x$.
>
> > [!example] Bound the error in $e^{0.1} \approx 1.105$
> > Using terms to $x^2$, $R_2 = \frac{e^\xi}{6}(0.1)^3 < \frac{e^{0.1}}{6000} < 0.0002$.

## Key Terms

[[40 Definitions#Continuous function|continuous function]], [[40 Definitions#Intermediate value theorem|intermediate value theorem]], [[40 Definitions#Extreme value theorem|extreme value theorem]], [[40 Definitions#Differentiable|differentiable]], [[40 Definitions#Rolle's theorem|rolle's theorem]], [[40 Definitions#Mean value theorem|mean value theorem]], [[40 Definitions#L'Hôpital's rule|l'hôpital's rule]]

## Summary

Make continuity and derivatives precise, then use the intermediate value theorem, Rolle, the mean value theorem, L'Hôpital and Taylor's theorem.

---
Worked problems are in [[40 Practice Questions]] and the chapter paper is [[40 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
