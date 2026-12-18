---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 56
page: "flashcards"
tags: ["oc/ch56", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> [[56 Source Notes|Source]] [[56 Simple Notes|Simple]] [[56 Derivations|Proofs]] **Flashcards** [[56 Practice Questions|Questions]] [[56 Exam Paper|Paper]] [[56 Definitions|Defs]] [[56 Equations|Eqns]] [[55 Flashcards|◀ 55]] [[57 Flashcards|57 ▶]]

# 56 · Flashcards

> [!lede]
> 60 flashcards for chapter 56. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch56/definitions
Define: Metric::A distance function $d$ that is non-negative, zero only on equal points, symmetric and satisfies the triangle inequality.
Define: Open set::A set containing an open ball around each of its points.
Define: Closed set::A set whose complement is open; it contains all its limit points.
Define: Cauchy sequence::A sequence with $d(x_m, x_n) \to 0$ as $m, n \to \infty$.
Define: Complete metric space::A space in which every Cauchy sequence converges.
Define: Contraction mapping::A map with $d(Tx, Ty) \le k\,d(x, y)$ for some $k < 1$.
Define: Compact::Every sequence has a subsequence converging in the set (equivalently, every open cover has a finite subcover).
Define: Connected::Not expressible as a union of two disjoint non-empty open sets.
Define: Homeomorphism::A continuous bijection with continuous inverse.

## Name the term
#flashcards/oc/ch56/terms
Which term means: A distance function $d$ that is non-negative, zero only on equal points, symmetric and satisfies the triangle inequality.::Metric
Which term means: A set containing an open ball around each of its points.::Open set
Which term means: A set whose complement is open; it contains all its limit points.::Closed set
Which term means: A sequence with $d(x_m, x_n) \to 0$ as $m, n \to \infty$.::Cauchy sequence
Which term means: A space in which every Cauchy sequence converges.::Complete metric space
Which term means: A map with $d(Tx, Ty) \le k\,d(x, y)$ for some $k < 1$.::Contraction mapping
Which term means: Every sequence has a subsequence converging in the set (equivalently, every open cover has a finite subcover).::Compact
Which term means: Not expressible as a union of two disjoint non-empty open sets.::Connected
Which term means: A continuous bijection with continuous inverse.::Homeomorphism

## Equations
#flashcards/oc/ch56/equations
Write the equation for: Triangle inequality::$d(x, z) \le d(x, y) + d(y, z)$
In $d(x, z) \le d(x, y) + d(y, z)$, what does each symbol mean?::$x, y, z \in X$.
When do you use: Triangle inequality?::Use to bound distances.
Write the equation for: Contraction estimate::$d(x_n, x^*) \le \frac{k^n}{1 - k}d(x_1, x_0)$
In $d(x_n, x^*) \le \frac{k^n}{1 - k}d(x_1, x_0)$, what does each symbol mean?::$T$ is a contraction with constant $k$.
When do you use: Contraction estimate?::Use to bound fixed-point iteration error.
Write the equation for: Sup metric::$d_\infty(f, g) = \sup_{x\in[a, b]}|f(x) - g(x)|$
In $d_\infty(f, g) = \sup_{x\in[a, b]}|f(x) - g(x)|$, what does each symbol mean?::$f, g \in C[a, b]$.
When do you use: Sup metric?::Use for uniform convergence.

## Key facts
#flashcards/oc/ch56/facts
Is $(0, 1)$ open in $\mathbb R$?::Yes.
Is $[0, 1]$ compact?::Yes.
Is $\mathbb Q$ complete?::No.
Heine–Borel in $\mathbb R^n$?::Compact ⇔ closed and bounded.
Does $x^n$ converge uniformly on $[0, 1]$?::No.
In the discrete metric, which sets are open?::All of them.

## Theorems
#flashcards/oc/ch56/theorems
State the theorem: Continuity via open sets::$f: X \to Y$ between metric spaces is continuous if and only if the preimage of every open set is open.
Proof idea: Continuity via open sets::(⇒) For $x \in f^{-1}(U)$ pick $\varepsilon$ with $B(f(x), \varepsilon) \subseteq U$ and the matching $\delta$. (⇐) Take $U = B(f(x), \varepsilon)$; its preimage is open and contains $x$, so contains some $B(x, \delta)$.
State the theorem: Heine–Borel theorem::A subset of $\mathbb R^n$ is compact if and only if it is closed and bounded.
Proof idea: Heine–Borel theorem::Closed and bounded sets sit inside a closed box; repeated bisection shows a box is compact, and a closed subset of a compact set is compact. Conversely, compact sets are bounded (cover by balls) and closed (limits stay inside).
State the theorem: Continuous image of a compact set::If $f$ is continuous and $K$ is compact, then $f(K)$ is compact; in particular a continuous real function on a compact set is bounded and attains its bounds.
Proof idea: Continuous image of a compact set::Pull an open cover of $f(K)$ back to an open cover of $K$, take a finite subcover, and push it forward.
State the theorem: Contraction mapping theorem::A contraction on a non-empty complete metric space has exactly one fixed point, and iteration from any point converges to it.
Proof idea: Contraction mapping theorem::The iterates form a Cauchy sequence because $d(x_{n+1}, x_n) \le K^n d(x_1, x_0)$ with $K < 1$; completeness gives a limit, continuity makes it a fixed point, and two fixed points would contradict $K < 1$.
State the theorem: Uniform limit of continuous functions::If $f_n \to f$ uniformly and each $f_n$ is continuous, then $f$ is continuous.
Proof idea: Uniform limit of continuous functions::The $\varepsilon/3$ argument: $\lvert f(x) - f(y)\rvert \le \lvert f - f_n\rvert(x) + \lvert f_n(x) - f_n(y)\rvert + \lvert f_n - f\rvert(y)$.
State the theorem: Connectedness and the intermediate value theorem::The continuous image of a connected space is connected; so a continuous $f: [a, b] \to \mathbb R$ takes every value between $f(a)$ and $f(b)$.
Proof idea: Connectedness and the intermediate value theorem::If $f(X)$ split into two disjoint open pieces, their preimages would split $X$. Connected subsets of $\mathbb R$ are intervals.

## Explain why
#flashcards/oc/ch56/why
Why is the limit of a uniformly convergent sequence of continuous functions continuous?::Choose $n$ with $\|f_n - f\|_\infty < \frac\varepsilon3$; then $|f(x) - f(y)| \le \frac\varepsilon3 + |f_n(x) - f_n(y)| + \frac\varepsilon3$, and continuity of $f_n$ handles the middle term.
Why does a contraction on a complete space have a fixed point?::The iterates form a Cauchy sequence because distances shrink geometrically; completeness gives a limit, and continuity of $T$ makes it fixed.

## True or false
#flashcards/oc/ch56/truefalse
True or false: A set can be both open and closed.::True. $\emptyset$ and $X$ always are.
True or false: Every closed and bounded set in any metric space is compact.::False. True in $\mathbb R^n$ but not, e.g., in an infinite discrete space.
True or false: Continuous images of connected sets are connected.::True. This generalises the IVT.
True or false: Pointwise limits of continuous functions are continuous.::False. $x^n$ on $[0, 1]$.

## Quick questions
#flashcards/oc/ch56/mcq
Which set is closed but not compact in $\mathbb R$?::$[0, \infty)$ (It is closed but unbounded.)
Which is not a metric on $\mathbb R$?::$d(x, y) = (x - y)^2$ (It fails the triangle inequality: $d(0, 2) = 4 > d(0, 1) + d(1, 2) = 2$.)

## Cause and effect
#flashcards/oc/ch56/cause
What does this lead to: Space is complete and $T$ a contraction?::Unique fixed point
What does this lead to: $K \subset \mathbb R^n$ closed and bounded?::$K$ is compact
What does this lead to: $f$ continuous on a compact set?::$f$ attains its max and min
What does this lead to: Uniform convergence of continuous functions?::The limit is continuous

## Common mistakes
#flashcards/oc/ch56/mistakes
What is wrong with: "A set that isn't open must be closed."::$[0, 1)$ is neither.
What is wrong with: "$(0, 1)$ is compact because it is bounded."::It is not closed; $\frac1n$ has no limit in it.

## Sequences
#flashcards/oc/ch56/order
Put in order: Applying the contraction mapping theorem::Identify a complete metric space $X$ → Check $T$ maps $X$ into itself → Show $d(Tx, Ty) \le kd(x, y)$ with $k < 1$ → Conclude there is a unique fixed point → Find it as the limit of iterates

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
