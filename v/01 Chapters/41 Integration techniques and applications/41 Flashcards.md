---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 41
page: "flashcards"
tags: ["oc/ch41", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] **Flashcards** [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Flashcards|◀ 40]] [[42 Flashcards|42 ▶]]

# 41 · Flashcards

> [!lede]
> 42 flashcards for chapter 41. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch41/definitions
Define: Riemann sum::$\sum f(x_i^*)\Delta x_i$ over a partition of $[a, b]$.
Define: Integrable::A function whose Riemann sums converge to a single value as the mesh tends to 0.
Define: Fundamental theorem of calculus::$\frac{d}{dx}\int_a^xf = f(x)$ for continuous $f$, and $\int_a^bf = G(b) - G(a)$.
Define: Trigonometric substitution::Replacing $x$ by $a\sin\theta$, $a\tan\theta$ or $a\sec\theta$ to remove a square root.
Define: Improper integral::An integral over an unbounded interval or of an unbounded function, defined as a limit.
Define: Simpson's rule::Numerical integration fitting parabolas through triples of points.

## Name the term
#flashcards/oc/ch41/terms
Which term means: $\sum f(x_i^*)\Delta x_i$ over a partition of $[a, b]$.::Riemann sum
Which term means: A function whose Riemann sums converge to a single value as the mesh tends to 0.::Integrable
Which term means: $\frac{d}{dx}\int_a^xf = f(x)$ for continuous $f$, and $\int_a^bf = G(b) - G(a)$.::Fundamental theorem of calculus
Which term means: Replacing $x$ by $a\sin\theta$, $a\tan\theta$ or $a\sec\theta$ to remove a square root.::Trigonometric substitution
Which term means: An integral over an unbounded interval or of an unbounded function, defined as a limit.::Improper integral
Which term means: Numerical integration fitting parabolas through triples of points.::Simpson's rule

## Equations
#flashcards/oc/ch41/equations
Write the equation for: Fundamental theorem of calculus::$\frac{d}{dx}\int_a^xf(t)\,dt = f(x)$
In $\frac{d}{dx}\int_a^xf(t)\,dt = f(x)$, what does each symbol mean?::$f$ is continuous.
When do you use: Fundamental theorem of calculus?::Use to differentiate integrals with variable limits.
Write the equation for: Simpson's rule::$\int_a^bf\,dx \approx \frac h3\Big[y_0 + 4(y_1 + y_3 + \cdots) + 2(y_2 + y_4 + \cdots) + y_n\Big]$
In $\int_a^bf\,dx \approx \frac h3\Big[y_0 + 4(y_1 + y_3 + \cdots) + 2(y_2 + y_4 + \cdots) + y_n\Big]$, what does each symbol mean?::$n$ is even and $h = \frac{b - a}{n}$.
When do you use: Simpson's rule?::Use for accurate numerical integrals.
Write the equation for: $p$-integrals::$\int_1^\infty\frac{dx}{x^p} = \frac{1}{p - 1}\ (p > 1), \qquad \int_0^1\frac{dx}{x^p} = \frac{1}{1 - p}\ (p < 1)$
In $\int_1^\infty\frac{dx}{x^p} = \frac{1}{p - 1}\ (p > 1), \qquad \int_0^1\frac{dx}{x^p} = \frac{1}{1 - p}\ (p < 1)$, what does each symbol mean?::otherwise the integrals diverge.
When do you use: $p$-integrals?::Use as comparison benchmarks.

## Key facts
#flashcards/oc/ch41/facts
Substitution for $\sqrt{4 - x^2}$?::$x = 2\sin\theta$.
$\int_1^\infty x^{-3}dx$?::$\frac12$.
$\int_0^1x^{-1/2}dx$?::2.
$\frac{d}{dx}\int_0^x e^{t^2}dt$?::$e^{x^2}$.
Simpson's rule needs $n$?::Even.
Simpson's error order?::$h^4$.

## Explain why
#flashcards/oc/ch41/why
Why does $\frac{d}{dx}\int_a^xf = f(x)$?::Increasing $x$ by $h$ adds a thin strip of area about $f(x)h$, so the rate of change of area is $f(x)$.
Why is Simpson's rule more accurate than the trapezium rule?::It fits parabolas instead of straight lines, so it is exact for cubics and its error shrinks like $h^4$ rather than $h^2$.

## True or false
#flashcards/oc/ch41/truefalse
True or false: Every continuous function on $[a, b]$ is Riemann integrable.::True. A standard theorem.
True or false: $\int_{-1}^1\frac{dx}{x^2} = -2$.::False. The integrand is unbounded at 0; the integral diverges.
True or false: Simpson's rule is exact for cubic polynomials.::True. The fourth derivative is zero.
True or false: $\int_0^\infty e^{-x}dx = 1$.::True. $\lim(1 - e^{-t}) = 1$.

## Quick questions
#flashcards/oc/ch41/mcq
$\int_0^{\pi/2}\sin^3x\,dx =$::$\frac23$ ($\int(1 - \cos^2x)\sin x\,dx = [-\cos x + \frac{\cos^3x}{3}]$.)
$\int_1^\infty\frac{dx}{x}$::diverges ($\ln t \to \infty$.)

## Cause and effect
#flashcards/oc/ch41/cause
What does this lead to: Odd power of $\sin$?::Save one $\sin$ and convert the rest to $\cos$
What does this lead to: Integrand bounded by a convergent improper integral?::It converges too
What does this lead to: Doubling $n$ in Simpson's rule?::The error falls by about 16
What does this lead to: $f$ continuous?::$\int_a^xf$ is differentiable with derivative $f$

## Common mistakes
#flashcards/oc/ch41/mistakes
What is wrong with: "$\int_{-1}^{1}\frac{1}{x}dx = 0$ by symmetry."::The integral is improper at 0 and diverges.
What is wrong with: "After $x = \sin\theta$, $dx = d\theta$."::$dx = \cos\theta\,d\theta$.

## Sequences
#flashcards/oc/ch41/order
Put in order: Applying Simpson's rule::Choose an even number of strips $n$ → Find $h = \frac{b - a}{n}$ → Evaluate $y_0, \ldots, y_n$ → Weight ends 1, odd ordinates 4, even interior ordinates 2 → Multiply the total by $\frac h3$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
