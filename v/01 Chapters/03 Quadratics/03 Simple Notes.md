---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "simple"
tags: ["oc/ch03", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] **Simple** [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Simple Notes|◀ 2]] [[04 Simple Notes|4 ▶]]

# 3 · Quadratics (simple)

> [!lede]
> Chapter 3 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 3})
```

> [!oneline] In one sentence
> Solve by factorising, completing the square or the formula; $b^2 - 4ac$ tells you how many real roots, and $a(x-p)^2 + q$ gives the vertex $(p, q)$.

## What this chapter is about
A quadratic is any expression of the form $ax^2 + bx + c$. Its graph is a parabola, and solving $ax^2 + bx + c = 0$ finds where that graph crosses the $x$-axis. Quadratics appear inside almost every later topic, so you need three reliable ways of solving them and a feel for what the graph looks like.

## The ideas in plain words
### 3.1 Solving by factorising
If the quadratic splits into two brackets, the product is zero only when one bracket is zero. For $x^2 - 5x + 6 = (x - 2)(x - 3) = 0$, the solutions are $x = 2$ and $x = 3$. Always rearrange to "$= 0$" first.

### 3.2 Completing the square
Rewrite $x^2 + bx + c$ as $\left(x + \frac b2\right)^2 - \left(\frac b2\right)^2 + c$. This shows the **turning point** straight away: $(x + p)^2 + q$ has its minimum at $(-p, q)$. It also lets you solve any quadratic, and it is where the formula comes from.

### 3.3 The quadratic formula and the discriminant
$x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ always works. The part under the root, $b^2 - 4ac$, is the **discriminant**: positive means two roots, zero means one repeated root (the graph touches the axis), negative means no real roots.

### 3.4 Graphs of quadratics
If $a > 0$ the parabola is a "smile" (minimum); if $a < 0$ it is a "frown" (maximum). The $y$-intercept is $c$, the roots are the $x$-intercepts and the turning point comes from completing the square. A sketch should label all three.

### 3.5 Disguised quadratics
Equations like $x^4 - 5x^2 + 4 = 0$ or $2^{2x} - 6 \times 2^x + 8 = 0$ are quadratics in $x^2$ or in $2^x$. Substitute $u = x^2$ (or $u = 2^x$), solve for $u$, then go back to $x$.

## Worked example
> [!example] Complete the square on $y = x^2 - 6x + 11$ and find the turning point
> $x^2 - 6x + 11 = (x - 3)^2 - 9 + 11 = (x - 3)^2 + 2$. The minimum point is $(3, 2)$, so the graph never meets the $x$-axis (which matches the discriminant $36 - 44 = -8 < 0$).

> [!example] Find $k$ so that $x^2 + kx + 9 = 0$ has equal roots
> Equal roots means $b^2 - 4ac = 0$: $k^2 - 36 = 0$, so $k = \pm 6$.

## How exams test it
- "Show that the equation has no real roots": compute the discriminant and state it is negative.
- "Find the range of $k$" questions: set up the discriminant inequality, then solve it as in chapter 4.
- Completing the square to find a turning point, often followed by a sketch.

## Quick summary

### Solving (3.1–3.3)
- Factorise when you can; otherwise use the [[03 Definitions#Quadratic formula|formula]].
- [[03 Definitions#Completing the square|Completing the square]]: $a(x - p)^2 + q$.

### Discriminant and graphs (3.3–3.4)
- [[03 Definitions#Discriminant|Discriminant]] $b^2 - 4ac$: $>0$ two roots, $=0$ one, $<0$ none.
- [[03 Definitions#Vertex|Vertex]] $(p, q)$; ∪ if $a > 0$.

### Disguised quadratics (3.5)
- Substitute $u = x^2$ or $u = a^x$, solve, then reject impossible $u$.

### Common mistakes
- Forgetting to divide the whole of $-b \pm \sqrt{\Delta}$ by $2a$.
- Losing the factor $a$ when completing the square.

### Links to related chapters
- [[04 Simple Notes|04 · Equations and inequalities]]: quadratic inequalities and simultaneous equations.
- [[28 Simple Notes|28 · Complex numbers]]: what happens when $\Delta < 0$.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 3})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
