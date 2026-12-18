---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 11
page: "flashcards"
tags: ["oc/ch11", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] **Flashcards** [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Flashcards|◀ 10]] [[12 Flashcards|12 ▶]]

# 11 · Flashcards

> [!lede]
> 44 flashcards for chapter 11. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch11/definitions
Define: Derivative::The gradient function $f'(x) = \lim_{h\to0}\frac{f(x+h)-f(x)}{h}$.
Define: Tangent::The straight line touching a curve at a point with the same gradient as the curve there.
Define: Normal::The line through a point on a curve perpendicular to the tangent.
Define: Stationary point::A point where $f'(x) = 0$.
Define: Point of inflection::A point where the curve changes concavity, so $f''$ changes sign.
Define: Increasing function::A function with $f'(x) > 0$ on an interval.
Define: Second derivative::$f''(x)$, the rate of change of the gradient.

## Name the term
#flashcards/oc/ch11/terms
Which term means: The gradient function $f'(x) = \lim_{h\to0}\frac{f(x+h)-f(x)}{h}$.::Derivative
Which term means: The straight line touching a curve at a point with the same gradient as the curve there.::Tangent
Which term means: The line through a point on a curve perpendicular to the tangent.::Normal
Which term means: A point where $f'(x) = 0$.::Stationary point
Which term means: A point where the curve changes concavity, so $f''$ changes sign.::Point of inflection
Which term means: A function with $f'(x) > 0$ on an interval.::Increasing function
Which term means: $f''(x)$, the rate of change of the gradient.::Second derivative

## Equations
#flashcards/oc/ch11/equations
Write the equation for: Derivative from first principles::$f'(x) = \lim_{h\to0}\frac{f(x+h)-f(x)}{h}$
In $f'(x) = \lim_{h\to0}\frac{f(x+h)-f(x)}{h}$, what does each symbol mean?::$h$ is a small change in $x$.
When do you use: Derivative from first principles?::Use it to prove derivatives of simple functions.
Write the equation for: Power rule::$\frac{d}{dx}x^n = nx^{n-1}$
In $\frac{d}{dx}x^n = nx^{n-1}$, what does each symbol mean?::$n$ is any real constant.
When do you use: Power rule?::Use it on every power of $x$, including negative and fractional.
Write the equation for: Equation of a tangent::$y - f(a) = f'(a)(x - a)$
In $y - f(a) = f'(a)(x - a)$, what does each symbol mean?::$a$ is the $x$-coordinate of the point.
When do you use: Equation of a tangent?::Use it to find the tangent; replace $f'(a)$ by $-\frac{1}{f'(a)}$ for the normal.

## Key facts
#flashcards/oc/ch11/facts
$\frac{d}{dx}x^5$?::$5x^4$.
$\frac{d}{dx}\sqrt x$?::$\frac{1}{2\sqrt x}$.
$\frac{d}{dx}\frac{4}{x}$?::$-\frac{4}{x^2}$.
Gradient of normal if tangent gradient is 3?::$-\frac13$.
$f''(a) < 0$ at a stationary point means?::Maximum.
Condition for increasing function?::$f'(x) > 0$.

## Explain why
#flashcards/oc/ch11/why
Why does $\frac{f(x+h) - f(x)}{h}$ give the gradient of the tangent in the limit?::It is the gradient of a chord between two points on the curve. As $h \to 0$ the second point slides to the first and the chord tends to the tangent.
Why does $f'' > 0$ indicate a minimum?::If $f'' > 0$ then $f'$ is increasing through zero, so the gradient goes from negative to positive: the curve goes down then up.

## True or false
#flashcards/oc/ch11/truefalse
True or false: If $f'(a) = 0$ then $f$ has a maximum or minimum at $a$.::False. It may be a stationary point of inflection, e.g. $x^3$ at 0.
True or false: $\frac{d}{dx}(5) = 0$.::True. A constant has zero gradient.
True or false: The normal at a point is perpendicular to the tangent.::True. By definition.
True or false: $\frac{d}{dx}x^{-1} = -x^{-2}$.::True. Power rule with $n = -1$.

## Quick questions
#flashcards/oc/ch11/mcq
Differentiate $y = 3x^4 - \frac{2}{x}$.::$12x^3 + \frac{2}{x^2}$ ($-2x^{-1} \to 2x^{-2}$.)
The stationary point of $y = x^2 - 6x + 1$ is::a minimum at $(3, -8)$ ($y' = 2x - 6 = 0$ at $x = 3$; $y'' = 2 > 0$.)

## Cause and effect
#flashcards/oc/ch11/cause
What does this lead to: $f'(x) > 0$ on an interval?::$f$ is increasing there
What does this lead to: $f'(a) = 0$ and $f''(a) > 0$?::$f$ has a local minimum at $a$
What does this lead to: Tangent gradient $m$?::Normal gradient $-1/m$
What does this lead to: $f''$ changes sign?::Point of inflection

## Common mistakes
#flashcards/oc/ch11/mistakes
What is wrong with: "$\frac{d}{dx}\frac{1}{x^2} = \frac{1}{2x}$."::Write as $x^{-2}$: derivative $-2x^{-3}$.
What is wrong with: "Normal gradient is $\frac1m$."::It is $-\frac1m$ (negative reciprocal).

## Sequences
#flashcards/oc/ch11/order
Put in order: Finding and classifying stationary points::Differentiate to get $f'(x)$ → Solve $f'(x) = 0$ → Find the $y$-coordinates → Find $f''(x)$ at each point → State maximum or minimum from the sign

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
