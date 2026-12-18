---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 30
page: "flashcards"
tags: ["oc/ch30", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] **Flashcards** [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Flashcards|◀ 29]] [[31 Flashcards|31 ▶]]

# 30 · Flashcards

> [!lede]
> 42 flashcards for chapter 30. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch30/definitions
Define: Proof by induction::Proving $P(n)$ for all $n \ge n_0$ by showing $P(n_0)$ and $P(k) \Rightarrow P(k + 1)$.
Define: Basis case::The first value for which the statement is checked directly.
Define: Inductive step::The proof that $P(k)$ implies $P(k + 1)$.
Define: Method of differences::Summing $f(r) - f(r + 1)$ so that terms cancel in pairs.
Define: Telescoping sum::A sum in which consecutive terms cancel, leaving only the first and last.
Define: Symmetric function of roots::An expression in the roots unchanged by permuting them, like $\alpha + \beta + \gamma$.

## Name the term
#flashcards/oc/ch30/terms
Which term means: Proving $P(n)$ for all $n \ge n_0$ by showing $P(n_0)$ and $P(k) \Rightarrow P(k + 1)$.::Proof by induction
Which term means: The first value for which the statement is checked directly.::Basis case
Which term means: The proof that $P(k)$ implies $P(k + 1)$.::Inductive step
Which term means: Summing $f(r) - f(r + 1)$ so that terms cancel in pairs.::Method of differences
Which term means: A sum in which consecutive terms cancel, leaving only the first and last.::Telescoping sum
Which term means: An expression in the roots unchanged by permuting them, like $\alpha + \beta + \gamma$.::Symmetric function of roots

## Equations
#flashcards/oc/ch30/equations
Write the equation for: Standard sums::$\sum_{r=1}^n r = \tfrac12n(n+1), \quad \sum_{r=1}^n r^2 = \tfrac16n(n+1)(2n+1), \quad \sum_{r=1}^n r^3 = \tfrac14n^2(n+1)^2$
In $\sum_{r=1}^n r = \tfrac12n(n+1), \quad \sum_{r=1}^n r^2 = \tfrac16n(n+1)(2n+1), \quad \sum_{r=1}^n r^3 = \tfrac14n^2(n+1)^2$, what does each symbol mean?::$n$ is a positive integer.
When do you use: Standard sums?::Use to sum polynomial series.
Write the equation for: Roots of a cubic::$\alpha + \beta + \gamma = -\frac ba, \quad \alpha\beta + \beta\gamma + \gamma\alpha = \frac ca, \quad \alpha\beta\gamma = -\frac da$
In $\alpha + \beta + \gamma = -\frac ba, \quad \alpha\beta + \beta\gamma + \gamma\alpha = \frac ca, \quad \alpha\beta\gamma = -\frac da$, what does each symbol mean?::$ax^3 + bx^2 + cx + d = 0$.
When do you use: Roots of a cubic?::Use to find symmetric functions of roots.
Write the equation for: Method of differences::$\sum_{r=1}^n\big(f(r) - f(r + 1)\big) = f(1) - f(n + 1)$
In $\sum_{r=1}^n\big(f(r) - f(r + 1)\big) = f(1) - f(n + 1)$, what does each symbol mean?::$f$ is any function.
When do you use: Method of differences?::Use for telescoping sums.

## Key facts
#flashcards/oc/ch30/facts
$\sum_{r=1}^{10} r^2$?::385.
$\sum_{r=1}^{n} r^3$ in terms of $\sum r$?::$\left(\sum r\right)^2$.
Roots of $2x^2 - 6x + 1$: $\alpha + \beta$?::3.
Cubic $x^3 - 4x + 2$: $\alpha\beta\gamma$?::$-2$.
$\frac{1}{r(r+1)}$ in partial fractions?::$\frac1r - \frac1{r+1}$.
Four parts of an induction proof?::Basis, assumption, step, conclusion.

## Explain why
#flashcards/oc/ch30/why
Why does induction prove the statement for every $n$?::The basis gives $P(1)$; the step turns $P(1)$ into $P(2)$, $P(2)$ into $P(3)$, and so on, reaching any $n$ in finitely many steps.
Why does $\alpha + \beta + \gamma = -\frac ba$?::$a(x - \alpha)(x - \beta)(x - \gamma)$ expands to $ax^3 - a(\alpha + \beta + \gamma)x^2 + \cdots$; comparing $x^2$ coefficients gives it.

## True or false
#flashcards/oc/ch30/truefalse
True or false: Checking the first 100 cases proves a statement for all $n$.::False. You need the inductive step.
True or false: $\sum_{r=1}^n r^3 = \left(\frac{n(n + 1)}{2}\right)^2$.::True. Standard result.
True or false: For $ax^2 + bx + c$, $\alpha\beta = -\frac ca$.::False. $\alpha\beta = \frac ca$.
True or false: The method of differences leaves only a few terms.::True. Middle terms cancel.

## Quick questions
#flashcards/oc/ch30/mcq
$\sum_{r=1}^{n}(2r - 1) =$::$n^2$ ($n(n + 1) - n$.)
The roots of $x^3 - 2x^2 + 3x - 5 = 0$ are $\alpha, \beta, \gamma$. $\alpha^2 + \beta^2 + \gamma^2 =$::$-2$ ($2^2 - 2\times3$.)

## Cause and effect
#flashcards/oc/ch30/cause
What does this lead to: $u_r = f(r) - f(r + 1)$?::The sum telescopes
What does this lead to: Substituting $x = \frac u3$?::The new roots are $3\alpha, 3\beta, 3\gamma$
What does this lead to: $P(k) \Rightarrow P(k + 1)$ and $P(1)$ true?::$P(n)$ true for all $n \ge 1$
What does this lead to: Expanding $(\sum\alpha)^2$?::Gives $\sum\alpha^2 + 2\sum\alpha\beta$

## Common mistakes
#flashcards/oc/ch30/mistakes
What is wrong with: "Induction: assume $P(n)$ true for all $n$."::Assume only $P(k)$ for some particular $k$.
What is wrong with: "$\sum_{r=1}^n 3 = 3$."::It is $3n$.

## Sequences
#flashcards/oc/ch30/order
Put in order: Proof by induction::Show the statement is true for $n = 1$ → Assume it is true for $n = k$ → Write the $n = k + 1$ case using the assumption → Simplify to the required form → State the conclusion for all positive integers

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
