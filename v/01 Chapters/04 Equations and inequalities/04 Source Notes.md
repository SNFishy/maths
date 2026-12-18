---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 4
page: "source"
tags: ["oc/ch04", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> **Source** [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Source Notes|◀ 3]] [[05 Source Notes|5 ▶]]

# 4 · Equations and inequalities

> [!lede]
> The full notes for chapter 4, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 4 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 3; Cambridge Pure Mathematics 1, chapter 1.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 4})
```

## Contents
[[#4.1 Simultaneous equations|4.1]] · [[#4.2 Linear inequalities|4.2]] · [[#4.3 Quadratic inequalities|4.3]] · [[#4.4 Regions|4.4]]

## 4.1 Simultaneous equations

> [!sec]- Read 4.1
> Two linear equations in $x$ and $y$ are solved by **elimination** (scale and add or subtract to remove one variable) or **substitution** (make one variable the subject and substitute).
>
> When one equation is quadratic, always use **substitution**: rearrange the linear one, substitute into the quadratic, and solve the resulting quadratic. Each root gives a pair $(x, y)$.
>
> > [!example] Solve $y = 2x - 1$, $x^2 + y^2 = 10$
> > $x^2 + (2x - 1)^2 = 10 \Rightarrow 5x^2 - 4x - 9 = 0 \Rightarrow (5x - 9)(x + 1) = 0$. So $(x, y) = (-1, -3)$ or $\left(\frac95, \frac{13}5\right)$.
>
> Graphically, the solutions are the **points of intersection** of the two graphs. If substituting a line into a curve gives a quadratic with $\Delta = 0$, the line is a **tangent**; $\Delta < 0$ means they don't meet.
>
> Linear simultaneous equations: eliminate one variable (add or subtract multiples) or substitute. When one equation is quadratic, always **substitute the linear one into the quadratic**; you get a quadratic in one variable and usually two solution *pairs*. Give the answers as pairs, matching each $x$ with its own $y$.
>
> > [!example] Solve $x + y = 5$ and $x^2 + y^2 = 13$
> > $y = 5 - x$: $x^2 + 25 - 10x + x^2 = 13 \Rightarrow 2x^2 - 10x + 12 = 0 \Rightarrow (x - 2)(x - 3) = 0$. Solutions $(2, 3)$ and $(3, 2)$.
>
> The number of solutions is the number of intersections of the graphs. If substituting gives a quadratic with $\Delta = 0$, the line is a **tangent**; with $\Delta < 0$ they do not meet.


## 4.2 Linear inequalities

> [!sec]- Read 4.2
> Solve like an equation, except that **multiplying or dividing by a negative number reverses the inequality**. $-3x < 12 \Rightarrow x > -4$.
>
> Solve a linear inequality like an equation, except that **multiplying or dividing by a negative number reverses the sign**. Set notation: $\{x : x > 2\}$; combined conditions use $\cap$ ("and") and $\cup$ ("or").
>
> > [!example] Find the set of values satisfying $3 - 2x < 11$ and $4x - 1 \le 2x + 9$
> > First: $-2x < 8 \Rightarrow x > -4$. Second: $2x \le 10 \Rightarrow x \le 5$. Both: $\{x : -4 < x \le 5\}$.


## 4.3 Quadratic inequalities

> [!sec]- Read 4.3
> To solve $ax^2 + bx + c > 0$: find the **critical values** (roots), sketch the parabola, and read off where the graph is above (for $>$) or below (for $<$) the axis.
>
> > [!example] Solve $x^2 - x - 6 > 0$
> > Roots $x = -2, 3$; ∪ shape; above the axis outside the roots: $x < -2$ or $x > 3$. In set notation $\{x : x < -2\} \cup \{x : x > 3\}$.
>
> Never divide both sides by an expression that might be negative (e.g. $x$); move everything to one side instead.
>
> For a quadratic inequality, **find the critical values** (solve $= 0$), **sketch** the parabola, and read off where it is above or below the axis. For $(x - a)(x - b) > 0$ with $a < b$, the answer is $x < a$ or $x > b$ (two separate intervals); for $< 0$ it is $a < x < b$.
>
> > [!example] Solve $x^2 - x - 6 \ge 0$
> > $(x - 3)(x + 2) = 0$ at $x = -2, 3$. The ∪ graph is on or above the axis outside the roots: $x \le -2$ or $x \ge 3$.
>
> > [!example] Solve $\dfrac{6}{x} < 2$ (careful)
> > Do **not** multiply by $x$, whose sign is unknown. Multiply by $x^2 > 0$ instead: $6x < 2x^2 \Rightarrow 2x(x - 3) > 0 \Rightarrow x < 0$ or $x > 3$.


## 4.4 Regions

> [!sec]- Read 4.4
> An inequality in $x$ and $y$ describes a **region** of the plane. Draw the boundary (dashed for $<$ or $>$, solid for $\le$ or $\ge$) and test a point such as the origin to decide which side. The solution of several inequalities is the overlap.
>
> A region is described by several inequalities at once. Draw each boundary (solid for $\le, \ge$; dashed for $<, >$), test a point such as $(0,0)$ to decide which side to keep, and **shade the unwanted side** or describe the wanted region clearly.
>
> > [!example] Describe the region $y > x^2 - 4$, $y < x + 2$
> > Inside the parabola and below the line. The curves meet where $x^2 - 4 = x + 2$, i.e. $x = -2$ or $3$, at $(-2, 0)$ and $(3, 5)$; the region lies between these $x$-values.

## Key Terms

[[04 Definitions#Simultaneous equations|simultaneous equations]], [[04 Definitions#Elimination|elimination]], [[04 Definitions#Substitution|substitution]], [[04 Definitions#Tangent|tangent]], [[04 Definitions#Critical values|critical values]], [[04 Definitions#Region|region]], [[04 Definitions#Set notation|set notation]]

## Summary

Solve simultaneous equations by elimination or substitution, solve linear and quadratic inequalities with a sketch, and show solution sets as regions.

---
Worked problems are in [[04 Practice Questions]] and the chapter paper is [[04 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 4})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
