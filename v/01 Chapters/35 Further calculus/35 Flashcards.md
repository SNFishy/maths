---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 35
page: "flashcards"
tags: ["oc/ch35", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] **Flashcards** [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Flashcards|◀ 34]] [[36 Flashcards|36 ▶]]

# 35 · Flashcards

> [!lede]
> 40 flashcards for chapter 35. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch35/definitions
Define: Mean value of a function::$\frac{1}{b - a}\int_a^bf(x)\,dx$, the height of the rectangle with the same area.
Define: Arc length::The length of a curve, $\int\sqrt{1 + (y')^2}\,dx$.
Define: Surface of revolution::The surface swept out by rotating a curve about an axis.
Define: Reduction formula::A relation expressing $I_n$ in terms of $I_{n-1}$ or $I_{n-2}$.
Define: Completing the square::Writing $x^2 + bx + c$ as $(x + \frac b2)^2 + k$.

## Name the term
#flashcards/oc/ch35/terms
Which term means: $\frac{1}{b - a}\int_a^bf(x)\,dx$, the height of the rectangle with the same area.::Mean value of a function
Which term means: The length of a curve, $\int\sqrt{1 + (y')^2}\,dx$.::Arc length
Which term means: The surface swept out by rotating a curve about an axis.::Surface of revolution
Which term means: A relation expressing $I_n$ in terms of $I_{n-1}$ or $I_{n-2}$.::Reduction formula
Which term means: Writing $x^2 + bx + c$ as $(x + \frac b2)^2 + k$.::Completing the square

## Equations
#flashcards/oc/ch35/equations
Write the equation for: Inverse trig integrals::$\int\frac{dx}{a^2 + x^2} = \frac1a\arctan\frac xa + c, \quad \int\frac{dx}{\sqrt{a^2 - x^2}} = \arcsin\frac xa + c$
In $\int\frac{dx}{a^2 + x^2} = \frac1a\arctan\frac xa + c, \quad \int\frac{dx}{\sqrt{a^2 - x^2}} = \arcsin\frac xa + c$, what does each symbol mean?::$a > 0$.
When do you use: Inverse trig integrals?::Use after completing the square.
Write the equation for: Mean value::$\bar f = \frac{1}{b - a}\int_a^b f(x)\,dx$
In $\bar f = \frac{1}{b - a}\int_a^b f(x)\,dx$, what does each symbol mean?::$a < b$.
When do you use: Mean value?::Use for average values.
Write the equation for: Arc length::$s = \int_a^b\sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx$
In $s = \int_a^b\sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx$, what does each symbol mean?::$y = f(x)$.
When do you use: Arc length?::Use to find lengths of curves.

## Key facts
#flashcards/oc/ch35/facts
$\frac{d}{dx}\arctan x$?::$\frac{1}{1 + x^2}$.
$\int\frac{dx}{4 + x^2}$?::$\frac12\arctan\frac x2 + c$.
$\int\frac{dx}{\sqrt{9 - x^2}}$?::$\arcsin\frac x3 + c$.
Volume about the $y$-axis?::$\pi\int x^2dy$.
Mean value of $x^2$ on $[0, 3]$?::3.
Partial fraction form for $x^2 + 1$ factor?::$\frac{Bx + C}{x^2 + 1}$.

## Explain why
#flashcards/oc/ch35/why
Why do we complete the square before integrating $\frac{1}{x^2 + 4x + 13}$?::It becomes $\frac{1}{(x + 2)^2 + 9}$, which matches the $\frac{1}{a^2 + u^2}$ form with $u = x + 2$, $a = 3$.
Why does the arc length formula have $\sqrt{1 + y'^2}$?::A small piece of curve is nearly straight, with horizontal step $dx$ and vertical step $y'dx$; by Pythagoras its length is $\sqrt{1 + y'^2}\,dx$.

## True or false
#flashcards/oc/ch35/truefalse
True or false: $\int\frac{dx}{1 + x^2} = \ln(1 + x^2) + c$.::False. It is $\arctan x + c$.
True or false: The mean value of $\sin x$ over a full period is 0.::True. Positive and negative parts cancel.
True or false: Arc length is always at least the straight-line distance.::True. A straight line is shortest.
True or false: $\frac{d}{dx}\arcsin x = \frac{1}{\sqrt{1 + x^2}}$.::False. It is $\frac{1}{\sqrt{1 - x^2}}$.

## Quick questions
#flashcards/oc/ch35/mcq
$\int_0^1\frac{dx}{1 + x^2} =$::$\frac\pi4$ ($\arctan1$.)
The mean value of $e^x$ on $[0, 1]$ is::$e - 1$ ($\frac11(e - 1)$.)

## Cause and effect
#flashcards/oc/ch35/cause
What does this lead to: Denominator $a^2 + x^2$?::Arctan integral
What does this lead to: Rotating about the $y$-axis?::Use $\pi\int x^2dy$
What does this lead to: Integration by parts on $\sin^nx$?::A reduction formula
What does this lead to: Irreducible quadratic factor?::Numerator $Bx + C$ in partial fractions

## Common mistakes
#flashcards/oc/ch35/mistakes
What is wrong with: "$\int\frac{dx}{9 + x^2} = \arctan\frac x3 + c$."::Include $\frac13$: $\frac13\arctan\frac x3 + c$.
What is wrong with: "Mean value $= \int_a^bf\,dx$."::Divide by $b - a$.

## Sequences
#flashcards/oc/ch35/order
Put in order: Integrating $\frac{1}{x^2 + bx + c}$ with no real roots::Complete the square in the denominator → Substitute $u = x + \frac b2$ → Identify $a^2$ → Apply $\frac1a\arctan\frac ua$ → Substitute back for $x$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
