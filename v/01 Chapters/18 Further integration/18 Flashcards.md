---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 18
page: "flashcards"
tags: ["oc/ch18", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> [[18 Source Notes|Source]] [[18 Simple Notes|Simple]] [[18 Derivations|Proofs]] **Flashcards** [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Flashcards|◀ 17]] [[19 Flashcards|19 ▶]]

# 18 · Flashcards

> [!lede]
> 42 flashcards for chapter 18. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch18/definitions
Define: Reverse chain rule::Recognising an integrand as $f'(x)g'(f(x))$ so that it integrates to $g(f(x))$.
Define: Integration by substitution::Changing the variable $u = g(x)$ to simplify an integral.
Define: Integration by parts::$\int u\,dv = uv - \int v\,du$, the reverse of the product rule.
Define: Partial fractions::Writing a rational function as a sum of simpler fractions.
Define: Volume of revolution::The volume swept out by rotating a region about an axis.
Define: Separable differential equation::An equation $\frac{dy}{dx} = f(x)g(y)$ that can be rearranged to integrate each variable separately.

## Name the term
#flashcards/oc/ch18/terms
Which term means: Recognising an integrand as $f'(x)g'(f(x))$ so that it integrates to $g(f(x))$.::Reverse chain rule
Which term means: Changing the variable $u = g(x)$ to simplify an integral.::Integration by substitution
Which term means: $\int u\,dv = uv - \int v\,du$, the reverse of the product rule.::Integration by parts
Which term means: Writing a rational function as a sum of simpler fractions.::Partial fractions
Which term means: The volume swept out by rotating a region about an axis.::Volume of revolution
Which term means: An equation $\frac{dy}{dx} = f(x)g(y)$ that can be rearranged to integrate each variable separately.::Separable differential equation

## Equations
#flashcards/oc/ch18/equations
Write the equation for: Log integral::$\int\frac{f'(x)}{f(x)}dx = \ln|f(x)| + c$
In $\int\frac{f'(x)}{f(x)}dx = \ln|f(x)| + c$, what does each symbol mean?::$f(x) \ne 0$.
When do you use: Log integral?::Use when the numerator is the derivative of the denominator.
Write the equation for: Integration by parts::$\int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx$
In $\int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx$, what does each symbol mean?::$u$ is chosen to simplify on differentiating.
When do you use: Integration by parts?::Use for products like $x\sin x$, $x^2e^x$, $\ln x$.
Write the equation for: Volume of revolution::$V = \pi\int_a^b y^2\,dx$
In $V = \pi\int_a^b y^2\,dx$, what does each symbol mean?::the region is rotated $2\pi$ about the $x$-axis.
When do you use: Volume of revolution?::Use for solids of revolution.

## Key facts
#flashcards/oc/ch18/facts
$\int e^{4x}dx$?::$\frac14e^{4x} + c$.
$\int\frac{2x}{x^2 + 1}dx$?::$\ln(x^2 + 1) + c$.
$\int\cos^2x\,dx$?::$\frac x2 + \frac14\sin2x + c$.
$\int\ln x\,dx$?::$x\ln x - x + c$.
$\int\frac1{x}dx$?::$\ln|x| + c$.
Volume formula about $x$-axis?::$\pi\int y^2dx$.

## Explain why
#flashcards/oc/ch18/why
Why choose $u = x$ and not $u = e^x$ for $\int xe^xdx$?::Differentiating $x$ gives 1, making the new integral $\int e^xdx$ simpler. Choosing $u = e^x$ would give $\int\frac{x^2}{2}e^xdx$, which is worse.
Why is the integral of $\frac1x$ written $\ln|x|$?::For $x < 0$, $\frac{d}{dx}\ln(-x) = \frac{1}{x}$ too, so the modulus covers both signs.

## True or false
#flashcards/oc/ch18/truefalse
True or false: $\int\sin^2x\,dx = \frac{\sin^3x}{3} + c$.::False. Use $\sin^2x = \frac12(1 - \cos2x)$.
True or false: $\int\tan x\,dx = \ln|\sec x| + c$.::True. $\tan x = \frac{\sin x}{\cos x} = -\frac{(\cos x)'}{\cos x}$.
True or false: In a definite substitution the limits must be changed.::True. Or substitute back before evaluating.
True or false: Every rational function integrates to a log.::False. E.g. $\frac{1}{(x - 1)^2}$ gives $-\frac{1}{x - 1}$.

## Quick questions
#flashcards/oc/ch18/mcq
$\int x\cos x\,dx =$::$x\sin x + \cos x + c$ (Parts with $u = x$.)
$\int\frac{3}{3x + 2}dx =$::$\ln|3x + 2| + c$ (Numerator is the derivative of the denominator.)

## Cause and effect
#flashcards/oc/ch18/cause
What does this lead to: Numerator is the derivative of the denominator?::Integral is $\ln|\text{denominator}|$
What does this lead to: Integrand has $\sin^2x$?::Use $\sin^2x = \frac12(1 - \cos2x)$
What does this lead to: Integrating a product where one factor simplifies?::Use integration by parts
What does this lead to: Separating variables?::Each side integrated with respect to its own variable

## Common mistakes
#flashcards/oc/ch18/mistakes
What is wrong with: "$\int e^{3x}dx = 3e^{3x} + c$."::Divide by 3: $\frac13e^{3x} + c$.
What is wrong with: "$\int\frac{1}{x^2 + 1}dx = \ln(x^2 + 1) + c$."::Numerator isn't $2x$; it is $\arctan x + c$.

## Sequences
#flashcards/oc/ch18/order
Put in order: Integration by substitution (definite)::Choose $u$ and find $\frac{du}{dx}$ → Replace $dx$ with $\frac{dx}{du}du$ → Convert the limits to $u$ values → Integrate with respect to $u$ → Evaluate between the new limits

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
