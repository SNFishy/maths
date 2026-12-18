---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 56
page: "source"
tags: ["oc/ch56", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> **Source** [[56 Simple Notes|Simple]] [[56 Derivations|Proofs]] [[56 Flashcards|Flashcards]] [[56 Practice Questions|Questions]] [[56 Exam Paper|Paper]] [[56 Definitions|Defs]] [[56 Equations|Eqns]] [[55 Source Notes|◀ 55]] [[57 Source Notes|57 ▶]]

# 56 · Metric spaces and topology

> [!lede]
> The full notes for chapter 56, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 56 · Source Notes
> Written for this site from standard third-year analysis and topology courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 56, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 56})
```

## Contents
[[#56.1 Metrics|56.1]] · [[#56.2 Open and closed sets|56.2]] · [[#56.3 Continuity and convergence|56.3]] · [[#56.4 Completeness|56.4]] · [[#56.5 Compactness and connectedness|56.5]] · [[#56.6 Topological spaces|56.6]]

## 56.1 Metrics

> [!sec]- Read 56.1
> A **metric** $d$ on $X$ satisfies $d(x, y) \ge 0$ with equality iff $x = y$, symmetry, and the **triangle inequality** $d(x, z) \le d(x, y) + d(y, z)$. Examples: Euclidean, taxicab $d_1$, max $d_\infty$ on $\mathbb R^n$; sup metric $d_\infty(f, g) = \sup|f - g|$ on $C[a, b]$; the discrete metric.
>
> A **metric** satisfies $d(x, y) \ge 0$ with equality iff $x = y$, symmetry, and the triangle inequality. Examples on $\mathbb R^n$: Euclidean $d_2$, taxicab $d_1$, maximum $d_\infty$; on functions, $d_\infty(f, g) = \sup|f - g|$; on strings, the Hamming distance; the **discrete metric** ($1$ if different). Different metrics give different "balls": the unit ball of $d_1$ in $\mathbb R^2$ is a diamond, of $d_\infty$ a square.


## 56.2 Open and closed sets

> [!sec]- Read 56.2
> The **open ball** $B(x, r) = \{y : d(x, y) < r\}$. $U$ is **open** if every point has a ball inside $U$; $F$ is **closed** if its complement is open, equivalently if it contains all limits of its convergent sequences. Unions of open sets are open; finite intersections are open. The **closure** $\bar A$ adds all limit points; the **interior** is the largest open subset.
>
> $U$ is **open** if every point has a ball around it inside $U$; $F$ is **closed** if its complement is open, equivalently if it contains all its limit points. Arbitrary unions and finite intersections of open sets are open. Sets can be both ($\emptyset$, the whole space) or neither ($[0, 1)$ in $\mathbb R$).
>
> > [!example] $\{x \in \mathbb R : x > 0\}$ is open; $\{\frac1n : n \in \mathbb N\}$ is not closed
> > For $x > 0$ the ball of radius $\frac x2$ stays positive. The second set has limit point $0$, which it does not contain; adding $0$ makes it closed. And $\bigcap_n(-\frac1n, \frac1n) = \{0\}$: an infinite intersection of open sets need not be open.


## 56.3 Continuity and convergence

> [!sec]- Read 56.3
> $x_n \to x$ iff $d(x_n, x) \to 0$. $f: X \to Y$ is continuous iff preimages of open sets are open, iff it preserves convergent sequences. **Uniform convergence** $f_n \to f$ in $d_\infty$ preserves continuity; pointwise convergence need not ($x^n$ on $[0, 1]$).
>
> $f$ is continuous iff the preimage of every open set is open (equivalently, $x_n \to x \Rightarrow f(x_n) \to f(x)$ in metric spaces). The preimage form is the one that generalises to topological spaces.
>
> > [!example] Using preimages
> > $\{(x, y) : x^2 + y^2 < 1,\ xy > 0\}$ is open in $\mathbb R^2$: it is $f^{-1}(-\infty, 1) \cap g^{-1}(0, \infty)$ for the continuous $f = x^2 + y^2$, $g = xy$.


## 56.4 Completeness

> [!sec]- Read 56.4
> $X$ is **complete** if every Cauchy sequence converges in $X$. $\mathbb R^n$ and $(C[a, b], d_\infty)$ are complete; $\mathbb Q$ and $(0, 1)$ are not. **Contraction mapping theorem**: if $T: X \to X$ on a complete space satisfies $d(Tx, Ty) \le kd(x, y)$ with $k < 1$, it has a unique fixed point, the limit of $x_{n+1} = Tx_n$. This proves Picard's existence theorem.
>
> > [!example] $T(x) = \frac12\cos x$ on $\mathbb R$
> > $|T'(x)| \le \frac12$, so $T$ is a contraction with a unique fixed point near 0.45.
>
> A metric space is **complete** if every Cauchy sequence converges. $\mathbb R^n$ and $C[a, b]$ with the sup metric are complete; $\mathbb Q$ and $(0, 1)$ are not. **Banach's contraction mapping theorem**: a contraction ($d(Tx, Ty) \le kd(x, y)$, $k < 1$) on a complete space has exactly one fixed point, and iteration from any start converges to it. This proves Picard's existence theorem for ODEs and justifies fixed-point iteration.
>
> > [!example] $\cos x = x$
> > On $[0, 1]$, $T(x) = \cos x$ maps $[0, 1]$ into itself and $|T'(x)| = |\sin x| \le \sin1 < 1$, so it is a contraction: there is a unique solution ($0.7391$), and iterating $\cos$ finds it from any starting point in $[0, 1]$.


## 56.5 Compactness and connectedness

> [!sec]- Read 56.5
> $K$ is **(sequentially) compact** if every sequence has a subsequence converging in $K$. In $\mathbb R^n$: compact ⇔ closed and bounded (**Heine–Borel**). Continuous images of compact sets are compact, so continuous real functions on compact sets attain max and min. **Connected**: not a union of two disjoint non-empty open sets; continuous images of connected sets are connected (generalising the IVT).
>
> **Compact** (in metric spaces): every sequence has a convergent subsequence; in $\mathbb R^n$ (Heine–Borel) this is closed and bounded. Continuous images of compact sets are compact, which is why a continuous real function on a compact set attains its max and min. **Connected**: not a union of two disjoint non-empty open sets; the connected subsets of $\mathbb R$ are the intervals, and continuous images of connected sets are connected, which is the intermediate value theorem.
>
> > [!example] Not homeomorphic
> > $[0, 1]$ and $(0, 1)$ are not homeomorphic: one is compact, the other is not. $\mathbb R$ and $\mathbb R^2$ are not homeomorphic: removing a point disconnects $\mathbb R$ but not $\mathbb R^2$.


## 56.6 Topological spaces

> [!sec]- Read 56.6
> A **topology** is a collection of "open" sets closed under arbitrary unions and finite intersections, containing $\emptyset$ and $X$. Metrics induce topologies; continuity, compactness (every open cover has a finite subcover) and connectedness are topological properties preserved by **homeomorphisms**.
>
> A **topology** is a collection of "open" sets closed under arbitrary unions and finite intersections, containing $\emptyset$ and the whole space. Every metric gives one, but not every topology comes from a metric (e.g. the indiscrete topology on a set with two or more points, which is not Hausdorff). Continuity, compactness and connectedness all make sense with open sets alone.

## Key Terms

[[56 Definitions#Metric|metric]], [[56 Definitions#Open set|open set]], [[56 Definitions#Closed set|closed set]], [[56 Definitions#Cauchy sequence|cauchy sequence]], [[56 Definitions#Complete metric space|complete metric space]], [[56 Definitions#Contraction mapping|contraction mapping]], [[56 Definitions#Compact|compact]], [[56 Definitions#Connected|connected]], [[56 Definitions#Homeomorphism|homeomorphism]]

## Summary

Generalise distance: open and closed sets, convergence, continuity, completeness, compactness and connectedness in metric and topological spaces.

---
Worked problems are in [[56 Practice Questions]] and the chapter paper is [[56 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 56})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 56, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
