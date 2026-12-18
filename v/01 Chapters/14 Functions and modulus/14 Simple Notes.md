---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "simple"
tags: ["oc/ch14", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] **Simple** [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Simple Notes|◀ 13]] [[15 Simple Notes|15 ▶]]

# 14 · Functions and modulus (simple)

> [!lede]
> Chapter 14 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

> [!oneline] In one sentence
> $fg$ means do $g$ first; invert by swapping $x$ and $y$; modulus equations split into two cases that must be checked.

## What this chapter is about
A function is a rule that turns each input into exactly one output. This chapter is about combining functions, undoing them (inverses) and the modulus function $|x|$, which makes everything positive.

## The ideas in plain words
### 14.1 Functions, domain and range
The **domain** is the set of allowed inputs; the **range** is the set of outputs you can get. Restrictions come from things you cannot do: divide by zero, square-root a negative, take the log of zero or a negative. Find the range from a sketch, not from algebra alone.

### 14.2 Composite functions
$fg(x)$ means "do $g$ first, then $f$". Work from the inside out. In general $fg \ne gf$.

### 14.3 Inverse functions
$f^{-1}$ undoes $f$. To find it, write $y = f(x)$, swap to make $x$ the subject, then rename. Only **one-to-one** functions have inverses, which is why domains are sometimes restricted. The graph of $f^{-1}$ is the reflection of $f$ in the line $y = x$, and the domain of $f^{-1}$ is the range of $f$.

### 14.4 Modulus
$|x|$ is the size of $x$, ignoring the sign. To sketch $y = |f(x)|$, reflect any part below the $x$-axis upwards. To sketch $y = f(|x|)$, keep the right half and mirror it in the $y$-axis. To solve $|f(x)| = g(x)$, solve $f(x) = g(x)$ and $f(x) = -g(x)$, then **check** each answer in the original.

## Worked example
> [!example] $f(x) = 2x + 3$, $g(x) = x^2$. Find $fg(2)$, $gf(2)$ and $f^{-1}(x)$.
> $fg(2) = f(4) = 11$; $gf(2) = g(7) = 49$.
> $y = 2x + 3 \Rightarrow x = \frac{y - 3}{2}$, so $f^{-1}(x) = \frac{x - 3}{2}$.

> [!example] Solve $|2x - 1| = x + 4$
> $2x - 1 = x + 4$ gives $x = 5$. $2x - 1 = -(x + 4)$ gives $x = -1$. Both check: $|9| = 9$ and $|-3| = 3$.

## How exams test it
- State the range of $f$ and the domain of $f^{-1}$.
- Solve $fg(x) =$ a value, then reject answers outside the domain.
- Sketch $y = |f(x)|$ and use it to count solutions of an equation.

## Quick summary

### Basics (14.1)
- [[14 Definitions#Domain|Domain]] = allowed inputs; [[14 Definitions#Range|range]] = outputs.

### Composite and inverse (14.2–14.3)
- $fg(x) = f(g(x))$.
- [[14 Definitions#Inverse function|Inverse]] exists only if one-to-one; reflect in $y = x$; domain and range swap.

### Modulus (14.4)
- $|f(x)|$: flip negative parts up. $f(|x|)$: mirror the right half.
- Two cases, then check.

### Common mistakes
- Doing $fg$ in the wrong order.
- Not checking modulus solutions.

### Links to related chapters
- [[06 Simple Notes|06 · Graphs and transformations]]: transforming graphs.
- [[16 Simple Notes|16 · Radians and trigonometric identities]]: inverse trig functions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
