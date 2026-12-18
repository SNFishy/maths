---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 57
page: "flashcards"
tags: ["oc/ch57", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> [[57 Source Notes|Source]] [[57 Simple Notes|Simple]] [[57 Derivations|Proofs]] **Flashcards** [[57 Practice Questions|Questions]] [[57 Exam Paper|Paper]] [[57 Definitions|Defs]] [[57 Equations|Eqns]] [[56 Flashcards|◀ 56]] [[58 Flashcards|58 ▶]]

# 57 · Flashcards

> [!lede]
> 58 flashcards for chapter 57. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch57/definitions
Define: Sigma-algebra::A collection of subsets containing the whole set and closed under complements and countable unions.
Define: Measure::A countably additive function from a σ-algebra to $[0, \infty]$ with $\mu(\emptyset) = 0$.
Define: Lebesgue measure::The measure on $\mathbb R$ extending interval length.
Define: Null set::A set of measure zero.
Define: Almost everywhere::Except on a null set.
Define: Measurable function::A function with $\{f > c\}$ measurable for every $c$.
Define: Simple function::A finite linear combination of indicator functions of measurable sets.
Define: Monotone convergence theorem::If $0 \le f_n \uparrow f$ then $\int f_n \to \int f$.
Define: Dominated convergence theorem::If $f_n \to f$ a.e. and $|f_n| \le g$ integrable then $\int f_n \to \int f$.

## Name the term
#flashcards/oc/ch57/terms
Which term means: A collection of subsets containing the whole set and closed under complements and countable unions.::Sigma-algebra
Which term means: A countably additive function from a σ-algebra to $[0, \infty]$ with $\mu(\emptyset) = 0$.::Measure
Which term means: The measure on $\mathbb R$ extending interval length.::Lebesgue measure
Which term means: A set of measure zero.::Null set
Which term means: Except on a null set.::Almost everywhere
Which term means: A function with $\{f > c\}$ measurable for every $c$.::Measurable function
Which term means: A finite linear combination of indicator functions of measurable sets.::Simple function
Which term means: If $0 \le f_n \uparrow f$ then $\int f_n \to \int f$.::Monotone convergence theorem
Which term means: If $f_n \to f$ a.e. and $|f_n| \le g$ integrable then $\int f_n \to \int f$.::Dominated convergence theorem

## Equations
#flashcards/oc/ch57/equations
Write the equation for: Integral of a simple function::$\int\sum_{i=1}^na_i\mathbb 1_{A_i}\,d\mu = \sum_{i=1}^na_i\mu(A_i)$
In $\int\sum_{i=1}^na_i\mathbb 1_{A_i}\,d\mu = \sum_{i=1}^na_i\mu(A_i)$, what does each symbol mean?::the $A_i$ are measurable.
When do you use: Integral of a simple function?::Use as the building block of the integral.
Write the equation for: Dominated convergence::$f_n \to f\ \text{a.e.},\ |f_n| \le g,\ \int g < \infty \Rightarrow \int f_n \to \int f$
In $f_n \to f\ \text{a.e.},\ |f_n| \le g,\ \int g < \infty \Rightarrow \int f_n \to \int f$, what does each symbol mean?::$g$ is integrable.
When do you use: Dominated convergence?::Use to swap limits and integrals.
Write the equation for: Hölder's inequality::$\int|fg| \le \left(\int|f|^p\right)^{1/p}\left(\int|g|^q\right)^{1/q}$
In $\int|fg| \le \left(\int|f|^p\right)^{1/p}\left(\int|g|^q\right)^{1/q}$, what does each symbol mean?::$\frac1p + \frac1q = 1$.
When do you use: Hölder's inequality?::Use to bound integrals of products.

## Key facts
#flashcards/oc/ch57/facts
Lebesgue measure of $\mathbb Q$?::0.
Measure of the Cantor set?::0.
$\int_0^1\mathbb 1_{\mathbb Q}\,d\lambda$?::0.
Is $\frac{1}{\sqrt x}$ in $L^1(0, 1)$?::Yes.
Is $\frac1x$ in $L^1(0, 1)$?::No.
Conjugate exponent of $p = 3$?::$\frac32$.

## Theorems
#flashcards/oc/ch57/theorems
State the theorem: Monotone convergence theorem::If $0 \le f_1 \le f_2 \le \cdots$ are measurable and $f_n \to f$ pointwise, then $\int f_n \to \int f$.
Proof idea: Monotone convergence theorem::$\int f_n$ increases and is at most $\int f$. For the reverse, take a simple $s \le f$ and $c < 1$: the sets $\{f_n \ge cs\}$ increase to the whole space, so $\lim\int f_n \ge c\int s$.
State the theorem: Fatou's lemma::For non-negative measurable $f_n$: $\int\liminf f_n \le \liminf\int f_n$.
Proof idea: Fatou's lemma::Apply monotone convergence to $g_k = \inf_{n \ge k}f_n$, which increase to $\liminf f_n$, and use $\int g_k \le \int f_n$ for every $n \ge k$.
State the theorem: Dominated convergence theorem::If $f_n \to f$ pointwise and $\lvert f_n\rvert \le g$ with $g$ integrable, then $\int f_n \to \int f$.
Proof idea: Dominated convergence theorem::Apply Fatou to $g + f_n \ge 0$ and $g - f_n \ge 0$: this gives $\int f \le \liminf\int f_n$ and $\limsup\int f_n \le \int f$.
State the theorem: Countable additivity gives continuity of measure::If $A_1 \subseteq A_2 \subseteq \cdots$ then $\mu(\bigcup A_n) = \lim\mu(A_n)$.
Proof idea: Countable additivity gives continuity of measure::Write the union as the disjoint union of the rings $A_1, A_2 \setminus A_1, \dots$ and use countable additivity on the partial sums.
State the theorem: Countable sets have Lebesgue measure zero::Every countable subset of $\mathbb R$ (for example $\mathbb Q$) has Lebesgue measure $0$.
Proof idea: Countable sets have Lebesgue measure zero::Cover the $n$-th point by an interval of length $\varepsilon/2^n$; the total length is $\varepsilon$, and $\varepsilon$ is arbitrary.

## Explain why
#flashcards/oc/ch57/why
Why does every countable set have Lebesgue measure 0?::Cover the $n$th point by an interval of length $\frac{\varepsilon}{2^n}$; the total length is at most $\varepsilon$, and $\varepsilon$ is arbitrary.
Why do we need a dominating function in the DCT?::Without it mass can escape: $f_n = n\mathbb 1_{(0, 1/n)} \to 0$ pointwise but $\int f_n = 1$ for all $n$.

## True or false
#flashcards/oc/ch57/truefalse
True or false: Every Riemann integrable function on $[a, b]$ is Lebesgue integrable with the same integral.::True. The Lebesgue integral extends Riemann's.
True or false: An uncountable set must have positive measure.::False. The Cantor set.
True or false: $L^2(0, 1) \subseteq L^1(0, 1)$.::True. By Cauchy–Schwarz on a finite measure space.
True or false: Fatou's lemma gives equality.::False. It is an inequality.

## Quick questions
#flashcards/oc/ch57/mcq
$f_n = n\mathbb 1_{[0, 1/n]}$ on $[0, 1]$. Then $\lim\int f_n$ and $\int\lim f_n$ are::$1$ and $0$ (Each integral is 1; the pointwise limit is 0 a.e.)
Which set has positive Lebesgue measure?::$[0, 1]\setminus\mathbb Q$ (Removing a null set from $[0, 1]$ leaves measure 1.)

## Cause and effect
#flashcards/oc/ch57/cause
What does this lead to: $f_n$ increasing and non-negative?::$\int f_n \to \int\lim f_n$
What does this lead to: Sequence dominated by an integrable function?::Limit and integral commute
What does this lead to: Set is countable?::It has Lebesgue measure zero
What does this lead to: Functions agree almost everywhere?::They have the same integral

## Common mistakes
#flashcards/oc/ch57/mistakes
What is wrong with: "$\int\lim f_n = \lim\int f_n$ always."::Needs MCT or DCT hypotheses.
What is wrong with: "The Dirichlet function has no integral."::Not Riemann integrable, but its Lebesgue integral is 0.

## Sequences
#flashcards/oc/ch57/order
Put in order: Building the Lebesgue integral::Define measure on a σ-algebra → Define the integral of simple functions → Define the integral of non-negative functions as a supremum → Split general functions into positive and negative parts → Prove convergence theorems for the integral

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
