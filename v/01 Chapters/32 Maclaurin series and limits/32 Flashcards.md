---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 32
page: "flashcards"
tags: ["oc/ch32", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] **Flashcards** [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Flashcards|◀ 31]] [[33 Flashcards|33 ▶]]

# 32 · Flashcards

> [!lede]
> 40 flashcards for chapter 32. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch32/definitions
Define: Maclaurin series::The expansion $f(x) = \sum_{r\ge0}\frac{f^{(r)}(0)}{r!}x^r$ about $x = 0$.
Define: Interval of convergence::The set of $x$ for which a power series converges.
Define: Taylor series::The expansion of $f$ about $x = a$: $\sum\frac{f^{(r)}(a)}{r!}(x - a)^r$.
Define: Improper integral::An integral with an infinite limit or an integrand unbounded on the interval, defined as a limit.
Define: Limit::The value a function approaches as its input approaches a point.

## Name the term
#flashcards/oc/ch32/terms
Which term means: The expansion $f(x) = \sum_{r\ge0}\frac{f^{(r)}(0)}{r!}x^r$ about $x = 0$.::Maclaurin series
Which term means: The set of $x$ for which a power series converges.::Interval of convergence
Which term means: The expansion of $f$ about $x = a$: $\sum\frac{f^{(r)}(a)}{r!}(x - a)^r$.::Taylor series
Which term means: An integral with an infinite limit or an integrand unbounded on the interval, defined as a limit.::Improper integral
Which term means: The value a function approaches as its input approaches a point.::Limit

## Equations
#flashcards/oc/ch32/equations
Write the equation for: Maclaurin series::$f(x) = f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \cdots + \frac{f^{(r)}(0)}{r!}x^r + \cdots$
In $f(x) = f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \cdots + \frac{f^{(r)}(0)}{r!}x^r + \cdots$, what does each symbol mean?::$f$ is infinitely differentiable at 0.
When do you use: Maclaurin series?::Use to approximate functions near 0.
Write the equation for: Exponential and trig series::$e^x = \sum_{r=0}^\infty\frac{x^r}{r!}, \quad \sin x = \sum_{r=0}^\infty\frac{(-1)^rx^{2r+1}}{(2r+1)!}, \quad \cos x = \sum_{r=0}^\infty\frac{(-1)^rx^{2r}}{(2r)!}$
In $e^x = \sum_{r=0}^\infty\frac{x^r}{r!}, \quad \sin x = \sum_{r=0}^\infty\frac{(-1)^rx^{2r+1}}{(2r+1)!}, \quad \cos x = \sum_{r=0}^\infty\frac{(-1)^rx^{2r}}{(2r)!}$, what does each symbol mean?::$x$ is any real number.
When do you use: Exponential and trig series?::Use as building blocks.
Write the equation for: Logarithmic series::$\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$
In $\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$, what does each symbol mean?::$-1 < x \le 1$.
When do you use: Logarithmic series?::Use for logs near 1.

## Key facts
#flashcards/oc/ch32/facts
Series for $e^x$ to $x^3$?::$1 + x + \frac{x^2}{2} + \frac{x^3}{6}$.
$\sin x$ to $x^5$?::$x - \frac{x^3}{6} + \frac{x^5}{120}$.
Validity of $\ln(1 + x)$?::$-1 < x \le 1$.
$\lim_{x\to0}\frac{\sin x}{x}$?::1.
$\lim_{x\to0}\frac{e^x - 1}{x}$?::1.
$\int_1^\infty x^{-2}dx$?::1.

## Explain why
#flashcards/oc/ch32/why
Why does $\sin x$ have only odd powers in its series?::$\sin$ is an odd function, $\sin(-x) = -\sin x$, so even-power terms (which are unchanged by $x \to -x$) must vanish.
Why does the series for $\ln(1 + x)$ stop working at $x = 2$?::The terms $\frac{x^r}{r}$ grow without bound when $|x| > 1$, so the series diverges outside its interval of convergence.

## True or false
#flashcards/oc/ch32/truefalse
True or false: Every function has a Maclaurin series.::False. E.g. $\ln x$ is undefined at 0.
True or false: The Maclaurin series for $e^x$ converges for all real $x$.::True. The factorial dominates.
True or false: $\cos x \approx 1 - \frac{x^2}{2}$ for small $x$.::True. First two terms.
True or false: $\int_0^1\frac{dx}{x}$ converges.::False. $\ln x \to -\infty$ as $x \to 0^+$.

## Quick questions
#flashcards/oc/ch32/mcq
The coefficient of $x^2$ in the Maclaurin series of $e^{3x}$ is::$\frac92$ ($\frac{(3x)^2}{2!}$.)
$\lim_{x\to0}\frac{1 - \cos2x}{x^2} =$::$2$ ($1 - \cos 2x \approx 2x^2$.)

## Cause and effect
#flashcards/oc/ch32/cause
What does this lead to: Replacing $x$ by $3x$ in $\ln(1 + x)$?::Validity becomes $-\frac13 < x \le \frac13$
What does this lead to: $f$ is even?::Only even powers appear
What does this lead to: Expanding the numerator in $\frac{\sin x - x}{x^3}$?::Limit $-\frac16$
What does this lead to: Infinite upper limit?::Evaluate as a limit

## Common mistakes
#flashcards/oc/ch32/mistakes
What is wrong with: "$e^x \approx 1 + x + x^2 + x^3$."::Divide by factorials: $1 + x + \frac{x^2}{2} + \frac{x^3}{6}$.
What is wrong with: "$\ln(1 + x)$ series valid for all $x$."::Only $-1 < x \le 1$.

## Sequences
#flashcards/oc/ch32/order
Put in order: Finding a Maclaurin series from scratch::Differentiate $f$ several times → Evaluate each derivative at $x = 0$ → Divide the $r$th derivative by $r!$ → Multiply by $x^r$ and add → State the range of validity

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
