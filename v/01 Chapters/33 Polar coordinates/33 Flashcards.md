---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 33
page: "flashcards"
tags: ["oc/ch33", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] **Flashcards** [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Flashcards|◀ 32]] [[34 Flashcards|34 ▶]]

# 33 · Flashcards

> [!lede]
> 37 flashcards for chapter 33. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch33/definitions
Define: Polar coordinates::Coordinates $(r, \theta)$ giving distance from the pole and angle from the initial line.
Define: Pole::The origin of polar coordinates.
Define: Initial line::The half-line from the pole from which $\theta$ is measured, the positive $x$-axis.
Define: Cardioid::The heart-shaped curve $r = a(1 + \cos\theta)$.
Define: Polar curve::A curve given by an equation $r = f(\theta)$.

## Name the term
#flashcards/oc/ch33/terms
Which term means: Coordinates $(r, \theta)$ giving distance from the pole and angle from the initial line.::Polar coordinates
Which term means: The origin of polar coordinates.::Pole
Which term means: The half-line from the pole from which $\theta$ is measured, the positive $x$-axis.::Initial line
Which term means: The heart-shaped curve $r = a(1 + \cos\theta)$.::Cardioid
Which term means: A curve given by an equation $r = f(\theta)$.::Polar curve

## Equations
#flashcards/oc/ch33/equations
Write the equation for: Conversion::$x = r\cos\theta, \quad y = r\sin\theta, \quad r^2 = x^2 + y^2$
In $x = r\cos\theta, \quad y = r\sin\theta, \quad r^2 = x^2 + y^2$, what does each symbol mean?::$\tan\theta = \frac yx$ with the quadrant checked.
When do you use: Conversion?::Use to change between forms.
Write the equation for: Polar area::$A = \frac12\int_\alpha^\beta r^2\,d\theta$
In $A = \frac12\int_\alpha^\beta r^2\,d\theta$, what does each symbol mean?::$r = f(\theta)$.
When do you use: Polar area?::Use to find areas of sectors of polar curves.

## Key facts
#flashcards/oc/ch33/facts
$(2, \frac\pi3)$ in Cartesian?::$(1, \sqrt3)$.
$r = 3$ is?::A circle radius 3.
$x^2 + y^2 = 4x$ in polar?::$r = 4\cos\theta$.
Polar area formula?::$\frac12\int r^2d\theta$.
Tangent parallel to initial line condition?::$\frac{d}{d\theta}(r\sin\theta) = 0$.
$r = a(1 + \cos\theta)$ shape?::Cardioid.

## Explain why
#flashcards/oc/ch33/why
Why is the polar area element $\frac12r^2d\theta$?::A thin slice is nearly a sector of radius $r$ and angle $d\theta$, whose area is $\frac12r^2d\theta$.
Why does the curve meet the pole tangentially along $\theta = \alpha$ when $r(\alpha) = 0$?::Near the pole the points lie at angle close to $\alpha$, so the curve approaches the pole along that direction.

## True or false
#flashcards/oc/ch33/truefalse
True or false: $\theta = \frac\pi4$ is a circle.::False. It is a half-line.
True or false: $r = \theta$ is a spiral.::True. $r$ grows with $\theta$.
True or false: Polar area uses $\int r\,d\theta$.::False. It uses $\frac12\int r^2d\theta$.
True or false: $(r, \theta)$ and $(r, \theta + 2\pi)$ are the same point.::True. A full turn.

## Quick questions
#flashcards/oc/ch33/mcq
The Cartesian form of $r = 2\sin\theta$ is::$x^2 + y^2 = 2y$ (Multiply by $r$: $r^2 = 2r\sin\theta$.)
The area enclosed by $r = 2$ for $0 \le \theta \le \frac\pi2$ is::$\pi$ ($\frac12\cdot4\cdot\frac\pi2$.)

## Cause and effect
#flashcards/oc/ch33/cause
What does this lead to: $r = 0$ at $\theta = \alpha$?::The curve touches the pole along $\theta = \alpha$
What does this lead to: Multiplying a polar equation by $r$?::Easier conversion to Cartesian
What does this lead to: Integrating $\cos^2\theta$?::Use $\frac12(1 + \cos2\theta)$
What does this lead to: $\frac{d}{d\theta}(r\cos\theta) = 0$?::Tangent perpendicular to the initial line

## Common mistakes
#flashcards/oc/ch33/mistakes
What is wrong with: "Area $= \int_\alpha^\beta r\,d\theta$."::Area $= \frac12\int r^2d\theta$.
What is wrong with: "$\theta = \tan^{-1}\frac yx$ for every point."::Check the quadrant.

## Sequences
#flashcards/oc/ch33/order
Put in order: Sketching a polar curve::Find the range of $\theta$ where $r \ge 0$ → Tabulate $r$ at key angles → Find where $r = 0$ (tangents at the pole) → Find the maximum $r$ → Join the points smoothly

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
