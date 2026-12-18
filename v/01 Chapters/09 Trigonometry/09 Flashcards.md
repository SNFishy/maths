---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 9
page: "flashcards"
tags: ["oc/ch09", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] **Flashcards** [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Flashcards|◀ 8]] [[10 Flashcards|10 ▶]]

# 9 · Flashcards

> [!lede]
> 45 flashcards for chapter 9. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch09/definitions
Define: Sine rule::$\frac a{\sin A} = \frac b{\sin B} = \frac c{\sin C}$ in any triangle.
Define: Cosine rule::$a^2 = b^2 + c^2 - 2bc\cos A$ in any triangle.
Define: Ambiguous case::When the sine rule gives two possible angles, acute and obtuse, both fitting the data.
Define: Principal value::The value an inverse trig function gives, from which the other solutions are found.
Define: Period::The length of the interval after which a graph repeats.
Define: Exact value::A trig value written with surds and fractions, such as $\sin 60° = \frac{\sqrt3}{2}$.

## Name the term
#flashcards/oc/ch09/terms
Which term means: $\frac a{\sin A} = \frac b{\sin B} = \frac c{\sin C}$ in any triangle.::Sine rule
Which term means: $a^2 = b^2 + c^2 - 2bc\cos A$ in any triangle.::Cosine rule
Which term means: When the sine rule gives two possible angles, acute and obtuse, both fitting the data.::Ambiguous case
Which term means: The value an inverse trig function gives, from which the other solutions are found.::Principal value
Which term means: The length of the interval after which a graph repeats.::Period
Which term means: A trig value written with surds and fractions, such as $\sin 60° = \frac{\sqrt3}{2}$.::Exact value

## Equations
#flashcards/oc/ch09/equations
Write the equation for: Sine rule::$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$
In $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$, what does each symbol mean?::side $a$ is opposite angle $A$.
When do you use: Sine rule?::Use it with a known side and its opposite angle.
Write the equation for: Cosine rule::$a^2 = b^2 + c^2 - 2bc\cos A$
In $a^2 = b^2 + c^2 - 2bc\cos A$, what does each symbol mean?::$A$ is the angle between sides $b$ and $c$.
When do you use: Cosine rule?::Use it with two sides and the included angle, or three sides.
Write the equation for: Area of a triangle::$\text{Area} = \tfrac12 ab\sin C$
In $\text{Area} = \tfrac12 ab\sin C$, what does each symbol mean?::$C$ is the angle between sides $a$ and $b$.
When do you use: Area of a triangle?::Use it for any triangle given two sides and the included angle.
Write the equation for: Pythagorean identity::$\sin^2\theta + \cos^2\theta = 1$
In $\sin^2\theta + \cos^2\theta = 1$, what does each symbol mean?::$\theta$ is any angle.
When do you use: Pythagorean identity?::Use it to write an equation in terms of one trig function.

## Key facts
#flashcards/oc/ch09/facts
$\cos 60° =$?::$\frac12$.
$\tan 30° =$?::$\frac{1}{\sqrt3} = \frac{\sqrt3}3$.
Second solution of $\sin\theta = 0.5$ in $[0°, 360°)$?::$150°$.
Period of $\tan x$?::$180°$.
When do you use the cosine rule?::Two sides and the included angle, or all three sides.
How to solve $\sin 3x = k$ for $0 \le x < 360°$?::Solve for $3x$ in $[0°, 1080°)$, then divide by 3.

## Explain why
#flashcards/oc/ch09/why
Why can the sine rule give two angles?::$\sin\theta = \sin(180° - \theta)$, so a sine value matches an acute and an obtuse angle. Both may fit the triangle unless the angle sum rules one out.
Why should you not divide a trig equation by $\cos x$?::$\cos x$ might be zero, and dividing loses those solutions. Factorise instead, so $\cos x = 0$ stays as one of the cases.

## True or false
#flashcards/oc/ch09/truefalse
True or false: $\sin 45° = \cos 45°$.::True. Both equal $\frac{\sqrt2}{2}$.
True or false: $\cos\theta = 1.2$ has a solution.::False. Cosine lies between $-1$ and $1$.
True or false: The area of a triangle with sides 5 and 6 and included angle $30°$ is 7.5.::True. $\frac12 \times 5 \times 6 \times \frac12 = 7.5$.
True or false: $\tan\theta = \frac{\cos\theta}{\sin\theta}$.::False. $\tan\theta = \frac{\sin\theta}{\cos\theta}$.

## Quick questions
#flashcards/oc/ch09/mcq
Solve $\tan x = -1$ for $0° \le x < 360°$.::$135°, 315°$ (Principal value $-45°$; add $180°$ and $360°$.)
In triangle $ABC$, $a = 7$, $b = 8$, $C = 60°$. Find $c$.::$\sqrt{57}$ ($c^2 = 49 + 64 - 56 = 57$.)

## Cause and effect
#flashcards/oc/ch09/cause
What does this lead to: $\sin\theta = k$ has principal value $\alpha$?::$180° - \alpha$ is also a solution
What does this lead to: $\cos\theta = k$ has principal value $\alpha$?::$360° - \alpha$ is also a solution
What does this lead to: An equation in $\sin 2x$?::Double the range before solving
What does this lead to: A quadratic in $\sin x$ has a root 2?::That root gives no solutions

## Common mistakes
#flashcards/oc/ch09/mistakes
What is wrong with: "$\sin^{-1}(0.5)$ gives every solution of $\sin x = 0.5$."::It gives only $30°$; $150°$ and repeats every $360°$ also work.
What is wrong with: "Divide $\sin x\cos x = \sin x$ by $\sin x$ to get $\cos x = 1$."::That loses $\sin x = 0$; factorise $\sin x(\cos x - 1) = 0$.

## Sequences
#flashcards/oc/ch09/order
Put in order: Solving $\sin\theta = k$ in a range::Find the principal value with $\sin^{-1}$ → Find the second solution with $180° - \theta$ → Add or subtract $360°$ for more solutions → Keep only the solutions in the range

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
