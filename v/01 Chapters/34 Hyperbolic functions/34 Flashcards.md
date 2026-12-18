---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 34
page: "flashcards"
tags: ["oc/ch34", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] **Flashcards** [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Flashcards|◀ 33]] [[35 Flashcards|35 ▶]]

# 34 · Flashcards

> [!lede]
> 42 flashcards for chapter 34. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch34/definitions
Define: Hyperbolic sine::$\sinh x = \frac12(e^x - e^{-x})$.
Define: Hyperbolic cosine::$\cosh x = \frac12(e^x + e^{-x})$.
Define: Hyperbolic tangent::$\tanh x = \frac{\sinh x}{\cosh x}$.
Define: Osborn's rule::Convert a trig identity to a hyperbolic one by changing sign on products of two sines.
Define: Inverse hyperbolic function::One of $\operatorname{arsinh}$, $\operatorname{arcosh}$, $\operatorname{artanh}$, expressible as logarithms.
Define: Catenary::The curve $y = a\cosh\frac xa$ formed by a hanging chain.

## Name the term
#flashcards/oc/ch34/terms
Which term means: $\sinh x = \frac12(e^x - e^{-x})$.::Hyperbolic sine
Which term means: $\cosh x = \frac12(e^x + e^{-x})$.::Hyperbolic cosine
Which term means: $\tanh x = \frac{\sinh x}{\cosh x}$.::Hyperbolic tangent
Which term means: Convert a trig identity to a hyperbolic one by changing sign on products of two sines.::Osborn's rule
Which term means: One of $\operatorname{arsinh}$, $\operatorname{arcosh}$, $\operatorname{artanh}$, expressible as logarithms.::Inverse hyperbolic function
Which term means: The curve $y = a\cosh\frac xa$ formed by a hanging chain.::Catenary

## Equations
#flashcards/oc/ch34/equations
Write the equation for: Definitions::$\sinh x = \frac{e^x - e^{-x}}{2}, \quad \cosh x = \frac{e^x + e^{-x}}{2}$
In $\sinh x = \frac{e^x - e^{-x}}{2}, \quad \cosh x = \frac{e^x + e^{-x}}{2}$, what does each symbol mean?::$x$ is real.
When do you use: Definitions?::Use to prove identities and solve equations.
Write the equation for: Fundamental identity::$\cosh^2x - \sinh^2x = 1$
In $\cosh^2x - \sinh^2x = 1$, what does each symbol mean?::$x$ is real.
When do you use: Fundamental identity?::Use like $\cos^2 + \sin^2 = 1$.
Write the equation for: Inverse functions as logs::$\operatorname{arsinh}x = \ln\big(x + \sqrt{x^2 + 1}\big), \quad \operatorname{arcosh}x = \ln\big(x + \sqrt{x^2 - 1}\big), \quad \operatorname{artanh}x = \tfrac12\ln\frac{1 + x}{1 - x}$
In $\operatorname{arsinh}x = \ln\big(x + \sqrt{x^2 + 1}\big), \quad \operatorname{arcosh}x = \ln\big(x + \sqrt{x^2 - 1}\big), \quad \operatorname{artanh}x = \tfrac12\ln\frac{1 + x}{1 - x}$, what does each symbol mean?::$x \ge 1$ for arcosh and $|x| < 1$ for artanh.
When do you use: Inverse functions as logs?::Use for exact answers.

## Key facts
#flashcards/oc/ch34/facts
$\cosh0$?::1.
$\sinh0$?::0.
$\frac{d}{dx}\cosh x$?::$\sinh x$.
Range of $\tanh$?::$(-1, 1)$.
$\operatorname{arsinh}x$ as a log?::$\ln(x + \sqrt{x^2 + 1})$.
$\int\frac{dx}{\sqrt{x^2 + 9}}$?::$\operatorname{arsinh}\frac x3 + c$.

## Explain why
#flashcards/oc/ch34/why
Why does $\cosh^2x - \sinh^2x = 1$?::$(\cosh x + \sinh x)(\cosh x - \sinh x) = e^x\cdot e^{-x} = 1$.
Why does $\cosh x = k$ ($k > 1$) have two solutions?::$\cosh$ is even, so if $x$ is a solution so is $-x$.

## True or false
#flashcards/oc/ch34/truefalse
True or false: $\sinh$ is an odd function.::True. $\sinh(-x) = -\sinh x$.
True or false: $\cosh x \ge 1$ for all real $x$.::True. Minimum at 0.
True or false: $\cosh2x = \cosh^2x - \sinh^2x$.::False. That equals 1; $\cosh2x = \cosh^2x + \sinh^2x$.
True or false: $\operatorname{artanh}1$ is defined.::False. Needs $|x| < 1$.

## Quick questions
#flashcards/oc/ch34/mcq
$\cosh(\ln 3) =$::$\frac53$ ($\frac{3 + \frac13}{2}$.)
$\frac{d}{dx}\sinh 3x =$::$3\cosh3x$ (Chain rule.)

## Cause and effect
#flashcards/oc/ch34/cause
What does this lead to: Applying Osborn's rule to $\cos^2 + \sin^2 = 1$?::$\cosh^2 - \sinh^2 = 1$
What does this lead to: $\cosh$ is even?::$\cosh x = k$ has solutions $\pm x$
What does this lead to: Integrand $\frac{1}{\sqrt{x^2 - a^2}}$?::Integral is $\operatorname{arcosh}\frac xa$
What does this lead to: Multiplying by $e^x$?::A quadratic in $e^x$

## Common mistakes
#flashcards/oc/ch34/mistakes
What is wrong with: "$\frac{d}{dx}\cosh x = -\sinh x$."::No minus sign: $\sinh x$.
What is wrong with: "$\cosh^2x + \sinh^2x = 1$."::It is $\cosh^2x - \sinh^2x = 1$.

## Sequences
#flashcards/oc/ch34/order
Put in order: Solving $a\cosh x + b\sinh x = c$::Replace $\cosh$ and $\sinh$ by exponentials → Multiply through by $2e^x$ → Rearrange to a quadratic in $e^x$ → Solve and reject non-positive values → Take logs

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
