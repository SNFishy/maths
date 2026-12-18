---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 14
page: "flashcards"
tags: ["oc/ch14", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] **Flashcards** [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Flashcards|◀ 13]] [[15 Flashcards|15 ▶]]

# 14 · Flashcards

> [!lede]
> 44 flashcards for chapter 14. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch14/definitions
Define: Function::A rule assigning exactly one output to each input in its domain.
Define: Domain::The set of allowed inputs of a function.
Define: Range::The set of outputs of a function.
Define: One-to-one function::A function where different inputs give different outputs.
Define: Composite function::$fg(x) = f(g(x))$.
Define: Inverse function::The function $f^{-1}$ that undoes $f$, so $f^{-1}(f(x)) = x$.
Define: Modulus::$|x|$, the non-negative size of $x$.

## Name the term
#flashcards/oc/ch14/terms
Which term means: A rule assigning exactly one output to each input in its domain.::Function
Which term means: The set of allowed inputs of a function.::Domain
Which term means: The set of outputs of a function.::Range
Which term means: A function where different inputs give different outputs.::One-to-one function
Which term means: $fg(x) = f(g(x))$.::Composite function
Which term means: The function $f^{-1}$ that undoes $f$, so $f^{-1}(f(x)) = x$.::Inverse function
Which term means: $|x|$, the non-negative size of $x$.::Modulus

## Equations
#flashcards/oc/ch14/equations
Write the equation for: Composite function::$fg(x) = f\big(g(x)\big)$
In $fg(x) = f\big(g(x)\big)$, what does each symbol mean?::$g$ is applied first.
When do you use: Composite function?::Use it to build functions from simpler ones.
Write the equation for: Inverse property::$f^{-1}\big(f(x)\big) = x, \quad f\big(f^{-1}(x)\big) = x$
In $f^{-1}\big(f(x)\big) = x, \quad f\big(f^{-1}(x)\big) = x$, what does each symbol mean?::$f$ is one-to-one.
When do you use: Inverse property?::Use it to check an inverse.
Write the equation for: Modulus inequality::$|x - a| < b \iff a - b < x < a + b$
In $|x - a| < b \iff a - b < x < a + b$, what does each symbol mean?::$b > 0$.
When do you use: Modulus inequality?::Use it to solve modulus inequalities quickly.

## Key facts
#flashcards/oc/ch14/facts
$f(x) = 3x - 2$: $f^{-1}(x)$?::$\frac{x + 2}{3}$.
$fg(x)$ means?::$f(g(x))$, $g$ first.
Range of $x^2 + 1$ on $\mathbb R$?::$f(x) \ge 1$.
Graph of $f^{-1}$?::Reflection of $f$ in $y = x$.
Solve $|x| = 4$.::$x = \pm4$.
$|x - 2| < 3$ means?::$-1 < x < 5$.

## Explain why
#flashcards/oc/ch14/why
Why must a function be one-to-one to have an inverse?::If two inputs gave the same output, the inverse would have to send that output back to two values, which is not a function.
Why do domain and range swap for an inverse?::The inverse takes the outputs of $f$ as its inputs and returns the inputs of $f$ as its outputs.

## True or false
#flashcards/oc/ch14/truefalse
True or false: $fg$ and $gf$ are always equal.::False. Order matters in general.
True or false: $\sqrt{x^2} = |x|$.::True. The square root is non-negative.
True or false: The range of $f^{-1}$ is the domain of $f$.::True. They swap.
True or false: $|a + b| = |a| + |b|$ for all $a, b$.::False. $|1 + (-1)| = 0 \ne 2$.

## Quick questions
#flashcards/oc/ch14/mcq
$f(x) = x + 3$, $g(x) = 2x$. Find $gf(1)$.::$8$ ($f(1) = 4$, $g(4) = 8$.)
Which function has an inverse?::$f(x) = x^3$, $x \in \mathbb R$ (Only $x^3$ is one-to-one on $\mathbb R$.)

## Cause and effect
#flashcards/oc/ch14/cause
What does this lead to: A function is many-to-one?::It has no inverse unless the domain is restricted
What does this lead to: Reflecting $f$ in $y = x$?::The graph of $f^{-1}$
What does this lead to: Range of $g$ outside the domain of $f$?::$fg$ is not defined
What does this lead to: Squaring both sides of a modulus equation?::Extra solutions may need rejecting

## Common mistakes
#flashcards/oc/ch14/mistakes
What is wrong with: "$f^{-1}(x) = \frac{1}{f(x)}$."::The inverse undoes $f$; $\frac1{f(x)}$ is the reciprocal.
What is wrong with: "$fg(x) = f(x)g(x)$."::Composition is $f(g(x))$, not a product.

## Sequences
#flashcards/oc/ch14/order
Put in order: Finding an inverse function::Write $y = f(x)$ → Rearrange to make $x$ the subject → Swap $x$ and $y$ → Write $f^{-1}(x) = \ldots$ → State the domain as the range of $f$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
