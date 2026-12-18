---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 16
page: "flashcards"
tags: ["oc/ch16", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] **Flashcards** [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Flashcards|◀ 15]] [[17 Flashcards|17 ▶]]

# 16 · Flashcards

> [!lede]
> 49 flashcards for chapter 16. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch16/definitions
Define: Radian::The angle subtended at the centre of a circle by an arc equal in length to the radius.
Define: Secant::$\sec x = \frac{1}{\cos x}$.
Define: Cosecant::$\csc x = \frac{1}{\sin x}$.
Define: Cotangent::$\cot x = \frac{1}{\tan x}$.
Define: Compound angle formula::A formula for $\sin$, $\cos$ or $\tan$ of $A \pm B$.
Define: Double angle formula::A formula for $\sin 2A$, $\cos 2A$ or $\tan 2A$.
Define: Harmonic form::Writing $a\sin x + b\cos x$ as $R\sin(x + \alpha)$ or $R\cos(x - \alpha)$.
Define: Small angle approximation::For small $\theta$ in radians, $\sin\theta \approx \theta$, $\cos\theta \approx 1 - \frac12\theta^2$, $\tan\theta \approx \theta$.

## Name the term
#flashcards/oc/ch16/terms
Which term means: The angle subtended at the centre of a circle by an arc equal in length to the radius.::Radian
Which term means: $\sec x = \frac{1}{\cos x}$.::Secant
Which term means: $\csc x = \frac{1}{\sin x}$.::Cosecant
Which term means: $\cot x = \frac{1}{\tan x}$.::Cotangent
Which term means: A formula for $\sin$, $\cos$ or $\tan$ of $A \pm B$.::Compound angle formula
Which term means: A formula for $\sin 2A$, $\cos 2A$ or $\tan 2A$.::Double angle formula
Which term means: Writing $a\sin x + b\cos x$ as $R\sin(x + \alpha)$ or $R\cos(x - \alpha)$.::Harmonic form
Which term means: For small $\theta$ in radians, $\sin\theta \approx \theta$, $\cos\theta \approx 1 - \frac12\theta^2$, $\tan\theta \approx \theta$.::Small angle approximation

## Equations
#flashcards/oc/ch16/equations
Write the equation for: Arc and sector::$s = r\theta, \qquad A = \tfrac12r^2\theta$
In $s = r\theta, \qquad A = \tfrac12r^2\theta$, what does each symbol mean?::$\theta$ is in radians.
When do you use: Arc and sector?::Use for circle sectors and segments.
Write the equation for: Compound angles::$\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B, \quad \cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$
In $\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B, \quad \cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$, what does each symbol mean?::$A$, $B$ are any angles.
When do you use: Compound angles?::Use to expand or to find exact values like $\sin 75°$.
Write the equation for: Double angles::$\sin2A = 2\sin A\cos A, \quad \cos2A = 1 - 2\sin^2A = 2\cos^2A - 1$
In $\sin2A = 2\sin A\cos A, \quad \cos2A = 1 - 2\sin^2A = 2\cos^2A - 1$, what does each symbol mean?::$A$ is any angle.
When do you use: Double angles?::Use to solve equations with $2x$ and in integration.
Write the equation for: Harmonic form::$a\sin x + b\cos x = R\sin(x + \alpha), \quad R = \sqrt{a^2 + b^2}, \ \tan\alpha = \frac ba$
In $a\sin x + b\cos x = R\sin(x + \alpha), \quad R = \sqrt{a^2 + b^2}, \ \tan\alpha = \frac ba$, what does each symbol mean?::$a, b > 0$.
When do you use: Harmonic form?::Use to find maxima and solve equations.

## Key facts
#flashcards/oc/ch16/facts
$\frac{\pi}{3}$ in degrees?::60°.
Arc length, $r = 5$, $\theta = 0.8$?::4.
$1 + \tan^2 x =$?::$\sec^2 x$.
$\sin 2A =$?::$2\sin A\cos A$.
Max of $3\sin x + 4\cos x$?::5.
$\cos\theta$ for small $\theta$?::$1 - \frac{\theta^2}{2}$.

## Explain why
#flashcards/oc/ch16/why
Why must calculus with trig use radians?::$\frac{d}{dx}\sin x = \cos x$ relies on $\frac{\sin h}{h} \to 1$, which is only true when $h$ is in radians.
Why is the maximum of $a\sin x + b\cos x$ equal to $\sqrt{a^2 + b^2}$?::It equals $R\sin(x + \alpha)$ and $\sin$ has maximum 1.

## True or false
#flashcards/oc/ch16/truefalse
True or false: $\cos 2A = 1 - 2\cos^2A$.::False. It is $1 - 2\sin^2A$ or $2\cos^2A - 1$.
True or false: $\sec x$ is undefined at $x = \frac\pi2$.::True. $\cos\frac\pi2 = 0$.
True or false: $\arccos$ has range $[0, \pi]$.::True. Restricted to make it a function.
True or false: $\tan(A + B) = \tan A + \tan B$.::False. Divide by $1 - \tan A\tan B$.

## Quick questions
#flashcards/oc/ch16/mcq
$\sin 75° =$::$\frac{\sqrt6 + \sqrt2}{4}$ ($\sin(45° + 30°)$.)
Area of a sector with $r = 6$ and $\theta = \frac\pi3$:::$6\pi$ ($\frac12 \times 36 \times \frac\pi3$.)

## Cause and effect
#flashcards/oc/ch16/cause
What does this lead to: Dividing $\sin^2 + \cos^2 = 1$ by $\cos^2$?::$\tan^2 + 1 = \sec^2$
What does this lead to: Equation with $\cos2x$ and $\sin x$?::Use $\cos 2x = 1 - 2\sin^2x$
What does this lead to: $\theta$ is small and in radians?::$\sin\theta \approx \theta$
What does this lead to: Writing in harmonic form?::Max and min are $\pm R$

## Common mistakes
#flashcards/oc/ch16/mistakes
What is wrong with: "$\sin 2x = 2\sin x$."::$\sin2x = 2\sin x\cos x$.
What is wrong with: "Arc length with $\theta = 60$: $s = 60r$."::Convert: $\theta = \frac\pi3$, $s = \frac{\pi r}{3}$.

## Sequences
#flashcards/oc/ch16/order
Put in order: Writing $a\sin x + b\cos x$ as $R\sin(x + \alpha)$::Expand $R\sin(x + \alpha) = R\sin x\cos\alpha + R\cos x\sin\alpha$ → Compare: $R\cos\alpha = a$, $R\sin\alpha = b$ → Square and add: $R = \sqrt{a^2 + b^2}$ → Divide: $\tan\alpha = \frac ba$ → Write the final form

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
