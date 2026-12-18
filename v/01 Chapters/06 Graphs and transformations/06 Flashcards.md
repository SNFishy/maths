---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 6
page: "flashcards"
tags: ["oc/ch06", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] **Flashcards** [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Flashcards|◀ 5]] [[07 Flashcards|7 ▶]]

# 6 · Flashcards

> [!lede]
> 38 flashcards for chapter 6. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch06/definitions
Define: Asymptote::A line that a curve approaches more and more closely but never meets.
Define: Translation::A transformation that slides a graph without changing its shape, described by a column vector.
Define: Stretch::A transformation that scales a graph in one direction by a scale factor.
Define: Reflection::A transformation that flips a graph in a line such as an axis.
Define: Proportional::$y \propto x$ means $y = kx$ for a constant $k$.
Define: Inversely proportional::$y \propto \frac1x$ means $y = \frac kx$ for a constant $k$.

## Name the term
#flashcards/oc/ch06/terms
Which term means: A line that a curve approaches more and more closely but never meets.::Asymptote
Which term means: A transformation that slides a graph without changing its shape, described by a column vector.::Translation
Which term means: A transformation that scales a graph in one direction by a scale factor.::Stretch
Which term means: A transformation that flips a graph in a line such as an axis.::Reflection
Which term means: $y \propto x$ means $y = kx$ for a constant $k$.::Proportional
Which term means: $y \propto \frac1x$ means $y = \frac kx$ for a constant $k$.::Inversely proportional

## Equations
#flashcards/oc/ch06/equations
Write the equation for: Translations::$y = f(x - a) + b$
In $y = f(x - a) + b$, what does each symbol mean?::the graph of $y = f(x)$ moves by $\begin{pmatrix}a\\b\end{pmatrix}$.
When do you use: Translations?::Use it to place a known graph, e.g. $(x - 2)^2 + 1$ is $x^2$ moved right 2, up 1.
Write the equation for: Stretches::$y = a f(x), \qquad y = f(bx)$
In $y = a f(x), \qquad y = f(bx)$, what does each symbol mean?::$a$ stretches parallel to the $y$-axis and $\frac1b$ parallel to the $x$-axis.
When do you use: Stretches?::Use it to describe and sketch scaled graphs.

## Key facts
#flashcards/oc/ch06/facts
Describe $y = f(x) - 4$.::Translation by $\begin{pmatrix}0\\-4\end{pmatrix}$.
Describe $y = f(x - 3)$.::Translation by $\begin{pmatrix}3\\0\end{pmatrix}$.
Describe $y = f(3x)$.::Stretch parallel to the $x$-axis, scale factor $\frac13$.
Describe $y = f(-x)$.::Reflection in the $y$-axis.
What are the asymptotes of $y = \frac{1}{x - 2} + 3$?::$x = 2$ and $y = 3$.

## Explain why
#flashcards/oc/ch06/why
Why does $f(x + a)$ move the graph left?::The new function takes at $x$ the value $f$ had at $x + a$. So each feature appears $a$ units earlier, i.e. to the left.
Why can sketching two graphs tell you how many solutions an equation has?::Each solution of $f(x) = g(x)$ is an $x$ where the curves have the same height, which is an intersection. Counting crossings counts solutions.

## True or false
#flashcards/oc/ch06/truefalse
True or false: $y = -f(x)$ reflects the graph in the $y$-axis.::False. It reflects in the $x$-axis.
True or false: $y = \frac1x$ has asymptotes $x = 0$ and $y = 0$.::True. It never meets either axis.
True or false: $y = 3f(x)$ triples every $y$-coordinate.::True. Vertical stretch, factor 3.
True or false: $y = f(x) + 2$ moves the graph right by 2.::False. It moves up by 2.

## Quick questions
#flashcards/oc/ch06/mcq
The point $(4, 6)$ lies on $y = f(x)$. Which point lies on $y = f(2x)$?::$(2, 6)$ (Horizontal stretch by $\frac12$.)
How many solutions does $x^2 = \frac1x$ have?::1 (The ∪ meets the reciprocal curve only in the first quadrant.)

## Cause and effect
#flashcards/oc/ch06/cause
What does this lead to: Adding a constant outside $f$?::The graph moves vertically
What does this lead to: Adding a constant inside the bracket?::The graph moves horizontally the opposite way
What does this lead to: Multiplying $x$ by $a$?::Horizontal stretch by $\frac1a$
What does this lead to: Replacing $x$ by $-x$?::Reflection in the $y$-axis

## Common mistakes
#flashcards/oc/ch06/mistakes
What is wrong with: "$y = f(x - 2)$ moves the graph 2 units left."::It moves 2 units right.
What is wrong with: "$y = f(2x)$ is a stretch with scale factor 2 parallel to the $x$-axis."::The scale factor is $\frac12$.

## Sequences
#flashcards/oc/ch06/order
Put in order: Sketching $y = 2f(x - 1) + 3$ from $y = f(x)$::Translate right by 1 → Stretch vertically by scale factor 2 → Translate up by 3 → Label the new intercepts and asymptotes

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
