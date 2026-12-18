---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 28
page: "flashcards"
tags: ["oc/ch28", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] **Flashcards** [[28 Practice Questions|Questions]] [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Flashcards|◀ 27]] [[29 Flashcards|29 ▶]]

# 28 · Flashcards

> [!lede]
> 49 flashcards for chapter 28. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch28/definitions
Define: Complex number::A number $z = x + iy$ with real $x, y$ and $i^2 = -1$.
Define: Complex conjugate::$z^* = x - iy$, the reflection of $z$ in the real axis.
Define: Modulus of a complex number::$|z| = \sqrt{x^2 + y^2}$, its distance from the origin.
Define: Argument::The angle $\arg z$ from the positive real axis to $z$, usually in $(-\pi, \pi]$.
Define: Argand diagram::A plane with real and imaginary axes for plotting complex numbers.
Define: De Moivre's theorem::$(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$.
Define: Root of unity::A solution of $z^n = 1$.
Define: Euler's formula::$e^{i\theta} = \cos\theta + i\sin\theta$.

## Name the term
#flashcards/oc/ch28/terms
Which term means: A number $z = x + iy$ with real $x, y$ and $i^2 = -1$.::Complex number
Which term means: $z^* = x - iy$, the reflection of $z$ in the real axis.::Complex conjugate
Which term means: $|z| = \sqrt{x^2 + y^2}$, its distance from the origin.::Modulus of a complex number
Which term means: The angle $\arg z$ from the positive real axis to $z$, usually in $(-\pi, \pi]$.::Argument
Which term means: A plane with real and imaginary axes for plotting complex numbers.::Argand diagram
Which term means: $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$.::De Moivre's theorem
Which term means: A solution of $z^n = 1$.::Root of unity
Which term means: $e^{i\theta} = \cos\theta + i\sin\theta$.::Euler's formula

## Equations
#flashcards/oc/ch28/equations
Write the equation for: Conjugate product::$zz^* = |z|^2$
In $zz^* = |z|^2$, what does each symbol mean?::$z = x + iy$.
When do you use: Conjugate product?::Use to divide complex numbers.
Write the equation for: Exponential form::$z = re^{i\theta} = r(\cos\theta + i\sin\theta)$
In $z = re^{i\theta} = r(\cos\theta + i\sin\theta)$, what does each symbol mean?::$r = |z|$, $\theta = \arg z$.
When do you use: Exponential form?::Use for multiplication, powers and roots.
Write the equation for: De Moivre's theorem::$(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$
In $(\cos\theta + i\sin\theta)^n = \cos n\theta + i\sin n\theta$, what does each symbol mean?::$n$ is an integer.
When do you use: De Moivre's theorem?::Use for powers and multiple angle identities.
Write the equation for: $n$th roots::$z^n = re^{i\theta} \Rightarrow z = r^{1/n}e^{i(\theta + 2\pi k)/n}$
In $z^n = re^{i\theta} \Rightarrow z = r^{1/n}e^{i(\theta + 2\pi k)/n}$, what does each symbol mean?::$k = 0, 1, \ldots, n - 1$.
When do you use: $n$th roots?::Use to find all $n$ roots.

## Key facts
#flashcards/oc/ch28/facts
$i^3$?::$-i$.
$|3 + 4i|$?::5.
$\arg(i)$?::$\frac\pi2$.
$(2 + i)(2 - i)$?::5.
$e^{i\pi}$?::$-1$.
Sum of the 5th roots of unity?::0.

## Explain why
#flashcards/oc/ch28/why
Why do non-real roots of real polynomials come in conjugate pairs?::Taking the conjugate of $p(z) = 0$ gives $p(z^*) = 0$ because the coefficients are real, so $z^*$ is also a root.
Why does multiplying complex numbers add arguments?::$r_1e^{i\theta_1}r_2e^{i\theta_2} = r_1r_2e^{i(\theta_1 + \theta_2)}$ by the laws of indices.

## True or false
#flashcards/oc/ch28/truefalse
True or false: $|z_1z_2| = |z_1||z_2|$.::True. Moduli multiply.
True or false: $\arg(z_1 + z_2) = \arg z_1 + \arg z_2$.::False. Arguments add for products, not sums.
True or false: $z^4 = 1$ has four distinct roots.::True. $\pm1$, $\pm i$.
True or false: $i^{2}$ is imaginary.::False. $i^2 = -1$ is real.

## Quick questions
#flashcards/oc/ch28/mcq
$\frac{3 + i}{1 - i} =$::$1 + 2i$ (Multiply by $\frac{1 + i}{1 + i}$: $\frac{2 + 4i}{2}$.)
The locus $|z - 2i| = 3$ is::a circle centre $(0, 2)$ radius 3 (Distance from $2i$ is 3.)

## Cause and effect
#flashcards/oc/ch28/cause
What does this lead to: Multiplying by $i$?::Rotation by $\frac\pi2$ anticlockwise
What does this lead to: Real coefficients and a root $2 + i$?::$2 - i$ is also a root
What does this lead to: Raising $re^{i\theta}$ to the $n$th power?::Modulus $r^n$, argument $n\theta$
What does this lead to: Taking the conjugate?::Reflection in the real axis

## Common mistakes
#flashcards/oc/ch28/mistakes
What is wrong with: "$\arg(-3) = 0$."::$-3$ is on the negative real axis: $\arg = \pi$.
What is wrong with: "$\frac{1}{1 + i} = 1 - i$."::It is $\frac{1 - i}{2}$.

## Sequences
#flashcards/oc/ch28/order
Put in order: Solving $z^n = w$::Write $w$ in the form $re^{i\theta}$ → Add $2\pi k$ to the argument → Take the $n$th root of $r$ and divide the argument by $n$ → List $k = 0, \ldots, n - 1$ → Adjust arguments into $(-\pi, \pi]$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
