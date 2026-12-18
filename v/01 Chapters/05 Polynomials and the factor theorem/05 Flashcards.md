---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 5
page: "flashcards"
tags: ["oc/ch05", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] **Flashcards** [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Flashcards|◀ 4]] [[06 Flashcards|6 ▶]]

# 5 · Flashcards

> [!lede]
> 38 flashcards for chapter 5. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch05/definitions
Define: Polynomial::A finite sum of terms $a_kx^k$ with non-negative integer powers.
Define: Degree::The highest power of $x$ in a polynomial.
Define: Quotient::The result of dividing one polynomial by another, apart from the remainder.
Define: Remainder theorem::The remainder when $f(x)$ is divided by $(x - a)$ is $f(a)$.
Define: Factor theorem::$(x - a)$ is a factor of $f(x)$ if and only if $f(a) = 0$.
Define: Repeated root::A root $a$ where $(x - a)^2$ divides $f(x)$; the graph touches the axis there.

## Name the term
#flashcards/oc/ch05/terms
Which term means: A finite sum of terms $a_kx^k$ with non-negative integer powers.::Polynomial
Which term means: The highest power of $x$ in a polynomial.::Degree
Which term means: The result of dividing one polynomial by another, apart from the remainder.::Quotient
Which term means: The remainder when $f(x)$ is divided by $(x - a)$ is $f(a)$.::Remainder theorem
Which term means: $(x - a)$ is a factor of $f(x)$ if and only if $f(a) = 0$.::Factor theorem
Which term means: A root $a$ where $(x - a)^2$ divides $f(x)$; the graph touches the axis there.::Repeated root

## Equations
#flashcards/oc/ch05/equations
Write the equation for: Division identity::$f(x) = (x - a)\,q(x) + r$
In $f(x) = (x - a)\,q(x) + r$, what does each symbol mean?::$q(x)$ is the quotient and $r$ the remainder.
When do you use: Division identity?::Use it with $x = a$ to get the remainder theorem.
Write the equation for: Factor theorem::$f(a) = 0 \iff (x - a) \text{ is a factor of } f(x)$
In $f(a) = 0 \iff (x - a) \text{ is a factor of } f(x)$, what does each symbol mean?::$f$ is a polynomial.
When do you use: Factor theorem?::Use it to find factors by trying divisors of the constant term.

## Key facts
#flashcards/oc/ch05/facts
If $f(3) = 0$, what is a factor of $f(x)$?::$(x - 3)$.
What is the remainder when $x^3 + 1$ is divided by $(x - 2)$?::$f(2) = 9$.
Which values should you try to find a factor of $x^3 - 4x^2 + x + 6$?::Divisors of 6: $\pm1, \pm2, \pm3, \pm6$.
When is $(2x - 1)$ a factor of $f(x)$?::When $f\left(\frac12\right) = 0$.
What does the graph do at a repeated root?::It touches the $x$-axis.

## Explain why
#flashcards/oc/ch05/why
Why does the remainder theorem work?::Write $f(x) = (x - a)q(x) + r$. Putting $x = a$ makes the first term zero. So $f(a) = r$.
Why do you try divisors of the constant term when looking for integer roots?::If $(x - a)$ is a factor of a polynomial with integer coefficients and leading coefficient 1, then $a$ times the other constant terms gives the constant term. So an integer root must divide the constant term.

## True or false
#flashcards/oc/ch05/truefalse
True or false: $(x + 1)$ is a factor of $x^3 + 1$.::True. $f(-1) = 0$.
True or false: The remainder when $f(x)$ is divided by $(x - 4)$ is $f(-4)$.::False. It is $f(4)$.
True or false: A cubic always has at least one real root.::True. Its ends go to $\pm\infty$ in opposite directions, so it crosses the axis.
True or false: $y = (x - 1)^2(x + 2)$ crosses the $x$-axis at $x = 1$.::False. Repeated root: it touches.

## Quick questions
#flashcards/oc/ch05/mcq
Find the remainder when $2x^3 - 3x + 4$ is divided by $(x + 2)$.::$-6$ ($f(-2) = -16 + 6 + 4 = -6$.)
$(x - 2)$ is a factor of $x^3 + kx - 6$. Find $k$.::$-1$ ($8 + 2k - 6 = 0$.)

## Cause and effect
#flashcards/oc/ch05/cause
What does this lead to: $f(a) = 0$?::$(x - a)$ is a factor
What does this lead to: $f(a) = 5$?::Dividing by $(x - a)$ leaves remainder 5
What does this lead to: A squared factor $(x - a)^2$?::The graph touches the axis at $x = a$
What does this lead to: A positive leading coefficient on a cubic?::The graph rises to the right

## Common mistakes
#flashcards/oc/ch05/mistakes
What is wrong with: "$(x - 2)$ is a factor because $f(-2) = 0$."::$f(-2) = 0$ means $(x + 2)$ is a factor.
What is wrong with: "Dividing $x^3 - 8$ by $(x - 2)$ without a gap for $x^2$ and $x$ terms."::Write $x^3 + 0x^2 + 0x - 8$ so the columns line up.

## Sequences
#flashcards/oc/ch05/order
Put in order: Factorising a cubic::Try divisors of the constant term until $f(a) = 0$ → Write down the factor $(x - a)$ → Divide $f(x)$ by $(x - a)$ to get a quadratic → Factorise the quadratic → Write $f(x)$ as a product of three linear factors

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
