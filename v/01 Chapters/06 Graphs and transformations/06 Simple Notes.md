---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "simple"
tags: ["oc/ch06", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] **Simple** [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Simple Notes|◀ 5]] [[07 Simple Notes|7 ▶]]

# 6 · Graphs and transformations (simple)

> [!lede]
> Chapter 6 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 6})
```

> [!oneline] In one sentence
> Outside the function acts on $y$ as you'd expect; inside the bracket acts on $x$ the opposite way.

## What this chapter is about
Knowing the shapes of standard graphs, and how a formula change moves them, lets you sketch almost anything quickly and see how many solutions an equation has without solving it.

## The ideas in plain words
### 6.1 Standard graphs
Learn the basic shapes: $y = x^2$, $y = x^3$, $y = \frac1x$ and $y = \frac{1}{x^2}$ (with asymptotes along the axes), $y = \sqrt x$. An **asymptote** is a line the curve gets closer and closer to but never reaches.

### 6.2 Translations
$y = f(x) + a$ moves the graph **up** by $a$. $y = f(x + a)$ moves it **left** by $a$ (the "opposite of what it looks like" rule, because $x$ has to be $a$ smaller to give the same output).

### 6.3 Stretches and reflections
$y = af(x)$ stretches vertically by factor $a$. $y = f(ax)$ stretches horizontally by factor $\frac1a$ (squashes it). $y = -f(x)$ reflects in the $x$-axis and $y = f(-x)$ reflects in the $y$-axis.

### 6.4 Combining transformations
Changes **outside** the function act on $y$ in the order you would calculate them. Changes **inside** act on $x$, in the reverse order. Track a few key points (roots, turning points, intercepts) through each step.

### 6.5 Intersections
The number of solutions to $f(x) = g(x)$ is the number of times the two graphs cross. Sketching both is often the fastest way to answer "how many roots".

## Worked example
> [!example] The curve $y = x^2$ is transformed to $y = (x - 3)^2 + 2$
> Inside: $x - 3$ moves it right $3$. Outside: $+2$ moves it up $2$. The vertex $(0, 0)$ goes to $(3, 2)$.

> [!example] How many solutions does $\frac1x = x^2 - 4$ have?
> Sketch both: the parabola dips to $-4$ and crosses the hyperbola once in the first quadrant and twice in the third. So there are $3$ solutions.

## How exams test it
- Given a sketch of $y = f(x)$, draw $y = f(2x)$ or $y = f(x) - 3$ and state the new coordinates of marked points and asymptotes.
- Describe a transformation fully: "a translation by vector $\binom{3}{0}$", "a stretch parallel to the $y$-axis, scale factor $2$".
- Use a sketch to justify the number of roots.

## Quick summary

### Transformations (6.2–6.3)
- $f(x) + a$ up; $f(x + a)$ left ([[06 Definitions#Translation|translation]]).
- $af(x)$ stretch $\times a$ vertically; $f(ax)$ stretch $\times\frac1a$ horizontally ([[06 Definitions#Stretch|stretch]]).
- $-f(x)$ reflect in $x$-axis; $f(-x)$ reflect in $y$-axis.

### Standard graphs (6.1)
- Reciprocal graphs have [[06 Definitions#Asymptote|asymptotes]].

### Common mistakes
- $f(x + 2)$ moves right (it moves left).
- $f(2x)$ stretches by 2 (it's by $\frac12$).

### Links to related chapters
- [[14 Simple Notes|14 · Functions and modulus]]: composite and inverse functions, modulus graphs.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 6})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
