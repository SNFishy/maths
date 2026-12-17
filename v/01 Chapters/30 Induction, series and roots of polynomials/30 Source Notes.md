---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "source"
tags: ["oc/ch30", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> **Source** [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Source Notes|◀ 29]] [[31 Source Notes|31 ▶]]

# 30 · Induction, series and roots of polynomials

> [!lede]
> The full notes for chapter 30, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 30 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and the Siklos advanced problems collection, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 30})
```

## Contents
[[#30.1 Proof by induction|30.1]] · [[#30.2 Standard sums|30.2]] · [[#30.3 Method of differences|30.3]] · [[#30.4 Roots and coefficients|30.4]] · [[#30.5 Transformed roots|30.5]]

## 30.1 Proof by induction

> [!sec]- Read 30.1
> To prove $P(n)$ for all $n \ge 1$: **basis** – show $P(1)$; **inductive step** – assume $P(k)$ and deduce $P(k + 1)$; **conclusion** – since $P(1)$ is true and $P(k) \Rightarrow P(k + 1)$, $P(n)$ is true for all $n \ge 1$. Used for sums, divisibility, matrix powers and recurrences.
>
> > [!example] $6^n - 1$ is divisible by 5
> > $n = 1$: 5. Assume $6^k - 1 = 5m$. Then $6^{k+1} - 1 = 6(5m + 1) - 1 = 30m + 5 = 5(6m + 1)$.


## 30.2 Standard sums

> [!sec]- Read 30.2
> $\sum_{r=1}^n r = \frac12n(n + 1)$, $\sum r^2 = \frac16n(n + 1)(2n + 1)$, $\sum r^3 = \frac14n^2(n + 1)^2$. Use linearity: $\sum(ar^2 + br) = a\sum r^2 + b\sum r$. For $\sum_{r=k}^n$ subtract $\sum_{r=1}^{k-1}$.


## 30.3 Method of differences

> [!sec]- Read 30.3
> If $u_r = f(r) - f(r + 1)$ then $\sum_{r=1}^n u_r = f(1) - f(n + 1)$: the middle terms cancel (**telescoping**). Partial fractions often produce this form: $\frac{1}{r(r + 1)} = \frac1r - \frac1{r + 1}$, so $\sum_{r=1}^n\frac{1}{r(r + 1)} = 1 - \frac1{n + 1}$.


## 30.4 Roots and coefficients

> [!sec]- Read 30.4
> For $ax^2 + bx + c$ with roots $\alpha, \beta$: $\alpha + \beta = -\frac ba$, $\alpha\beta = \frac ca$. For a cubic $ax^3 + bx^2 + cx + d$: $\sum\alpha = -\frac ba$, $\sum\alpha\beta = \frac ca$, $\alpha\beta\gamma = -\frac da$. For a quartic the products alternate in sign similarly. Useful: $\alpha^2 + \beta^2 + \gamma^2 = (\sum\alpha)^2 - 2\sum\alpha\beta$.


## 30.5 Transformed roots

> [!sec]- Read 30.5
> To find an equation with roots $2\alpha, 2\beta, \ldots$ substitute $x = \frac u2$; for roots $\alpha + 1$ substitute $x = u - 1$; for $\alpha^2$ substitute $x = \sqrt u$ and square to remove roots.

## Key Terms

[[30 Definitions#Proof by induction|proof by induction]], [[30 Definitions#Basis case|basis case]], [[30 Definitions#Inductive step|inductive step]], [[30 Definitions#Method of differences|method of differences]], [[30 Definitions#Telescoping sum|telescoping sum]], [[30 Definitions#Symmetric function of roots|symmetric function of roots]]

## Summary

Prove statements for all $n$ by induction, sum series with standard results and the method of differences, and link roots to coefficients.

---
Worked problems are in [[30 Practice Questions]] and the chapter paper is [[30 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 30})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
