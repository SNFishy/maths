---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "source"
tags: ["oc/ch03", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> **Source** [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Source Notes|◀ 2]] [[04 Source Notes|4 ▶]]

# 3 · Quadratics

> [!lede]
> The full notes for chapter 3, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 3 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 2; Cambridge Pure Mathematics 1, chapter 1 (quadratic equations and the discriminant).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 3})
```

## Contents
[[#3.1 Solving by factorising|3.1]] · [[#3.2 Completing the square|3.2]] · [[#3.3 The quadratic formula and the discriminant|3.3]] · [[#3.4 Graphs of quadratics|3.4]] · [[#3.5 Disguised quadratics|3.5]]

## 3.1 Solving by factorising

> [!sec]- Read 3.1
> A **quadratic** has the form $ax^2 + bx + c$ with $a \ne 0$. If $ax^2 + bx + c = 0$ factorises as $(px + q)(rx + s) = 0$, then one bracket is zero, so $x = -\frac qp$ or $x = -\frac sr$. To factorise $ax^2 + bx + c$, find two numbers with product $ac$ and sum $b$, split the middle term and factor in pairs.
>
> > [!example] Solve $6x^2 + x - 2 = 0$
> > $ac = -12$; $4 \times (-3) = -12$ and $4 - 3 = 1$. So $6x^2 + 4x - 3x - 2 = 2x(3x + 2) - (3x + 2) = (2x - 1)(3x + 2)$. Roots $x = \frac12$, $x = -\frac23$.
>
> Factorising uses the fact that if $AB = 0$ then $A = 0$ or $B = 0$. So the equation must be **rearranged to $= 0$ first**: from $x^2 = 5x$, dividing by $x$ loses the root $x = 0$; instead $x(x - 5) = 0$. The same split-the-middle method handles harder coefficients:
>
> > [!example] Solve $6x^2 - x - 15 = 0$
> > $ac = -90$; $-10$ and $9$ multiply to $-90$ and add to $-1$. $6x^2 - 10x + 9x - 15 = 2x(3x - 5) + 3(3x - 5) = (2x + 3)(3x - 5)$. So $x = -\frac32$ or $\frac53$.


## 3.2 Completing the square

> [!sec]- Read 3.2
> **Completing the square** rewrites $x^2 + bx + c$ as $\left(x + \frac b2\right)^2 + c - \frac{b^2}4$. For $ax^2 + bx + c$, take out $a$ from the $x$ terms first:
> $$2x^2 - 12x + 7 = 2(x^2 - 6x) + 7 = 2(x - 3)^2 - 18 + 7 = 2(x - 3)^2 - 11.$$
> The completed square $a(x - p)^2 + q$ shows the **vertex** (turning point) $(p, q)$ and the **line of symmetry** $x = p$. If $a > 0$ the vertex is a minimum, if $a < 0$ a maximum.
>
> Completing the square rewrites $x^2 + bx + c = \left(x + \frac b2\right)^2 - \frac{b^2}{4} + c$. With $a \ne 1$, take $a$ out of the $x$ terms first. The form $a(x + p)^2 + q$ tells you everything about the graph: the vertex is $(-p, q)$, and the minimum (if $a > 0$) or maximum value is $q$.
>
> > [!example] Write $2x^2 - 12x + 7$ in completed-square form
> > $2(x^2 - 6x) + 7 = 2[(x - 3)^2 - 9] + 7 = 2(x - 3)^2 - 11$. Minimum $-11$ at $x = 3$.
>
> Completing the square on $ax^2 + bx + c = 0$ in general *is* the derivation of the quadratic formula.


## 3.3 The quadratic formula and the discriminant

> [!sec]- Read 3.3
> Completing the square on $ax^2 + bx + c = 0$ gives the **quadratic formula**
> $$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.$$
> The **discriminant** $\Delta = b^2 - 4ac$ decides the number of real roots:
> - $\Delta > 0$: two distinct real roots (graph crosses the $x$-axis twice);
> - $\Delta = 0$: one repeated root (graph touches the axis);
> - $\Delta < 0$: no real roots (graph misses the axis).
>
> > [!example] For which $k$ does $x^2 + kx + 9 = 0$ have equal roots?
> > $\Delta = k^2 - 36 = 0$, so $k = \pm 6$.
>
> $x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$. The **discriminant** $\Delta = b^2 - 4ac$ decides the number of real roots: $\Delta > 0$ two, $\Delta = 0$ one repeated root (the graph touches the axis), $\Delta < 0$ none. Many questions give an unknown constant $k$ and ask when there are two/one/no roots: form $\Delta$ in terms of $k$ and solve the resulting inequality.
>
> > [!example] Find $k$ such that $kx^2 + 4x + (k - 3) = 0$ has equal roots
> > $\Delta = 16 - 4k(k - 3) = 0 \Rightarrow k^2 - 3k - 4 = 0 \Rightarrow (k - 4)(k + 1) = 0$, so $k = 4$ or $k = -1$. (Also need $k \ne 0$, or it is not a quadratic.)


## 3.4 Graphs of quadratics

> [!sec]- Read 3.4
> To sketch $y = ax^2 + bx + c$: the shape is ∪ if $a > 0$ and ∩ if $a < 0$; the $y$-intercept is $c$; the $x$-intercepts are the real roots; the vertex comes from completing the square. Label all of these on the sketch.
>
> To sketch $y = ax^2 + bx + c$: shape from the sign of $a$ (∪ or ∩), $y$-intercept $c$, roots from factorising or the formula, vertex from completing the square, and the line of symmetry $x = -\frac{b}{2a}$ midway between the roots. Label every intercept and the vertex with coordinates.
>
> > [!example] Sketch $y = -x^2 + 2x + 8$
> > ∩ shape; $y$-intercept $8$; $-(x^2 - 2x - 8) = -(x - 4)(x + 2)$, roots $-2$ and $4$; vertex at $x = 1$, $y = 9$.


## 3.5 Disguised quadratics

> [!sec]- Read 3.5
> Equations such as $x^4 - 5x^2 + 4 = 0$ or $2^{2x} - 6 \cdot 2^x + 8 = 0$ are **quadratics in disguise**. Substitute $u = x^2$ or $u = 2^x$, solve for $u$, then go back to $x$ and reject impossible values (e.g. $2^x$ can't be negative).
>
> Any equation of the form $a(f)^2 + b(f) + c = 0$ is a quadratic in $f$: substitute $u = f$, solve, then go back. Remember to **check each value of $u$ is possible** (e.g. $u = x^2$ cannot be negative, $u = 2^x$ must be positive, $u = \sqrt x$ cannot be negative).
>
> > [!example] Solve $x^4 - 5x^2 - 36 = 0$
> > $u = x^2$: $u^2 - 5u - 36 = (u - 9)(u + 4) = 0$, so $u = 9$ or $u = -4$. $x^2 = -4$ has no real solution, so $x = \pm 3$.
>
> > [!example] Solve $2x - 7\sqrt x + 3 = 0$
> > $u = \sqrt x$: $2u^2 - 7u + 3 = (2u - 1)(u - 3) = 0$, $u = \frac12$ or $3$, so $x = \frac14$ or $9$.

## Key Terms

[[03 Definitions#Quadratic|quadratic]], [[03 Definitions#Root|root]], [[03 Definitions#Completing the square|completing the square]], [[03 Definitions#Vertex|vertex]], [[03 Definitions#Line of symmetry|line of symmetry]], [[03 Definitions#Discriminant|discriminant]], [[03 Definitions#Quadratic formula|quadratic formula]], [[03 Definitions#Repeated root|repeated root]]

## Summary

A quadratic can be solved by factorising, completing the square or the formula; its discriminant counts the roots and its vertex comes from the completed square.

---
Worked problems are in [[03 Practice Questions]] and the chapter paper is [[03 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 3})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
