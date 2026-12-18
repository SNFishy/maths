---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 19
page: "flashcards"
tags: ["oc/ch19", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] **Flashcards** [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Flashcards|◀ 18]] [[20 Flashcards|20 ▶]]

# 19 · Flashcards

> [!lede]
> 42 flashcards for chapter 19. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch19/definitions
Define: Parametric equations::Equations $x = f(t)$, $y = g(t)$ giving a curve in terms of a parameter $t$.
Define: Change of sign::If continuous $f$ changes sign on $[a, b]$, there is a root in between.
Define: Fixed-point iteration::Solving $x = g(x)$ by repeating $x_{n+1} = g(x_n)$.
Define: Newton–Raphson method::The iteration $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$.
Define: Trapezium rule::Approximating an integral by the sum of trapezium areas under the curve.
Define: Cobweb diagram::A diagram of an oscillating convergent or divergent iteration.

## Name the term
#flashcards/oc/ch19/terms
Which term means: Equations $x = f(t)$, $y = g(t)$ giving a curve in terms of a parameter $t$.::Parametric equations
Which term means: If continuous $f$ changes sign on $[a, b]$, there is a root in between.::Change of sign
Which term means: Solving $x = g(x)$ by repeating $x_{n+1} = g(x_n)$.::Fixed-point iteration
Which term means: The iteration $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$.::Newton–Raphson method
Which term means: Approximating an integral by the sum of trapezium areas under the curve.::Trapezium rule
Which term means: A diagram of an oscillating convergent or divergent iteration.::Cobweb diagram

## Equations
#flashcards/oc/ch19/equations
Write the equation for: Parametric derivative::$\frac{dy}{dx} = \frac{dy/dt}{dx/dt}$
In $\frac{dy}{dx} = \frac{dy/dt}{dx/dt}$, what does each symbol mean?::$\frac{dx}{dt} \ne 0$.
When do you use: Parametric derivative?::Use to find gradients of parametric curves.
Write the equation for: Newton–Raphson::$x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$
In $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$, what does each symbol mean?::$f'(x_n) \ne 0$.
When do you use: Newton–Raphson?::Use to approximate a root quickly.
Write the equation for: Trapezium rule::$\int_a^b y\,dx \approx \frac h2\Big[y_0 + 2(y_1 + \cdots + y_{n-1}) + y_n\Big]$
In $\int_a^b y\,dx \approx \frac h2\Big[y_0 + 2(y_1 + \cdots + y_{n-1}) + y_n\Big]$, what does each symbol mean?::$h = \frac{b - a}{n}$.
When do you use: Trapezium rule?::Use to estimate integrals.

## Key facts
#flashcards/oc/ch19/facts
$x = t^2$, $y = 2t$: $\frac{dy}{dx}$?::$\frac1t$.
$x = 2\cos t$, $y = 2\sin t$: Cartesian?::$x^2 + y^2 = 4$.
Convergence condition for $x = g(x)$?::$|g'(\alpha)| < 1$.
Newton–Raphson fails when?::$f'(x_n) \approx 0$.
Trapezium rule on a convex curve?::Overestimates.
Strip width with 4 strips on $[0, 2]$?::0.5.

## Explain why
#flashcards/oc/ch19/why
Why does the trapezium rule overestimate for a convex curve?::The curve bends below each straight chord, so the trapezia include extra area above the curve.
Why can a change of sign fail to show a root?::The function may be discontinuous, like $\frac1x$, jumping from negative to positive without crossing zero.

## True or false
#flashcards/oc/ch19/truefalse
True or false: If $f(1) < 0$ and $f(2) > 0$ there must be a root in $(1, 2)$.::False. Only if $f$ is continuous.
True or false: More strips make the trapezium rule more accurate.::True. The error shrinks as $h$ shrinks.
True or false: Newton–Raphson always converges.::False. It can diverge or jump to another root.
True or false: $x = \cos t$, $y = \sin t$ traces a unit circle.::True. $x^2 + y^2 = 1$.

## Quick questions
#flashcards/oc/ch19/mcq
For $x = t^3$, $y = t^2$, $\frac{dy}{dx}$ at $t = 2$ is::$\frac13$ ($\frac{2t}{3t^2} = \frac{2}{3t}$.)
One Newton–Raphson step for $x^2 - 5 = 0$ from $x_0 = 2$ gives::$2.25$ ($2 - \frac{-1}{4}$.)

## Cause and effect
#flashcards/oc/ch19/cause
What does this lead to: $|g'(\alpha)| < 1$?::The iteration converges
What does this lead to: $-1 < g'(\alpha) < 0$?::The iteration oscillates in a cobweb
What does this lead to: Concave curve?::The trapezium rule underestimates
What does this lead to: Starting Newton–Raphson near a turning point?::The next estimate may be far away

## Common mistakes
#flashcards/oc/ch19/mistakes
What is wrong with: "$\frac{dy}{dx} = \frac{dx/dt}{dy/dt}$."::It is $\frac{dy/dt}{dx/dt}$.
What is wrong with: "Trapezium rule with $n$ strips uses $n$ $y$-values."::It uses $n + 1$ ordinates.

## Sequences
#flashcards/oc/ch19/order
Put in order: Using the trapezium rule::Find the strip width $h = \frac{b - a}{n}$ → List the $x$-values → Work out the $y$-values → Add ends plus twice the middles → Multiply by $\frac h2$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
