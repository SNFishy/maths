---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 7
page: "source"
tags: ["oc/ch07", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> **Source** [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Source Notes|◀ 6]] [[08 Source Notes|8 ▶]]

# 7 · Straight lines and circles

> [!lede]
> The full notes for chapter 7, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 7 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapters 5 and 6; Cambridge Pure Mathematics 1, chapter 2.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 7})
```

## Contents
[[#7.1 Straight lines|7.1]] · [[#7.2 Circles|7.2]] · [[#7.3 Circle properties|7.3]]

## 7.1 Straight lines

> [!sec]- Read 7.1
> The **gradient** between $(x_1, y_1)$ and $(x_2, y_2)$ is $m = \frac{y_2 - y_1}{x_2 - x_1}$. A line with gradient $m$ through $(x_1, y_1)$ is $y - y_1 = m(x - x_1)$, or $y = mx + c$, or $ax + by + c = 0$ with integers.
>
> Parallel lines have equal gradients. **Perpendicular** lines have $m_1m_2 = -1$: the gradient of a perpendicular is the negative reciprocal.
>
> The **midpoint** is $\left(\frac{x_1 + x_2}2, \frac{y_1 + y_2}2\right)$ and the distance is $\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$.
>
> Gradient $m = \frac{y_2 - y_1}{x_2 - x_1}$; equation $y - y_1 = m(x - x_1)$. Parallel lines have equal gradients; perpendicular lines have $m_1m_2 = -1$. Midpoint $\left(\frac{x_1 + x_2}2, \frac{y_1 + y_2}2\right)$, distance $\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$. The **perpendicular bisector** of $AB$ passes through the midpoint with gradient $-\frac1{m_{AB}}$; every point on it is equidistant from $A$ and $B$.
>
> > [!example] Find the perpendicular bisector of $A(1, 2)$, $B(7, 6)$
> > Midpoint $(4, 4)$; $m_{AB} = \frac46 = \frac23$; perpendicular gradient $-\frac32$. $y - 4 = -\frac32(x - 4)$, i.e. $3x + 2y - 20 = 0$.


## 7.2 Circles

> [!sec]- Read 7.2
> The circle with centre $(a, b)$ and radius $r$ is $(x - a)^2 + (y - b)^2 = r^2$. Given $x^2 + y^2 + 2gx + 2fy + c = 0$, **complete the square** in $x$ and in $y$ to find the centre $(-g, -f)$ and radius $\sqrt{g^2 + f^2 - c}$.
>
> > [!example] $x^2 + y^2 - 6x + 4y - 12 = 0$
> > $(x - 3)^2 - 9 + (y + 2)^2 - 4 - 12 = 0$, so $(x - 3)^2 + (y + 2)^2 = 25$: centre $(3, -2)$, radius 5.
>
> A circle with centre $(a, b)$ and radius $r$ is $(x - a)^2 + (y - b)^2 = r^2$ (Pythagoras for each point). From the expanded form $x^2 + y^2 + 2gx + 2fy + c = 0$, **complete the square** in $x$ and $y$ to find the centre $(-g, -f)$ and radius $\sqrt{g^2 + f^2 - c}$ (which must be positive).
>
> > [!example] Find the centre and radius of $x^2 + y^2 - 6x + 10y + 9 = 0$
> > $(x - 3)^2 - 9 + (y + 5)^2 - 25 + 9 = 0 \Rightarrow (x - 3)^2 + (y + 5)^2 = 25$. Centre $(3, -5)$, radius $5$.
>
> To find where a line meets a circle, substitute the line into the circle: the discriminant of the resulting quadratic tells you whether the line cuts (two points), touches (tangent) or misses.


## 7.3 Circle properties

> [!sec]- Read 7.3
> - The **tangent** at a point is perpendicular to the radius there.
> - The **perpendicular bisector** of a chord passes through the centre.
> - The angle in a semicircle is a right angle.
>
> To find the tangent at $P$: find the gradient of the radius $CP$, take the negative reciprocal, and use $y - y_1 = m(x - x_1)$.
>
> To find where a line meets a circle, substitute the line into the circle equation. Two roots: it cuts; one repeated root: tangent; none: misses.
>
> Three facts do most of the work:
> - The **tangent** at a point is perpendicular to the radius there.
> - The **perpendicular from the centre to a chord** bisects the chord.
> - The **angle in a semicircle** is a right angle, so if $AB$ is a diameter and $P$ is on the circle, $AP \perp BP$.
>
> > [!example] Find the tangent to $(x - 2)^2 + (y + 1)^2 = 25$ at $(5, 3)$
> > Radius gradient $\frac{3 - (-1)}{5 - 2} = \frac43$; tangent gradient $-\frac34$. $y - 3 = -\frac34(x - 5)$, i.e. $3x + 4y - 27 = 0$.
>
> > [!example] Find the circle through $A(0, 0)$, $B(8, 0)$, $C(0, 6)$
> > $\angle BAC = 90°$, so $BC$ is a diameter. Centre = midpoint $(4, 3)$, radius $\frac12|BC| = 5$: $(x - 4)^2 + (y - 3)^2 = 25$.

## Key Terms

[[07 Definitions#Gradient|gradient]], [[07 Definitions#Perpendicular|perpendicular]], [[07 Definitions#Midpoint|midpoint]], [[07 Definitions#Tangent to a circle|tangent to a circle]], [[07 Definitions#Chord|chord]], [[07 Definitions#Perpendicular bisector|perpendicular bisector]]

## Summary

Lines are $y - y_1 = m(x - x_1)$ with perpendicular gradients multiplying to $-1$; circles are $(x - a)^2 + (y - b)^2 = r^2$, and a tangent is perpendicular to the radius.

---
Worked problems are in [[07 Practice Questions]] and the chapter paper is [[07 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 7})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 7, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
