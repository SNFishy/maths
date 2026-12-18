---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 17
page: "flashcards"
tags: ["oc/ch17", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] **Flashcards** [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Flashcards|◀ 16]] [[18 Flashcards|18 ▶]]

# 17 · Flashcards

> [!lede]
> 47 flashcards for chapter 17. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch17/definitions
Define: Chain rule::$\frac{dy}{dx} = \frac{dy}{du}\frac{du}{dx}$, for differentiating composite functions.
Define: Product rule::$\frac{d}{dx}(uv) = u'v + uv'$.
Define: Quotient rule::$\frac{d}{dx}\frac uv = \frac{u'v - uv'}{v^2}$.
Define: Implicit differentiation::Differentiating an equation in $x$ and $y$ term by term, treating $y$ as a function of $x$.
Define: Convex::A curve with $f''(x) > 0$, bending upwards.
Define: Concave::A curve with $f''(x) < 0$, bending downwards.
Define: Connected rates of change::Rates linked by the chain rule, such as $\frac{dV}{dt} = \frac{dV}{dr}\frac{dr}{dt}$.

## Name the term
#flashcards/oc/ch17/terms
Which term means: $\frac{dy}{dx} = \frac{dy}{du}\frac{du}{dx}$, for differentiating composite functions.::Chain rule
Which term means: $\frac{d}{dx}(uv) = u'v + uv'$.::Product rule
Which term means: $\frac{d}{dx}\frac uv = \frac{u'v - uv'}{v^2}$.::Quotient rule
Which term means: Differentiating an equation in $x$ and $y$ term by term, treating $y$ as a function of $x$.::Implicit differentiation
Which term means: A curve with $f''(x) > 0$, bending upwards.::Convex
Which term means: A curve with $f''(x) < 0$, bending downwards.::Concave
Which term means: Rates linked by the chain rule, such as $\frac{dV}{dt} = \frac{dV}{dr}\frac{dr}{dt}$.::Connected rates of change

## Equations
#flashcards/oc/ch17/equations
Write the equation for: Chain rule::$\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}$
In $\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}$, what does each symbol mean?::$y$ is a function of $u$ and $u$ of $x$.
When do you use: Chain rule?::Use for composite functions.
Write the equation for: Product rule::$\frac{d}{dx}(uv) = \frac{du}{dx}v + u\frac{dv}{dx}$
In $\frac{d}{dx}(uv) = \frac{du}{dx}v + u\frac{dv}{dx}$, what does each symbol mean?::$u$, $v$ are functions of $x$.
When do you use: Product rule?::Use for products.
Write the equation for: Quotient rule::$\frac{d}{dx}\left(\frac uv\right) = \frac{v\frac{du}{dx} - u\frac{dv}{dx}}{v^2}$
In $\frac{d}{dx}\left(\frac uv\right) = \frac{v\frac{du}{dx} - u\frac{dv}{dx}}{v^2}$, what does each symbol mean?::$v \ne 0$.
When do you use: Quotient rule?::Use for fractions.
Write the equation for: Standard derivatives::$\frac{d}{dx}e^{kx} = ke^{kx}, \quad \frac{d}{dx}\ln x = \frac1x, \quad \frac{d}{dx}\sin kx = k\cos kx, \quad \frac{d}{dx}\tan x = \sec^2 x$
In $\frac{d}{dx}e^{kx} = ke^{kx}, \quad \frac{d}{dx}\ln x = \frac1x, \quad \frac{d}{dx}\sin kx = k\cos kx, \quad \frac{d}{dx}\tan x = \sec^2 x$, what does each symbol mean?::$x$ is in radians for trig.
When do you use: Standard derivatives?::Use as building blocks.

## Key facts
#flashcards/oc/ch17/facts
$\frac{d}{dx}e^{5x}$?::$5e^{5x}$.
$\frac{d}{dx}\ln(3x)$?::$\frac1x$.
$\frac{d}{dx}\sin^2x$?::$2\sin x\cos x$.
$\frac{d}{dx}2^x$?::$2^x\ln2$.
$\frac{d}{dx}y^3$ (implicit)?::$3y^2\frac{dy}{dx}$.
$\frac{d}{dx}\tan x$?::$\sec^2x$.

## Explain why
#flashcards/oc/ch17/why
Why does $\ln(3x)$ have the same derivative as $\ln x$?::$\ln 3x = \ln3 + \ln x$, and $\ln 3$ is a constant whose derivative is zero.
Why does $\frac{d}{dx}y^2 = 2y\frac{dy}{dx}$?::$y$ depends on $x$, so $y^2$ is a composite; the chain rule gives $2y \times \frac{dy}{dx}$.

## True or false
#flashcards/oc/ch17/truefalse
True or false: $\frac{d}{dx}e^{x^2} = e^{x^2}$.::False. Chain rule: $2xe^{x^2}$.
True or false: $\frac{d}{dx}\cos x = -\sin x$.::True. Standard result.
True or false: The quotient rule numerator is $uv' - u'v$.::False. It is $u'v - uv'$.
True or false: $\frac{dx}{dy} = 1\big/\frac{dy}{dx}$.::True. When $\frac{dy}{dx} \ne 0$.

## Quick questions
#flashcards/oc/ch17/mcq
$\frac{d}{dx}\sqrt{4x + 1} =$::$\frac{2}{\sqrt{4x + 1}}$ ($\frac12(4x + 1)^{-1/2}\times4$.)
$\frac{d}{dx}\frac{x}{x + 1} =$::$\frac{1}{(x + 1)^2}$ ($\frac{(x + 1) - x}{(x + 1)^2}$.)

## Cause and effect
#flashcards/oc/ch17/cause
What does this lead to: Differentiating a function of a function?::Multiply by the inner derivative
What does this lead to: $f''(x) > 0$ on an interval?::The curve is convex there
What does this lead to: Differentiating $y^n$ with respect to $x$?::A factor $\frac{dy}{dx}$ appears
What does this lead to: Radius growing at a known rate?::Volume rate from $\frac{dV}{dr}\frac{dr}{dt}$

## Common mistakes
#flashcards/oc/ch17/mistakes
What is wrong with: "$\frac{d}{dx}\sin 3x = \cos 3x$."::Chain rule: $3\cos 3x$.
What is wrong with: "$\frac{d}{dx}(xy) = \frac{dy}{dx}$."::Product rule: $y + x\frac{dy}{dx}$.

## Sequences
#flashcards/oc/ch17/order
Put in order: Implicit differentiation::Differentiate every term with respect to $x$ → Attach $\frac{dy}{dx}$ to each $y$ term by the chain rule → Use the product rule on $xy$ terms → Collect $\frac{dy}{dx}$ terms on one side → Factorise and divide

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
