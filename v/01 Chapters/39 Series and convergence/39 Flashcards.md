---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 39
page: "flashcards"
tags: ["oc/ch39", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] **Flashcards** [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Flashcards|◀ 38]] [[40 Flashcards|40 ▶]]

# 39 · Flashcards

> [!lede]
> 44 flashcards for chapter 39. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch39/definitions
Define: Convergent series::A series whose sequence of partial sums converges.
Define: Harmonic series::$\sum\frac1n$, which diverges.
Define: p-series::$\sum\frac{1}{n^p}$, convergent iff $p > 1$.
Define: Ratio test::If $|a_{n+1}/a_n| \to L < 1$ the series converges absolutely; if $L > 1$ it diverges.
Define: Absolute convergence::Convergence of $\sum|a_n|$.
Define: Conditional convergence::Convergence of $\sum a_n$ without convergence of $\sum|a_n|$.
Define: Radius of convergence::The $R$ such that a power series converges for $|x - a| < R$ and diverges for $|x - a| > R$.

## Name the term
#flashcards/oc/ch39/terms
Which term means: A series whose sequence of partial sums converges.::Convergent series
Which term means: $\sum\frac1n$, which diverges.::Harmonic series
Which term means: $\sum\frac{1}{n^p}$, convergent iff $p > 1$.::p-series
Which term means: If $|a_{n+1}/a_n| \to L < 1$ the series converges absolutely; if $L > 1$ it diverges.::Ratio test
Which term means: Convergence of $\sum|a_n|$.::Absolute convergence
Which term means: Convergence of $\sum a_n$ without convergence of $\sum|a_n|$.::Conditional convergence
Which term means: The $R$ such that a power series converges for $|x - a| < R$ and diverges for $|x - a| > R$.::Radius of convergence

## Equations
#flashcards/oc/ch39/equations
Write the equation for: Ratio test::$L = \lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|:\quad L < 1 \Rightarrow \text{converges},\ L > 1 \Rightarrow \text{diverges}$
In $L = \lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|:\quad L < 1 \Rightarrow \text{converges},\ L > 1 \Rightarrow \text{diverges}$, what does each symbol mean?::$L = 1$ is inconclusive.
When do you use: Ratio test?::Use for factorials and exponentials.
Write the equation for: $p$-series::$\sum_{n=1}^\infty\frac{1}{n^p}\ \text{converges} \iff p > 1$
In $\sum_{n=1}^\infty\frac{1}{n^p}\ \text{converges} \iff p > 1$, what does each symbol mean?::$p$ is real.
When do you use: $p$-series?::Use as a comparison benchmark.
Write the equation for: Radius of convergence::$R = \lim_{n\to\infty}\left|\frac{c_n}{c_{n+1}}\right|$
In $R = \lim_{n\to\infty}\left|\frac{c_n}{c_{n+1}}\right|$, what does each symbol mean?::the limit exists.
When do you use: Radius of convergence?::Use for power series.

## Key facts
#flashcards/oc/ch39/facts
Does $\sum\frac1n$ converge?::No.
Does $\sum\frac1{n^2}$ converge?::Yes ($\frac{\pi^2}{6}$).
$\sum\frac{(-1)^{n+1}}{n}$?::Converges conditionally to $\ln2$.
Ratio test result $L = 1$?::Inconclusive.
Radius of $\sum\frac{x^n}{n!}$?::Infinite.
Radius of $\sum nx^n$?::1.

## Explain why
#flashcards/oc/ch39/why
Why does the harmonic series diverge?::Group terms: $\frac12 + (\frac13 + \frac14) + (\frac15 + \cdots + \frac18) + \cdots$; each group is at least $\frac12$, so the sum exceeds any bound.
Why does absolute convergence imply convergence?::$0 \le a_n + |a_n| \le 2|a_n|$, so $\sum(a_n + |a_n|)$ converges by comparison, and subtracting $\sum|a_n|$ leaves $\sum a_n$ convergent.

## True or false
#flashcards/oc/ch39/truefalse
True or false: If $a_n \to 0$ the series converges.::False. The harmonic series is a counterexample.
True or false: A convergent geometric series has $|r| < 1$.::True. Otherwise terms don't shrink.
True or false: The ratio test decides $\sum\frac1{n^2}$.::False. $L = 1$, inconclusive.
True or false: Rearranging an absolutely convergent series doesn't change its sum.::True. Only conditional convergence is fragile.

## Quick questions
#flashcards/oc/ch39/mcq
$\sum\frac{n}{n^3 + 1}$::converges by comparison with $\sum\frac1{n^2}$ (Terms behave like $\frac{1}{n^2}$.)
The radius of convergence of $\sum\frac{x^n}{3^n}$ is::$3$ ($\left|\frac{c_n}{c_{n+1}}\right| = 3$.)

## Cause and effect
#flashcards/oc/ch39/cause
What does this lead to: $a_n \not\to 0$?::The series diverges
What does this lead to: Ratio limit $L < 1$?::Absolute convergence
What does this lead to: $b_n$ decreasing to 0?::$\sum(-1)^nb_n$ converges
What does this lead to: Series converges but not absolutely?::Rearrangements can change its sum

## Common mistakes
#flashcards/oc/ch39/mistakes
What is wrong with: "$\sum\frac{1}{n^{1.01}}$ diverges because it's like the harmonic series."::$p = 1.01 > 1$, so it converges.
What is wrong with: "Ratio test gives 1, so the series diverges."::$L = 1$ tells you nothing.

## Sequences
#flashcards/oc/ch39/order
Put in order: Choosing a convergence test::Check whether $a_n \to 0$ (if not, it diverges) → If the signs alternate, try the alternating series test → If there are factorials or $n$th powers, try the ratio or root test → If terms look like $\frac{1}{n^p}$, compare with a $p$-series → If terms are $f(n)$ with $f$ easy to integrate, try the integral test

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
