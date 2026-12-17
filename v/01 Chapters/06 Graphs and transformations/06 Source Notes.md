---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "source"
tags: ["oc/ch06", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> **Source** [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Source Notes|◀ 5]] [[07 Source Notes|7 ▶]]

# 6 · Graphs and transformations

> [!lede]
> The full notes for chapter 6, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 6 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 6})
```

## Contents
[[#6.1 Standard graphs|6.1]] · [[#6.2 Translations|6.2]] · [[#6.3 Stretches and reflections|6.3]] · [[#6.4 Combining transformations|6.4]] · [[#6.5 Intersections|6.5]]

## 6.1 Standard graphs

> [!sec]- Read 6.1
> Know these shapes: $y = x^2$ (∪), $y = x^3$ (rising S through the origin), $y = \frac1x$ (two branches in quadrants 1 and 3, **asymptotes** $x = 0$ and $y = 0$), $y = \frac1{x^2}$ (both branches above the axis), $y = \sqrt x$, $y = e^x$, $y = \ln x$. An asymptote is a line the curve approaches but never reaches.
>
> For **proportion**: $y \propto x$ is a line through the origin, $y \propto \frac1x$ is a reciprocal curve; $y = kx^n$.


## 6.2 Translations

> [!sec]- Read 6.2
> - $y = f(x) + a$: translation by $\begin{pmatrix}0\\a\end{pmatrix}$ (up $a$).
> - $y = f(x + a)$: translation by $\begin{pmatrix}-a\\0\end{pmatrix}$ (left $a$). Inside the bracket acts the opposite way.


## 6.3 Stretches and reflections

> [!sec]- Read 6.3
> - $y = af(x)$: vertical stretch, scale factor $a$, parallel to the $y$-axis.
> - $y = f(ax)$: horizontal stretch, scale factor $\frac1a$, parallel to the $x$-axis.
> - $y = -f(x)$: reflection in the $x$-axis. $y = f(-x)$: reflection in the $y$-axis.
>
> A point $(p, q)$ on $y = f(x)$ moves to $(p, aq)$ under $af(x)$, to $\left(\frac pa, q\right)$ under $f(ax)$, to $(p - a, q)$ under $f(x + a)$.


## 6.4 Combining transformations

> [!sec]- Read 6.4
> Apply them in a sensible order: for $y = 2f(x - 1) + 3$, shift right 1, stretch vertically by 2, then shift up 3. Inside changes ($x$) and outside changes ($y$) are independent; within each, order can matter.


## 6.5 Intersections

> [!sec]- Read 6.5
> The number of solutions of $f(x) = g(x)$ is the number of points where the graphs cross. Sketching both is a quick way to count roots, e.g. $x^3 = \frac1x$ has two solutions.

## Key Terms

[[06 Definitions#Asymptote|asymptote]], [[06 Definitions#Translation|translation]], [[06 Definitions#Stretch|stretch]], [[06 Definitions#Reflection|reflection]], [[06 Definitions#Proportional|proportional]], [[06 Definitions#Inversely proportional|inversely proportional]]

## Summary

Know the shapes of standard graphs and how translations, stretches and reflections change them: changes inside $f$ act on $x$ the opposite way, changes outside act on $y$ as written.

---
Worked problems are in [[06 Practice Questions]] and the chapter paper is [[06 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 6})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
