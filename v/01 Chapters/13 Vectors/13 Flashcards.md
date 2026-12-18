---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 13
page: "flashcards"
tags: ["oc/ch13", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> [[13 Source Notes|Source]] [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] **Flashcards** [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Flashcards|◀ 12]] [[14 Flashcards|14 ▶]]

# 13 · Flashcards

> [!lede]
> 42 flashcards for chapter 13. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch13/definitions
Define: Vector::A quantity with both magnitude and direction.
Define: Scalar::A quantity with magnitude only.
Define: Magnitude::The length of a vector, $|\mathbf a| = \sqrt{x^2 + y^2 + z^2}$.
Define: Unit vector::A vector of magnitude 1, $\hat{\mathbf a} = \mathbf a/|\mathbf a|$.
Define: Position vector::The vector $\overrightarrow{OA}$ from the origin to a point $A$.
Define: Collinear::Lying on one straight line.

## Name the term
#flashcards/oc/ch13/terms
Which term means: A quantity with both magnitude and direction.::Vector
Which term means: A quantity with magnitude only.::Scalar
Which term means: The length of a vector, $|\mathbf a| = \sqrt{x^2 + y^2 + z^2}$.::Magnitude
Which term means: A vector of magnitude 1, $\hat{\mathbf a} = \mathbf a/|\mathbf a|$.::Unit vector
Which term means: The vector $\overrightarrow{OA}$ from the origin to a point $A$.::Position vector
Which term means: Lying on one straight line.::Collinear

## Equations
#flashcards/oc/ch13/equations
Write the equation for: Magnitude::$|x\mathbf i + y\mathbf j + z\mathbf k| = \sqrt{x^2 + y^2 + z^2}$
In $|x\mathbf i + y\mathbf j + z\mathbf k| = \sqrt{x^2 + y^2 + z^2}$, what does each symbol mean?::$x, y, z$ are components.
When do you use: Magnitude?::Use it for lengths and distances.
Write the equation for: Vector between points::$\overrightarrow{AB} = \mathbf b - \mathbf a$
In $\overrightarrow{AB} = \mathbf b - \mathbf a$, what does each symbol mean?::$\mathbf a, \mathbf b$ are position vectors.
When do you use: Vector between points?::Use it to find displacements, then distances.
Write the equation for: Midpoint::$\mathbf m = \tfrac12(\mathbf a + \mathbf b)$
In $\mathbf m = \tfrac12(\mathbf a + \mathbf b)$, what does each symbol mean?::$M$ is the midpoint of $AB$.
When do you use: Midpoint?::Use it in geometry problems.

## Key facts
#flashcards/oc/ch13/facts
$|3\mathbf i - 4\mathbf j|$?::5.
Unit vector along $(6, 8)$?::$(0.6, 0.8)$.
$\overrightarrow{AB}$ for $A(1, 2)$, $B(4, -2)$?::$(3, -4)$.
Test for parallel vectors?::One is a scalar multiple of the other.
Midpoint of $\mathbf a$ and $\mathbf b$?::$\frac12(\mathbf a + \mathbf b)$.
Speed from velocity $\mathbf v$?::$|\mathbf v|$.

## Explain why
#flashcards/oc/ch13/why
Why can you compare coefficients when $\lambda\mathbf a + \mu\mathbf b = \mathbf 0$?::If $\mathbf a$ and $\mathbf b$ are not parallel, neither can cancel a multiple of the other, so the only way the sum is zero is $\lambda = \mu = 0$.
Why is $\overrightarrow{AB} = \mathbf b - \mathbf a$?::Going from $A$ to $B$ is the same as going from $A$ back to $O$ ($-\mathbf a$) then from $O$ to $B$ ($\mathbf b$).

## True or false
#flashcards/oc/ch13/truefalse
True or false: $|\mathbf a + \mathbf b| = |\mathbf a| + |\mathbf b|$ always.::False. Only when they point the same way; in general $\le$.
True or false: $-\mathbf a$ has the same magnitude as $\mathbf a$.::True. It just reverses direction.
True or false: Velocity is a scalar.::False. Speed is the scalar; velocity is a vector.
True or false: A unit vector has magnitude 1.::True. By definition.

## Quick questions
#flashcards/oc/ch13/mcq
The magnitude of $2\mathbf i - \mathbf j + 2\mathbf k$ is::$3$ ($\sqrt{4 + 1 + 4}$.)
Which is parallel to $\begin{pmatrix}2\\-3\end{pmatrix}$?::$\begin{pmatrix}-4\\6\end{pmatrix}$ ($-2\times(2, -3)$.)

## Cause and effect
#flashcards/oc/ch13/cause
What does this lead to: $\overrightarrow{AC} = 3\overrightarrow{AB}$?::$A$, $B$, $C$ are collinear
What does this lead to: Multiplying by a negative scalar?::The direction reverses
What does this lead to: Dividing a vector by its magnitude?::A unit vector results
What does this lead to: $\lambda\mathbf a = \mu\mathbf b$ with $\mathbf a, \mathbf b$ non-parallel?::$\lambda = \mu = 0$

## Common mistakes
#flashcards/oc/ch13/mistakes
What is wrong with: "$|(3, 4)| = 7$."::Magnitude is $\sqrt{9 + 16} = 5$.
What is wrong with: "$\overrightarrow{AB} = \mathbf a - \mathbf b$."::It is $\mathbf b - \mathbf a$.

## Sequences
#flashcards/oc/ch13/order
Put in order: Showing three points are collinear::Write down the position vectors → Find $\overrightarrow{AB}$ → Find $\overrightarrow{AC}$ → Show one is a scalar multiple of the other → Note they share point $A$, so they are collinear

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
