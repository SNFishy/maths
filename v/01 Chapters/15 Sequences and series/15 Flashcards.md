---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 15
page: "flashcards"
tags: ["oc/ch15", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] **Flashcards** [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Flashcards|◀ 14]] [[16 Flashcards|16 ▶]]

# 15 · Flashcards

> [!lede]
> 44 flashcards for chapter 15. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch15/definitions
Define: Sequence::An ordered list of numbers $u_1, u_2, u_3, \ldots$.
Define: Recurrence relation::A rule giving each term from the previous one(s), such as $u_{n+1} = 2u_n + 1$.
Define: Arithmetic sequence::A sequence with a constant difference $d$ between consecutive terms.
Define: Geometric sequence::A sequence with a constant ratio $r$ between consecutive terms.
Define: Series::The sum of the terms of a sequence.
Define: Sum to infinity::The limit of $S_n$ as $n \to \infty$, existing for a geometric series when $|r| < 1$.
Define: Periodic sequence::A sequence that repeats: $u_{n+k} = u_n$ for some period $k$.

## Name the term
#flashcards/oc/ch15/terms
Which term means: An ordered list of numbers $u_1, u_2, u_3, \ldots$.::Sequence
Which term means: A rule giving each term from the previous one(s), such as $u_{n+1} = 2u_n + 1$.::Recurrence relation
Which term means: A sequence with a constant difference $d$ between consecutive terms.::Arithmetic sequence
Which term means: A sequence with a constant ratio $r$ between consecutive terms.::Geometric sequence
Which term means: The sum of the terms of a sequence.::Series
Which term means: The limit of $S_n$ as $n \to \infty$, existing for a geometric series when $|r| < 1$.::Sum to infinity
Which term means: A sequence that repeats: $u_{n+k} = u_n$ for some period $k$.::Periodic sequence

## Equations
#flashcards/oc/ch15/equations
Write the equation for: Arithmetic sequence::$u_n = a + (n-1)d, \qquad S_n = \frac n2\big(2a + (n-1)d\big)$
In $u_n = a + (n-1)d, \qquad S_n = \frac n2\big(2a + (n-1)d\big)$, what does each symbol mean?::$a$ is the first term and $d$ the common difference.
When do you use: Arithmetic sequence?::Use for constant-difference sequences.
Write the equation for: Geometric sequence::$u_n = ar^{n-1}, \qquad S_n = \frac{a(1 - r^n)}{1 - r}$
In $u_n = ar^{n-1}, \qquad S_n = \frac{a(1 - r^n)}{1 - r}$, what does each symbol mean?::$r \ne 1$ is the common ratio.
When do you use: Geometric sequence?::Use for constant-ratio sequences.
Write the equation for: Sum to infinity::$S_\infty = \frac{a}{1 - r}$
In $S_\infty = \frac{a}{1 - r}$, what does each symbol mean?::$|r| < 1$.
When do you use: Sum to infinity?::Use for convergent geometric series.

## Key facts
#flashcards/oc/ch15/facts
10th term of $3, 7, 11, \ldots$?::39.
$\sum_{r=1}^{100} r$?::5050.
$S_\infty$ of $1 + \frac13 + \frac19 + \cdots$?::$\frac32$.
Condition for $S_\infty$ to exist?::$|r| < 1$.
Number of terms in $\sum_{r=5}^{20}$?::16.
$u_{n+1} = -u_n$, $u_1 = 2$: period?::2.

## Explain why
#flashcards/oc/ch15/why
Why does a geometric series only converge when $|r| < 1$?::$S_n = \frac{a(1 - r^n)}{1 - r}$ and $r^n \to 0$ only if $|r| < 1$; otherwise the terms don't shrink and the sum grows or oscillates.
Why is $S_n = \frac n2(a + l)$ for an AP?::Write the sum forwards and backwards and add: every pair sums to $a + l$ and there are $n$ pairs, giving $2S_n = n(a + l)$.

## True or false
#flashcards/oc/ch15/truefalse
True or false: $2, 6, 18, 54$ is arithmetic.::False. It is geometric with $r = 3$.
True or false: $\sum_{r=1}^n 1 = n$.::True. Adding $n$ ones.
True or false: A GP with $r = -0.5$ has a sum to infinity.::True. $|r| < 1$.
True or false: The $n$th term of a GP is $ar^n$.::False. It is $ar^{n-1}$.

## Quick questions
#flashcards/oc/ch15/mcq
The sum of the first 20 terms of $5, 8, 11, \ldots$ is::$670$ ($\frac{20}{2}(10 + 19\times3) = 10\times67$.)
A GP has $a = 6$ and $S_\infty = 9$. Find $r$.::$\frac13$ ($9 = \frac{6}{1 - r}$.)

## Cause and effect
#flashcards/oc/ch15/cause
What does this lead to: $|r| < 1$?::The geometric series converges
What does this lead to: $d < 0$ in an AP?::The sequence is decreasing
What does this lead to: Dividing by $\ln r$ with $0 < r < 1$?::The inequality sign flips
What does this lead to: Writing the AP sum backwards and adding?::Each pair gives $a + l$

## Common mistakes
#flashcards/oc/ch15/mistakes
What is wrong with: "$S_\infty = \frac{a}{1 - r}$ for $r = 2$."::Needs $|r| < 1$; for $r = 2$ the series diverges.
What is wrong with: "$\sum_{r=3}^{10}$ has 7 terms."::It has $10 - 3 + 1 = 8$ terms.

## Sequences
#flashcards/oc/ch15/order
Put in order: Finding when a geometric quantity first exceeds $k$::Write the inequality $ar^{n-1} > k$ → Divide by $a$ → Take logs of both sides → Divide by $\ln r$, flipping the sign if $r < 1$ → Round up to the next integer

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
