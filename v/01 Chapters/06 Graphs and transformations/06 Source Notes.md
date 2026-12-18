---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "source"
tags: ["oc/ch06", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> **Source** [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Source Notes|◀ 5]] [[07 Source Notes|7 ▶]]

# 6 · Graphs and transformations

> [!lede]
> The full notes for chapter 6, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 6 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 4; Cambridge Pure Mathematics 1, chapter 4 (transformations of graphs).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 6})
```

## Contents
[[#6.1 Standard graphs|6.1]] · [[#6.2 Translations|6.2]] · [[#6.3 Stretches and reflections|6.3]] · [[#6.4 Combining transformations|6.4]] · [[#6.5 Intersections|6.5]]

## 6.1 Standard graphs

> [!sec]- Read 6.1
> Know these shapes: $y = x^2$ (∪), $y = x^3$ (rising S through the origin), $y = \frac1x$ (two branches in quadrants 1 and 3, **asymptotes** $x = 0$ and $y = 0$), $y = \frac1{x^2}$ (both branches above the axis), $y = \sqrt x$, $y = e^x$, $y = \ln x$. An asymptote is a line the curve approaches but never reaches.
>
> For **proportion**: $y \propto x$ is a line through the origin, $y \propto \frac1x$ is a reciprocal curve; $y = kx^n$.
>
> Know the shapes and key features of $y = x^n$ for $n = 1, 2, 3$, $y = \frac kx$ and $y = \frac{k}{x^2}$ (with **asymptotes** $x = 0$ and $y = 0$), $y = \sqrt x$, $y = e^x$, $y = \ln x$, and the trig graphs. An asymptote is a line the curve approaches but never reaches. For $\frac kx$ the two branches lie in quadrants 1 and 3 if $k > 0$, quadrants 2 and 4 if $k < 0$; $\frac{k}{x^2}$ stays on one side of the $x$-axis.


## 6.2 Translations

> [!sec]- Read 6.2
> - $y = f(x) + a$: translation by $\begin{pmatrix}0\\a\end{pmatrix}$ (up $a$).
> - $y = f(x + a)$: translation by $\begin{pmatrix}-a\\0\end{pmatrix}$ (left $a$). Inside the bracket acts the opposite way.
>
> $y = f(x) + a$ moves the graph **up** by $a$. $y = f(x + a)$ moves it **left** by $a$ (the "inside" change does the opposite of what it looks like). Asymptotes move with the graph.
>
> > [!example] Sketch $y = \dfrac{1}{x - 2} + 3$
> > $y = \frac1x$ moved right $2$ and up $3$. Asymptotes $x = 2$ and $y = 3$. $y$-intercept: $-\frac12 + 3 = \frac52$. $x$-intercept: $\frac1{x - 2} = -3 \Rightarrow x = \frac53$.


## 6.3 Stretches and reflections

> [!sec]- Read 6.3
> - $y = af(x)$: vertical stretch, scale factor $a$, parallel to the $y$-axis.
> - $y = f(ax)$: horizontal stretch, scale factor $\frac1a$, parallel to the $x$-axis.
> - $y = -f(x)$: reflection in the $x$-axis. $y = f(-x)$: reflection in the $y$-axis.
>
> A point $(p, q)$ on $y = f(x)$ moves to $(p, aq)$ under $af(x)$, to $\left(\frac pa, q\right)$ under $f(ax)$, to $(p - a, q)$ under $f(x + a)$.
>
> $y = af(x)$ stretches **vertically** by factor $a$ ($y$-values multiplied). $y = f(ax)$ stretches **horizontally** by factor $\frac1a$ ($x$-values divided). $y = -f(x)$ reflects in the $x$-axis; $y = f(-x)$ reflects in the $y$-axis. Points on the axis that is not stretched stay put: $x$-intercepts survive $af(x)$, $y$-intercepts survive $f(ax)$.
>
> > [!example] The point $(4, -6)$ lies on $y = f(x)$. Where does it go under $y = 3f(2x)$?
> > Horizontal stretch factor $\frac12$: $x = 2$. Vertical stretch factor $3$: $y = -18$. Image $(2, -18)$.


## 6.4 Combining transformations

> [!sec]- Read 6.4
> Apply them in a sensible order: for $y = 2f(x - 1) + 3$, shift right 1, stretch vertically by 2, then shift up 3. Inside changes ($x$) and outside changes ($y$) are independent; within each, order can matter.
>
> When several transformations act, apply them in the order that matches the algebra: for $y = af(b(x + c)) + d$, work **inside out** for the $x$-changes (translate by $-c$, then stretch by $\frac1b$) and **outside** for the $y$-changes (stretch by $a$, then translate by $d$). Track a few points and the asymptotes rather than the whole curve.
>
> > [!example] Describe $y = 2\sin(3x) - 1$ from $y = \sin x$
> > Horizontal stretch factor $\frac13$ (period $120°$), vertical stretch factor $2$, then translation down $1$. Range $-3 \le y \le 1$.


## 6.5 Intersections

> [!sec]- Read 6.5
> The number of solutions of $f(x) = g(x)$ is the number of points where the graphs cross. Sketching both is a quick way to count roots, e.g. $x^3 = \frac1x$ has two solutions.
>
> The solutions of $f(x) = g(x)$ are the $x$-coordinates of the intersections of $y = f(x)$ and $y = g(x)$, so a sketch tells you **how many** real solutions there are even when you cannot solve the equation.
>
> > [!example] How many solutions does $x^3 = 4 - x$ have?
> > $y = x^3$ is increasing and $y = 4 - x$ is decreasing, so they cross exactly once. (Near $x \approx 1.38$.)

## Key Terms

[[06 Definitions#Asymptote|asymptote]], [[06 Definitions#Translation|translation]], [[06 Definitions#Stretch|stretch]], [[06 Definitions#Reflection|reflection]], [[06 Definitions#Proportional|proportional]], [[06 Definitions#Inversely proportional|inversely proportional]]

## Summary

Know the shapes of standard graphs and how translations, stretches and reflections change them: changes inside $f$ act on $x$ the opposite way, changes outside act on $y$ as written.

---
Worked problems are in [[06 Practice Questions]] and the chapter paper is [[06 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 6})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
