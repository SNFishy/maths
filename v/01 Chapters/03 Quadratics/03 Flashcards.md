---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 3
page: "flashcards"
tags: ["oc/ch03", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] **Flashcards** [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Flashcards|◀ 2]] [[04 Flashcards|4 ▶]]

# 3 · Flashcards

> [!lede]
> 55 flashcards for chapter 3. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch03/definitions
Define: Quadratic::An expression $ax^2 + bx + c$ with $a \ne 0$.
Define: Root::A value of $x$ that makes an expression equal to zero.
Define: Completing the square::Writing a quadratic as $a(x - p)^2 + q$.
Define: Vertex::The turning point of a parabola, at $(p, q)$ when $y = a(x - p)^2 + q$.
Define: Line of symmetry::The vertical line $x = p$ through the vertex of a parabola.
Define: Discriminant::$b^2 - 4ac$, whose sign gives the number of real roots of $ax^2 + bx + c = 0$.
Define: Quadratic formula::$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$, the roots of $ax^2 + bx + c = 0$.
Define: Repeated root::A root that occurs twice, when the discriminant is zero; the graph touches the $x$-axis.

## Name the term
#flashcards/oc/ch03/terms
Which term means: An expression $ax^2 + bx + c$ with $a \ne 0$.::Quadratic
Which term means: A value of $x$ that makes an expression equal to zero.::Root
Which term means: Writing a quadratic as $a(x - p)^2 + q$.::Completing the square
Which term means: The turning point of a parabola, at $(p, q)$ when $y = a(x - p)^2 + q$.::Vertex
Which term means: The vertical line $x = p$ through the vertex of a parabola.::Line of symmetry
Which term means: $b^2 - 4ac$, whose sign gives the number of real roots of $ax^2 + bx + c = 0$.::Discriminant
Which term means: $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$, the roots of $ax^2 + bx + c = 0$.::Quadratic formula
Which term means: A root that occurs twice, when the discriminant is zero; the graph touches the $x$-axis.::Repeated root

## Equations
#flashcards/oc/ch03/equations
Write the equation for: Quadratic formula::$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$
In $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$, what does each symbol mean?::$a, b, c$ are the coefficients of $ax^2 + bx + c = 0$.
When do you use: Quadratic formula?::Use it when the quadratic does not factorise.
Write the equation for: Discriminant::$\Delta = b^2 - 4ac$
In $\Delta = b^2 - 4ac$, what does each symbol mean?::$a, b, c$ are the coefficients.
When do you use: Discriminant?::Use it to find how many real roots there are, or the values of $k$ giving equal, real or no roots.
Write the equation for: Completed square form::$ax^2 + bx + c = a\left(x + \frac{b}{2a}\right)^2 + c - \frac{b^2}{4a}$
In $ax^2 + bx + c = a\left(x + \frac{b}{2a}\right)^2 + c - \frac{b^2}{4a}$, what does each symbol mean?::$a \ne 0$.
When do you use: Completed square form?::Use it to find the vertex and line of symmetry, and to prove a quadratic is always positive.
Write the equation for: Sum and product of roots::$\alpha + \beta = -\frac ba, \qquad \alpha\beta = \frac ca$
In $\alpha + \beta = -\frac ba, \qquad \alpha\beta = \frac ca$, what does each symbol mean?::$\alpha, \beta$ are the roots.
When do you use: Sum and product of roots?::Use it to check roots or build a quadratic with given roots.

## Key facts
#flashcards/oc/ch03/facts
What is the discriminant of $2x^2 - 3x + 5$?::$9 - 40 = -31$, so no real roots.
What is the vertex of $y = (x + 2)^2 - 7$?::$(-2, -7)$, a minimum.
When does a quadratic have equal roots?::When $b^2 - 4ac = 0$.
How do you solve $x^4 - 10x^2 + 9 = 0$?::Let $u = x^2$: $(u-1)(u-9) = 0$, so $x = \pm1, \pm3$.
Complete the square: $x^2 + 8x + 3$.::$(x + 4)^2 - 13$.
What is the $y$-intercept of $y = ax^2 + bx + c$?::$c$.
What shape is $y = -x^2 + 4$?::∩ (maximum at $(0, 4)$).

## Explain why
#flashcards/oc/ch03/why
Why does the sign of the discriminant decide the number of real roots?::In the formula the discriminant sits under the square root. A positive number has two square roots giving two roots, zero gives one root, and a negative number has no real square root so there are no real roots.
Why does completing the square show the minimum value of $x^2 + bx + c$?::The square $(x + b/2)^2$ is never negative and equals 0 only at $x = -b/2$. So the expression is smallest there, and the minimum value is the constant left over.

## True or false
#flashcards/oc/ch03/truefalse
True or false: A quadratic with $\Delta = 0$ touches the $x$-axis.::True. It has one repeated root.
True or false: $x^2 + 1 = 0$ has two real roots.::False. $\Delta = -4 < 0$: no real roots.
True or false: The line of symmetry of $y = x^2 - 6x$ is $x = 3$.::True. $(x - 3)^2 - 9$.
True or false: If $a < 0$, the vertex of $y = ax^2 + bx + c$ is a minimum.::False. It is a maximum.
True or false: The roots of $x^2 - 5x + 6 = 0$ add to 5.::True. Sum $= -b/a = 5$ (roots 2 and 3).
True or false: $2^{2x} - 3 \cdot 2^x + 2 = 0$ is a quadratic in $2^x$.::True. Let $u = 2^x$: $u^2 - 3u + 2 = 0$.

## Quick questions
#flashcards/oc/ch03/mcq
How many real roots does $3x^2 - 2x + 1 = 0$ have?::None ($\Delta = 4 - 12 < 0$.)
The vertex of $y = 2x^2 - 8x + 3$ is::$(2, -5)$ ($2(x - 2)^2 - 5$.)
Which values of $k$ give $x^2 + 2kx + 4k = 0$ two distinct real roots?::$k < 0$ or $k > 4$ ($4k^2 - 16k > 0$, so $k(k - 4) > 0$.)

## Cause and effect
#flashcards/oc/ch03/cause
What does this lead to: $b^2 - 4ac > 0$?::Two distinct real roots
What does this lead to: $b^2 - 4ac = 0$?::The graph touches the $x$-axis
What does this lead to: $b^2 - 4ac < 0$?::The graph does not meet the $x$-axis
What does this lead to: $a > 0$?::The vertex is a minimum
What does this lead to: $y = a(x - p)^2 + q$?::The vertex is $(p, q)$

## Common mistakes
#flashcards/oc/ch03/mistakes
What is wrong with: "$x = -b \pm \frac{\sqrt{b^2 - 4ac}}{2a}$."::The whole numerator is over $2a$: $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$.
What is wrong with: "$2x^2 + 12x + 1 = 2(x + 6)^2 - 35$."::Take out 2 first: $2(x + 3)^2 - 17$.
What is wrong with: "If $\Delta < 0$ the quadratic has one root."::It has no real roots.

## Sequences
#flashcards/oc/ch03/order
Put in order: Sketching $y = ax^2 + bx + c$::Decide ∪ or ∩ from the sign of $a$ → Mark the $y$-intercept $c$ → Find the roots from factorising or the formula → Complete the square to find the vertex → Draw the curve through these points and label them

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
