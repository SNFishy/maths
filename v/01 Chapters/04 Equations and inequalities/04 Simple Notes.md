---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 4
page: "simple"
tags: ["oc/ch04", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] **Simple** [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Simple Notes|◀ 3]] [[05 Simple Notes|5 ▶]]

# 4 · Equations and inequalities (simple)

> [!lede]
> Chapter 4 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 4})
```

> [!oneline] In one sentence
> Substitute a linear equation into a quadratic one; for inequalities sketch the graph, read off the region, and flip the sign when multiplying by a negative.

## What this chapter is about
This chapter is about finding values that satisfy more than one condition at once: two equations together, or an inequality instead of an equals sign. Graphs are the key idea: every solution is a point where curves meet, or a range of $x$ where one curve is above another.

## The ideas in plain words
### 4.1 Simultaneous equations
With two linear equations, eliminate one letter by adding or subtracting multiples. When one equation is a curve (like $x^2 + y^2 = 25$) and the other a line, **substitute** the line into the curve. You get a quadratic, and its solutions are the $x$-coordinates of where the line meets the curve. Two solutions means the line cuts the curve, one means it touches (a tangent), none means it misses.

### 4.2 Linear inequalities
Solve them like equations, with one extra rule: if you multiply or divide by a **negative** number, flip the inequality sign. $-2x > 6$ gives $x < -3$.

### 4.3 Quadratic inequalities
Never just "solve" $x^2 - x - 6 < 0$ like an equation. Find the roots ($x = -2$ and $x = 3$), sketch the parabola, then read off where it is below the axis: $-2 < x < 3$. "Greater than zero" gives the two outside pieces: $x < -2$ or $x > 3$.

### 4.4 Regions
On a graph, an inequality is a whole region. Draw each boundary line or curve (dashed for $<$ or $>$, solid for $\le$ or $\ge$), then decide which side satisfies it by testing a point like the origin.

## Worked example
> [!example] Solve $y = x + 1$ and $x^2 + y^2 = 13$
> Substitute: $x^2 + (x + 1)^2 = 13$, so $2x^2 + 2x - 12 = 0$, i.e. $x^2 + x - 6 = 0$, giving $(x + 3)(x - 2) = 0$.
> $x = 2, y = 3$ or $x = -3, y = -2$.

> [!example] Solve $2x^2 + 5x - 3 \ge 0$
> Roots: $(2x - 1)(x + 3) = 0$ gives $x = \frac12$ and $x = -3$. The parabola opens upwards, so it is $\ge 0$ outside the roots: $x \le -3$ or $x \ge \frac12$.

## How exams test it
- Line and curve problems, often finished with "interpret your answer geometrically".
- Discriminant questions that turn into a quadratic inequality in $k$.
- Set notation answers, e.g. $\{x : x < -2\} \cup \{x : x > 3\}$.
- Shading regions and labelling the required region $R$.

## Quick summary

### Simultaneous equations (4.1)
- Linear with quadratic: always [[04 Definitions#Substitution|substitute]].
- Discriminant of the result: $\Delta = 0$ means a [[04 Definitions#Tangent|tangent]].

### Inequalities (4.2–4.4)
- Multiply by a negative: reverse the sign.
- Quadratic: [[04 Definitions#Critical values|critical values]] + sketch.
- Regions: dashed line for strict, test a point.

### Common mistakes
- Writing $-2 > x > 3$ instead of $x < -2$ or $x > 3$.
- Dividing by $x$ in an inequality.

### Links to related chapters
- [[03 Simple Notes|03 · Quadratics]]: the discriminant.
- [[14 Simple Notes|14 · Functions and modulus]]: modulus inequalities.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 4})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
