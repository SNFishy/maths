---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 22
page: "flashcards"
tags: ["oc/ch22", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] **Flashcards** [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Flashcards|◀ 21]] [[23 Flashcards|23 ▶]]

# 22 · Flashcards

> [!lede]
> 43 flashcards for chapter 22. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch22/definitions
Define: Discrete random variable::A variable taking countable values, each with a probability.
Define: Binomial distribution::The distribution of the number of successes in $n$ independent trials with constant success probability $p$.
Define: Null hypothesis::$H_0$, the default claim about a parameter, assumed true for the test.
Define: Alternative hypothesis::$H_1$, the claim accepted if $H_0$ is rejected.
Define: Significance level::The threshold probability $\alpha$ for rejecting $H_0$.
Define: p-value::The probability, under $H_0$, of a result at least as extreme as that observed.
Define: Critical region::The set of test-statistic values that lead to rejecting $H_0$.
Define: Actual significance level::The probability of the test statistic falling in the critical region when $H_0$ is true.

## Name the term
#flashcards/oc/ch22/terms
Which term means: A variable taking countable values, each with a probability.::Discrete random variable
Which term means: The distribution of the number of successes in $n$ independent trials with constant success probability $p$.::Binomial distribution
Which term means: $H_0$, the default claim about a parameter, assumed true for the test.::Null hypothesis
Which term means: $H_1$, the claim accepted if $H_0$ is rejected.::Alternative hypothesis
Which term means: The threshold probability $\alpha$ for rejecting $H_0$.::Significance level
Which term means: The probability, under $H_0$, of a result at least as extreme as that observed.::p-value
Which term means: The set of test-statistic values that lead to rejecting $H_0$.::Critical region
Which term means: The probability of the test statistic falling in the critical region when $H_0$ is true.::Actual significance level

## Equations
#flashcards/oc/ch22/equations
Write the equation for: Binomial probability::$P(X = r) = \binom nr p^r(1 - p)^{n-r}$
In $P(X = r) = \binom nr p^r(1 - p)^{n-r}$, what does each symbol mean?::$X \sim B(n, p)$, $r = 0, 1, \ldots, n$.
When do you use: Binomial probability?::Use for exact binomial probabilities.
Write the equation for: Binomial mean and variance::$E(X) = np, \qquad \mathrm{Var}(X) = np(1 - p)$
In $E(X) = np, \qquad \mathrm{Var}(X) = np(1 - p)$, what does each symbol mean?::$X \sim B(n, p)$.
When do you use: Binomial mean and variance?::Use to summarise a binomial.

## Key facts
#flashcards/oc/ch22/facts
Conditions for $B(n, p)$?::Fixed $n$, independent trials, two outcomes, constant $p$.
$E(X)$ for $B(20, 0.4)$?::8.
$\mathrm{Var}(X)$ for $B(20, 0.4)$?::4.8.
$P(X \ge 3)$ in terms of cumulative?::$1 - P(X \le 2)$.
Reject $H_0$ when?::p-value $< \alpha$.
Two-tailed 5% test: each tail?::2.5%.

## Explain why
#flashcards/oc/ch22/why
Why is the actual significance level usually below the nominal one for a binomial test?::The distribution is discrete, so tail probabilities jump; the critical region is the largest whose probability is still at most $\alpha$.
Why do we say "insufficient evidence to reject $H_0$" rather than "$H_0$ is true"?::The test only measures how surprising the data are under $H_0$; failing to find surprise doesn't prove $H_0$.

## True or false
#flashcards/oc/ch22/truefalse
True or false: The number of sixes in 30 dice rolls is binomial.::True. Independent trials, constant $p = \frac16$.
True or false: Drawing cards without replacement and counting aces is binomial.::False. $p$ changes; trials not independent.
True or false: $H_1: p > 0.3$ is one-tailed.::True. Only one direction.
True or false: A p-value is the probability $H_0$ is true.::False. It is $P(\text{data this extreme} \mid H_0)$.

## Quick questions
#flashcards/oc/ch22/mcq
$X \sim B(5, 0.2)$. $P(X = 0) =$::$0.32768$ ($0.8^5$.)
A one-tailed test at 5% gives p-value $0.031$. The conclusion is::Reject $H_0$ ($0.031 < 0.05$.)

## Cause and effect
#flashcards/oc/ch22/cause
What does this lead to: Trials are not independent?::The binomial model is invalid
What does this lead to: p-value less than significance level?::Reject $H_0$
What does this lead to: Two-tailed test at 5%?::Compare each tail with 2.5%
What does this lead to: Discrete test statistic?::Actual significance level below nominal

## Common mistakes
#flashcards/oc/ch22/mistakes
What is wrong with: "$P(X > 4) = 1 - P(X \le 3)$."::$P(X > 4) = 1 - P(X \le 4)$.
What is wrong with: "$H_0: \hat p = 0.3$."::Hypotheses are about the population parameter $p$.

## Sequences
#flashcards/oc/ch22/order
Put in order: Carrying out a binomial hypothesis test::State $H_0$ and $H_1$ in terms of $p$ → State the distribution of $X$ under $H_0$ → Find the p-value (or the critical region) → Compare with the significance level → Conclude in context

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
