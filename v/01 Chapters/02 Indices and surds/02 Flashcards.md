---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 2
page: "flashcards"
tags: ["oc/ch02", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] **Flashcards** [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Flashcards|◀ 1]] [[03 Flashcards|3 ▶]]

# 2 · Flashcards

> [!lede]
> 62 flashcards for chapter 2. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch02/definitions
Define: Index::The power to which a base is raised; in $a^n$, $n$ is the index.
Define: Negative index::$a^{-n} = \frac1{a^n}$, the reciprocal of the positive power.
Define: Fractional index::$a^{1/n}$ is the $n$th root of $a$, and $a^{m/n} = (\sqrt[n]a)^m$.
Define: Surd::An irrational root, such as $\sqrt2$, left in root form to keep an answer exact.
Define: Exact value::A value written without rounding, using fractions, surds, $\pi$ or logs.
Define: Rationalising the denominator::Rewriting a fraction so that its denominator has no surds.
Define: Conjugate::For $a + \sqrt b$, the conjugate is $a - \sqrt b$; their product $a^2 - b$ is rational.

## Name the term
#flashcards/oc/ch02/terms
Which term means: The power to which a base is raised; in $a^n$, $n$ is the index.::Index
Which term means: $a^{-n} = \frac1{a^n}$, the reciprocal of the positive power.::Negative index
Which term means: $a^{1/n}$ is the $n$th root of $a$, and $a^{m/n} = (\sqrt[n]a)^m$.::Fractional index
Which term means: An irrational root, such as $\sqrt2$, left in root form to keep an answer exact.::Surd
Which term means: A value written without rounding, using fractions, surds, $\pi$ or logs.::Exact value
Which term means: Rewriting a fraction so that its denominator has no surds.::Rationalising the denominator
Which term means: For $a + \sqrt b$, the conjugate is $a - \sqrt b$; their product $a^2 - b$ is rational.::Conjugate

## Equations
#flashcards/oc/ch02/equations
Write the equation for: Multiplying and dividing powers::$a^m \times a^n = a^{m+n}, \qquad a^m \div a^n = a^{m-n}$
In $a^m \times a^n = a^{m+n}, \qquad a^m \div a^n = a^{m-n}$, what does each symbol mean?::$a$ is the base and $m, n$ are any indices.
When do you use: Multiplying and dividing powers?::Use it only when the bases are the same.
Write the equation for: Power of a power::$(a^m)^n = a^{mn}$
In $(a^m)^n = a^{mn}$, what does each symbol mean?::$a$ is the base.
When do you use: Power of a power?::Use it to simplify expressions like $(x^3)^4 = x^{12}$.
Write the equation for: Fractional and negative indices::$a^{-n} = \frac1{a^n}, \qquad a^{m/n} = \left(\sqrt[n]{a}\right)^m$
In $a^{-n} = \frac1{a^n}, \qquad a^{m/n} = \left(\sqrt[n]{a}\right)^m$, what does each symbol mean?::$n \ne 0$.
When do you use: Fractional and negative indices?::Use it to evaluate powers like $8^{-2/3} = \frac14$.
Write the equation for: Multiplying surds::$\sqrt{ab} = \sqrt a\,\sqrt b$
In $\sqrt{ab} = \sqrt a\,\sqrt b$, what does each symbol mean?::$a, b \ge 0$.
When do you use: Multiplying surds?::Use it to simplify surds by taking out square factors.
Write the equation for: Conjugate product::$(a + \sqrt b)(a - \sqrt b) = a^2 - b$
In $(a + \sqrt b)(a - \sqrt b) = a^2 - b$, what does each symbol mean?::$a$ and $b$ are rational.
When do you use: Conjugate product?::Use it to rationalise a denominator of the form $a \pm \sqrt b$.

