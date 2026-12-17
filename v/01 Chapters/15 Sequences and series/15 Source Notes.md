---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "source"
tags: ["oc/ch15", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> **Source** [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Source Notes|◀ 14]] [[16 Source Notes|16 ▶]]

# 15 · Sequences and series

> [!lede]
> The full notes for chapter 15, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 15 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Pure Mathematics 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

## Contents
[[#15.1 Sequences|15.1]] · [[#15.2 Arithmetic sequences|15.2]] · [[#15.3 Geometric sequences|15.3]] · [[#15.4 Sigma notation|15.4]] · [[#15.5 Modelling|15.5]]

## 15.1 Sequences

> [!sec]- Read 15.1
> A **sequence** is an ordered list $u_1, u_2, \ldots$ given by a formula for $u_n$ or by a **recurrence relation** $u_{n+1} = f(u_n)$ with a first term. A sequence is **increasing** if $u_{n+1} > u_n$ for all $n$, **decreasing** if $u_{n+1} < u_n$, and **periodic** if it repeats with period $k$: $u_{n+k} = u_n$.


## 15.2 Arithmetic sequences

> [!sec]- Read 15.2
> An **arithmetic sequence** has common difference $d$: $u_n = a + (n - 1)d$. The sum of the first $n$ terms is $S_n = \frac n2(2a + (n - 1)d) = \frac n2(a + l)$ where $l$ is the last term. In particular $1 + 2 + \cdots + n = \frac12n(n + 1)$.


## 15.3 Geometric sequences

> [!sec]- Read 15.3
> A **geometric sequence** has common ratio $r$: $u_n = ar^{n-1}$, and $S_n = \frac{a(1 - r^n)}{1 - r}$ ($r \ne 1$). If $|r| < 1$ the series **converges** and its **sum to infinity** is $S_\infty = \frac{a}{1 - r}$.
>
> > [!example] $8 + 4 + 2 + \cdots$
> > $a = 8$, $r = \frac12$: $S_\infty = \frac{8}{1/2} = 16$.


## 15.4 Sigma notation

> [!sec]- Read 15.4
> $\sum_{r=1}^{n} u_r = u_1 + u_2 + \cdots + u_n$. Count terms carefully: $\sum_{r=3}^{10}$ has 8 terms. Use $\sum_{r=1}^n 1 = n$ and $\sum_{r=1}^n r = \frac12n(n+1)$.


## 15.5 Modelling

> [!sec]- Read 15.5
> Arithmetic models: steady increases (savings with a fixed deposit). Geometric models: percentage growth and decay (interest, depreciation). To find when a geometric quantity passes a value, solve $ar^{n-1} > k$ using logarithms and round up.

## Key Terms

[[15 Definitions#Sequence|sequence]], [[15 Definitions#Recurrence relation|recurrence relation]], [[15 Definitions#Arithmetic sequence|arithmetic sequence]], [[15 Definitions#Geometric sequence|geometric sequence]], [[15 Definitions#Series|series]], [[15 Definitions#Sum to infinity|sum to infinity]], [[15 Definitions#Periodic sequence|periodic sequence]]

## Summary

Arithmetic sequences add a constant, geometric ones multiply by a constant; sigma notation and sum formulas add them up.

---
Worked problems are in [[15 Practice Questions]] and the chapter paper is [[15 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
