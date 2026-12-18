---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 7
page: "flashcards"
tags: ["oc/ch07", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] **Flashcards** [[07 Practice Questions|Questions]] [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Flashcards|◀ 6]] [[08 Flashcards|8 ▶]]

# 7 · Flashcards

> [!lede]
> 44 flashcards for chapter 7. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch07/definitions
Define: Gradient::The change in $y$ divided by the change in $x$ between two points on a line.
Define: Perpendicular::At right angles; for lines, gradients satisfy $m_1m_2 = -1$.
Define: Midpoint::The point halfway between two points, the average of their coordinates.
Define: Tangent to a circle::A line touching the circle at one point, perpendicular to the radius there.
Define: Chord::A line segment joining two points on a circle.
Define: Perpendicular bisector::The line at right angles to a segment through its midpoint.

## Name the term
#flashcards/oc/ch07/terms
Which term means: The change in $y$ divided by the change in $x$ between two points on a line.::Gradient
Which term means: At right angles; for lines, gradients satisfy $m_1m_2 = -1$.::Perpendicular
Which term means: The point halfway between two points, the average of their coordinates.::Midpoint
Which term means: A line touching the circle at one point, perpendicular to the radius there.::Tangent to a circle
Which term means: A line segment joining two points on a circle.::Chord
Which term means: The line at right angles to a segment through its midpoint.::Perpendicular bisector

## Equations
#flashcards/oc/ch07/equations
Write the equation for: Equation of a line::$y - y_1 = m(x - x_1)$
In $y - y_1 = m(x - x_1)$, what does each symbol mean?::$m$ is the gradient and $(x_1, y_1)$ a point on the line.
When do you use: Equation of a line?::Use it whenever you know a gradient and a point.
Write the equation for: Perpendicular gradients::$m_1 m_2 = -1$
In $m_1 m_2 = -1$, what does each symbol mean?::$m_1, m_2$ are the gradients.
When do you use: Perpendicular gradients?::Use it for normals, tangents to circles and perpendicular bisectors.
Write the equation for: Distance between two points::$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$
In $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$, what does each symbol mean?::the points are $(x_1, y_1)$ and $(x_2, y_2)$.
When do you use: Distance between two points?::Use it for lengths and radii.
Write the equation for: Circle::$(x - a)^2 + (y - b)^2 = r^2$
In $(x - a)^2 + (y - b)^2 = r^2$, what does each symbol mean?::$(a, b)$ is the centre and $r$ the radius.
When do you use: Circle?::Use it to write down or interpret any circle.

## Key facts
#flashcards/oc/ch07/facts
Gradient perpendicular to $m = \frac23$?::$-\frac32$.
Centre and radius of $(x + 1)^2 + (y - 4)^2 = 9$?::$(-1, 4)$, radius 3.
How do you find a tangent to a circle at $P$?::Radius gradient, take negative reciprocal, line through $P$.
What does the perpendicular bisector of a chord pass through?::The centre of the circle.
Midpoint of $(2, 5)$ and $(6, -1)$?::$(4, 2)$.

## Explain why
#flashcards/oc/ch07/why
Why is a tangent perpendicular to the radius?::The radius is the shortest distance from the centre to the tangent line, since every other point on the tangent is outside the circle. The shortest distance from a point to a line is along the perpendicular.
Why does substituting a line into a circle tell you whether it is a tangent?::Substitution gives a quadratic whose roots are the $x$-coordinates of intersections. A repeated root ($\Delta = 0$) means one point of contact, which is a tangent.

## True or false
#flashcards/oc/ch07/truefalse
True or false: Parallel lines have gradients that multiply to $-1$.::False. Parallel lines have equal gradients.
True or false: The angle in a semicircle is $90°$.::True. A standard circle theorem.
True or false: $x^2 + y^2 = 10$ has radius 10.::False. Radius $\sqrt{10}$.
True or false: The centre of $(x - 2)^2 + (y + 3)^2 = 4$ is $(2, -3)$.::True. Read signs carefully.

## Quick questions
#flashcards/oc/ch07/mcq
The circle $x^2 + y^2 + 4x - 10y + 20 = 0$ has radius::3 ($(x + 2)^2 + (y - 5)^2 = 9$.)
The line through $(1, 2)$ perpendicular to $y = 3x - 1$ is::$x + 3y = 7$ (Gradient $-\frac13$: $y - 2 = -\frac13(x - 1)$.)

## Cause and effect
#flashcards/oc/ch07/cause
What does this lead to: Gradients multiply to $-1$?::The lines are perpendicular
What does this lead to: A repeated root when a line meets a circle?::The line is a tangent
What does this lead to: A chord's perpendicular bisector?::Passes through the centre
What does this lead to: An angle subtended by a diameter?::Is a right angle

## Common mistakes
#flashcards/oc/ch07/mistakes
What is wrong with: "The radius of $(x-1)^2 + y^2 = 49$ is 49."::The radius is $\sqrt{49} = 7$.
What is wrong with: "The perpendicular gradient to $m = 2$ is $-2$."::It is $-\frac12$, the negative reciprocal.

## Sequences
#flashcards/oc/ch07/order
Put in order: Finding the centre and radius::Group the $x$ terms and the $y$ terms → Complete the square in $x$ → Complete the square in $y$ → Move constants to the right-hand side → Read off the centre and take the square root for the radius

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