## Key facts
#flashcards/oc/ch02/facts
What is $a^0$ for $a \ne 0$?::1.
What is $9^{-1/2}$?::$\frac13$.
Simplify $\sqrt{50}$.::$5\sqrt2$.
What do you multiply by to rationalise $\frac{1}{2 + \sqrt3}$?::The conjugate $2 - \sqrt3$ (top and bottom).
What is $(\sqrt5)^2$?::5.
Write $\frac{1}{\sqrt x}$ as a power of $x$.::$x^{-1/2}$.
What is $32^{3/5}$?::$(\sqrt[5]{32})^3 = 2^3 = 8$.
How do you solve $9^x = 27$?::Write both as powers of 3: $3^{2x} = 3^3$, so $x = \frac32$.

## Explain why
#flashcards/oc/ch02/why
Why is $a^0 = 1$?::By the division law $a^n \div a^n = a^{n-n} = a^0$. But any non-zero number divided by itself is 1. So $a^0$ must be 1 for the laws to stay consistent.
Why does multiplying by the conjugate remove a surd from the denominator?::The product $(a + \sqrt b)(a - \sqrt b)$ is a difference of two squares. The surd terms cancel, leaving $a^2 - b$, which is rational.
Why do exam questions often ask for exact answers in surd form?::A decimal is rounded and loses accuracy. A surd is the exact value, so later working and the final answer stay precise.

## True or false
#flashcards/oc/ch02/truefalse
True or false: $\sqrt{9 + 16} = 3 + 4$.::False. $\sqrt{25} = 5$, not 7: roots don't split over addition.
True or false: $(-8)^{1/3} = -2$.::True. $(-2)^3 = -8$; cube roots of negatives exist.
True or false: $2^{-3} = -8$.::False. $2^{-3} = \frac18$.
True or false: $\sqrt{12} \times \sqrt3 = 6$.::True. $\sqrt{36} = 6$.
True or false: $x^2 \times x^3 = x^6$.::False. Add the powers: $x^5$.
True or false: $\frac{1}{\sqrt2} = \frac{\sqrt2}{2}$.::True. Multiply top and bottom by $\sqrt2$.
True or false: $3\sqrt2 + 2\sqrt3 = 5\sqrt5$.::False. Unlike surds do not combine.
True or false: $4^{1/2} \times 8^{1/3} = 4$.::True. $2 \times 2 = 4$.

## Quick questions
#flashcards/oc/ch02/mcq
What is $\left(\frac{8}{27}\right)^{-2/3}$?::$\frac94$ (Flip to $\left(\frac{27}{8}\right)^{2/3}$; cube root $\frac32$; square $\frac94$.)
Which is equal to $\sqrt{48}$?::$4\sqrt3$ ($48 = 16 \times 3$. ($2\sqrt{12}$ is equal but not simplified.))
Simplify $\dfrac{x^5 \times x^{-2}}{x^{1/2}}$.::$x^{5/2}$ ($5 - 2 - \frac12 = \frac52$.)
Rationalise $\dfrac{2}{\sqrt5 - 1}$.::$\dfrac{\sqrt5 + 1}{2}$ (Multiply by $\sqrt5 + 1$: $\frac{2(\sqrt5+1)}{4}$.)

## Cause and effect
#flashcards/oc/ch02/cause
What does this lead to: A negative index?::Take the reciprocal
What does this lead to: A fractional index $\frac1n$?::Take the $n$th root
What does this lead to: Multiplying powers of the same base?::Add the indices
What does this lead to: A surd in the denominator?::Multiply by the conjugate
What does this lead to: A square factor inside a root?::Take its square root outside

## Common mistakes
#flashcards/oc/ch02/mistakes
What is wrong with: "$\sqrt{a^2 + b^2} = a + b$."::Roots do not split over addition; $\sqrt{9+16} = 5$, not 7.
What is wrong with: "$5^{-2} = -25$."::A negative index means reciprocal: $5^{-2} = \frac{1}{25}$.
What is wrong with: "$x^3 \times x^4 = x^{12}$."::Multiply powers of the same base by adding: $x^7$.
What is wrong with: "To rationalise $\frac1{2 + \sqrt3}$, multiply by $\sqrt3$."::Multiply by the conjugate $2 - \sqrt3$.

## Sequences
#flashcards/oc/ch02/order
Put in order: Evaluating $a^{-m/n}$ by hand::Use the minus sign to take the reciprocal → Take the $n$th root → Raise to the power $m$ → Simplify the fraction

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
