---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 36
page: "flashcards"
tags: ["oc/ch36", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] **Flashcards** [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Flashcards|◀ 35]] [[37 Flashcards|37 ▶]]

# 36 · Flashcards

> [!lede]
> 44 flashcards for chapter 36. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch36/definitions
Define: Differential equation::An equation involving derivatives of an unknown function.
Define: Integrating factor::The function $e^{\int P\,dx}$ that makes $y' + Py$ an exact derivative.
Define: Auxiliary equation::$am^2 + bm + c = 0$, from trying $y = e^{mt}$ in $ay'' + by' + cy = 0$.
Define: Complementary function::The general solution of the homogeneous equation.
Define: Particular integral::Any one solution of the full non-homogeneous equation.
Define: Simple harmonic motion::Motion with $\ddot x = -\omega^2x$.
Define: Critical damping::Damping where the auxiliary equation has a repeated root, returning to equilibrium fastest without oscillating.

## Name the term
#flashcards/oc/ch36/terms
Which term means: An equation involving derivatives of an unknown function.::Differential equation
Which term means: The function $e^{\int P\,dx}$ that makes $y' + Py$ an exact derivative.::Integrating factor
Which term means: $am^2 + bm + c = 0$, from trying $y = e^{mt}$ in $ay'' + by' + cy = 0$.::Auxiliary equation
Which term means: The general solution of the homogeneous equation.::Complementary function
Which term means: Any one solution of the full non-homogeneous equation.::Particular integral
Which term means: Motion with $\ddot x = -\omega^2x$.::Simple harmonic motion
Which term means: Damping where the auxiliary equation has a repeated root, returning to equilibrium fastest without oscillating.::Critical damping

## Equations
#flashcards/oc/ch36/equations
Write the equation for: Integrating factor::$\frac{dy}{dx} + Py = Q \Rightarrow \frac{d}{dx}\left(ye^{\int P\,dx}\right) = Qe^{\int P\,dx}$
In $\frac{dy}{dx} + Py = Q \Rightarrow \frac{d}{dx}\left(ye^{\int P\,dx}\right) = Qe^{\int P\,dx}$, what does each symbol mean?::$P$, $Q$ are functions of $x$.
When do you use: Integrating factor?::Use for first-order linear equations.
Write the equation for: Complex roots solution::$m = p \pm qi \Rightarrow y = e^{pt}(A\cos qt + B\sin qt)$
In $m = p \pm qi \Rightarrow y = e^{pt}(A\cos qt + B\sin qt)$, what does each symbol mean?::$p$, $q$ are real.
When do you use: Complex roots solution?::Use for oscillatory solutions.
Write the equation for: Simple harmonic motion::$\ddot x = -\omega^2x \Rightarrow x = A\cos\omega t + B\sin\omega t, \quad T = \frac{2\pi}{\omega}$
In $\ddot x = -\omega^2x \Rightarrow x = A\cos\omega t + B\sin\omega t, \quad T = \frac{2\pi}{\omega}$, what does each symbol mean?::$\omega > 0$.
When do you use: Simple harmonic motion?::Use for undamped oscillations.

## Key facts
#flashcards/oc/ch36/facts
IF for $y' + 3y = x$?::$e^{3x}$.
Auxiliary equation of $y'' - 5y' + 6y = 0$?::$m^2 - 5m + 6 = 0$.
Repeated root $m$: solution?::$(A + Bt)e^{mt}$.
Roots $\pm2i$: solution?::$A\cos2t + B\sin2t$.
PI trial for RHS $e^{2t}$ when 2 is a root?::$\lambda te^{2t}$.
Period of $\ddot x = -9x$?::$\frac{2\pi}{3}$.

## Explain why
#flashcards/oc/ch36/why
Why does the integrating factor work?::Multiplying by $I = e^{\int P}$ gives $Iy' + IPy$, and since $I' = PI$ this is exactly $(Iy)'$ by the product rule.
Why multiply the trial PI by $t$ when it appears in the CF?::The trial would make the left side zero, so it cannot equal the non-zero right side; multiplying by $t$ gives a new independent function.

## True or false
#flashcards/oc/ch36/truefalse
True or false: The general solution of a second-order ODE has two arbitrary constants.::True. One per order.
True or false: Light damping gives oscillations that decay.::True. Complex roots with negative real part.
True or false: The integrating factor for $y' - 2y = 0$ is $e^{2x}$.::False. It is $e^{-2x}$.
True or false: The PI contains arbitrary constants.::False. All constants are in the CF.

## Quick questions
#flashcards/oc/ch36/mcq
The general solution of $y'' + 4y' + 4y = 0$ is::$(A + Bx)e^{-2x}$ (Repeated root $m = -2$.)
A suitable PI for $y'' + y = 3x^2$ is::$ax^2 + bx + c$ (Full quadratic.)

## Cause and effect
#flashcards/oc/ch36/cause
What does this lead to: Auxiliary equation has complex roots?::Oscillatory solution
What does this lead to: Real part of the roots negative?::Solutions decay to zero
What does this lead to: Trial PI already in the CF?::Multiply the trial by $t$
What does this lead to: Multiplying by the integrating factor?::The left side becomes $(Iy)'$

## Common mistakes
#flashcards/oc/ch36/mistakes
What is wrong with: "Applying initial conditions to the CF alone."::Find GS = CF + PI first, then apply conditions.
What is wrong with: "Complex roots $1 \pm 2i$: $y = A\cos2t + B\sin2t$."::Include $e^{t}$: $e^t(A\cos2t + B\sin2t)$.

## Sequences
#flashcards/oc/ch36/order
Put in order: Solving a second-order non-homogeneous ODE::Write down the auxiliary equation and solve it → Write the complementary function → Choose a trial particular integral → Substitute to find its coefficients → Add CF and PI, then apply initial conditions

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
