---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 24
page: "flashcards"
tags: ["oc/ch24", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] **Flashcards** [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Flashcards|◀ 23]] [[25 Flashcards|25 ▶]]

# 24 · Flashcards

> [!lede]
> 39 flashcards for chapter 24. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch24/definitions
Define: Displacement::Position relative to a fixed origin, a vector.
Define: Velocity::Rate of change of displacement, $v = \frac{ds}{dt}$.
Define: Acceleration::Rate of change of velocity, $a = \frac{dv}{dt}$.
Define: Speed::The magnitude of velocity.
Define: suvat equations::The five equations of motion with constant acceleration.
Define: Particle::A model of an object as a point mass with no size.

## Name the term
#flashcards/oc/ch24/terms
Which term means: Position relative to a fixed origin, a vector.::Displacement
Which term means: Rate of change of displacement, $v = \frac{ds}{dt}$.::Velocity
Which term means: Rate of change of velocity, $a = \frac{dv}{dt}$.::Acceleration
Which term means: The magnitude of velocity.::Speed
Which term means: The five equations of motion with constant acceleration.::suvat equations
Which term means: A model of an object as a point mass with no size.::Particle

## Equations
#flashcards/oc/ch24/equations
Write the equation for: suvat::$v = u + at, \quad s = ut + \tfrac12at^2, \quad v^2 = u^2 + 2as, \quad s = \tfrac12(u + v)t, \quad s = vt - \tfrac12at^2$
In $v = u + at, \quad s = ut + \tfrac12at^2, \quad v^2 = u^2 + 2as, \quad s = \tfrac12(u + v)t, \quad s = vt - \tfrac12at^2$, what does each symbol mean?::acceleration $a$ is constant.
When do you use: suvat?::Use for constant-acceleration motion.
Write the equation for: Calculus of motion::$v = \frac{ds}{dt}, \quad a = \frac{dv}{dt}, \quad s = \int v\,dt, \quad v = \int a\,dt$
In $v = \frac{ds}{dt}, \quad a = \frac{dv}{dt}, \quad s = \int v\,dt, \quad v = \int a\,dt$, what does each symbol mean?::$s$, $v$, $a$ are functions of $t$.
When do you use: Calculus of motion?::Use for variable acceleration.

## Key facts
#flashcards/oc/ch24/facts
Gradient of a $v$–$t$ graph?::Acceleration.
Area under a $v$–$t$ graph?::Displacement.
suvat without $t$?::$v^2 = u^2 + 2as$.
$s = t^3 - 2t$: $v$?::$3t^2 - 2$.
$g$ value?::9.8 m s$^{-2}$.
When can't you use suvat?::When acceleration varies.

## Explain why
#flashcards/oc/ch24/why
Why is the area under a velocity–time graph the displacement?::Displacement is the integral of velocity with respect to time, and an integral is an area.
Why can't suvat be used for $a = 6t$?::suvat is derived assuming constant acceleration; when $a$ depends on $t$ you must integrate.

## True or false
#flashcards/oc/ch24/truefalse
True or false: Speed can be negative.::False. Speed is a magnitude.
True or false: Taking up as positive, gravity gives $a = -9.8$.::True. Gravity acts downwards.
True or false: A horizontal line on a displacement–time graph means constant velocity.::False. It means at rest.
True or false: For variable acceleration, $v = \int a\,dt$.::True. Integrate with a constant.

## Quick questions
#flashcards/oc/ch24/mcq
A car accelerates uniformly from 5 m s$^{-1}$ to 25 m s$^{-1}$ in 8 s. Its displacement is::$120$ m ($\frac12(5 + 25)\times8$.)
$v = 4t - t^2$. The acceleration at $t = 1$ is::$2$ m s$^{-2}$ ($a = 4 - 2t$.)

## Cause and effect
#flashcards/oc/ch24/cause
What does this lead to: Acceleration varies with time?::Use calculus, not suvat
What does this lead to: Velocity is zero at the top of a throw?::$v = 0$ there
What does this lead to: Area under the $v$–$t$ graph below the axis?::Negative displacement
What does this lead to: Differentiating velocity?::Gives acceleration

## Common mistakes
#flashcards/oc/ch24/mistakes
What is wrong with: "$s = ut + at^2$."::It is $s = ut + \frac12at^2$.
What is wrong with: "Distance travelled = final displacement always."::Not if the particle changes direction.

## Sequences
#flashcards/oc/ch24/order
Put in order: Solving a suvat problem::Choose a positive direction → List the known values of $s, u, v, a, t$ → Identify the unknown you want → Pick the equation missing the fifth variable → Solve and interpret the sign

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
