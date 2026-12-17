---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 56
page: "source"
tags: ["oc/ch56", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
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
await dv.view("_Scripts/readtrack", {ch: 56, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 56})
```

## Contents
[[#56.1 Metrics|56.1]] · [[#56.2 Open and closed sets|56.2]] · [[#56.3 Continuity and convergence|56.3]] · [[#56.4 Completeness|56.4]] · [[#56.5 Compactness and connectedness|56.5]] · [[#56.6 Topological spaces|56.6]]

## 56.1 Metrics

> [!sec]- Read 56.1
> A **metric** $d$ on $X$ satisfies $d(x, y) \ge 0$ with equality iff $x = y$, symmetry, and the **triangle inequality** $d(x, z) \le d(x, y) + d(y, z)$. Examples: Euclidean, taxicab $d_1$, max $d_\infty$ on $\mathbb R^n$; sup metric $d_\infty(f, g) = \sup|f - g|$ on $C[a, b]$; the discrete metric.


## 56.2 Open and closed sets

> [!sec]- Read 56.2
> The **open ball** $B(x, r) = \{y : d(x, y) < r\}$. $U$ is **open** if every point has a ball inside $U$; $F$ is **closed** if its complement is open, equivalently if it contains all limits of its convergent sequences. Unions of open sets are open; finite intersections are open. The **closure** $\bar A$ adds all limit points; the **interior** is the largest open subset.


## 56.3 Continuity and convergence

> [!sec]- Read 56.3
> $x_n \to x$ iff $d(x_n, x) \to 0$. $f: X \to Y$ is continuous iff preimages of open sets are open, iff it preserves convergent sequences. **Uniform convergence** $f_n \to f$ in $d_\infty$ preserves continuity; pointwise convergence need not ($x^n$ on $[0, 1]$).


## 56.4 Completeness

> [!sec]- Read 56.4
> $X$ is **complete** if every Cauchy sequence converges in $X$. $\mathbb R^n$ and $(C[a, b], d_\infty)$ are complete; $\mathbb Q$ and $(0, 1)$ are not. **Contraction mapping theorem**: if $T: X \to X$ on a complete space satisfies $d(Tx, Ty) \le kd(x, y)$ with $k < 1$, it has a unique fixed point, the limit of $x_{n+1} = Tx_n$. This proves Picard's existence theorem.
>
> > [!example] $T(x) = \frac12\cos x$ on $\mathbb R$
> > $|T'(x)| \le \frac12$, so $T$ is a contraction with a unique fixed point near 0.45.


## 56.5 Compactness and connectedness

> [!sec]- Read 56.5
> $K$ is **(sequentially) compact** if every sequence has a subsequence converging in $K$. In $\mathbb R^n$: compact ⇔ closed and bounded (**Heine–Borel**). Continuous images of compact sets are compact, so continuous real functions on compact sets attain max and min. **Connected**: not a union of two disjoint non-empty open sets; continuous images of connected sets are connected (generalising the IVT).


## 56.6 Topological spaces

> [!sec]- Read 56.6
> A **topology** is a collection of "open" sets closed under arbitrary unions and finite intersections, containing $\emptyset$ and $X$. Metrics induce topologies; continuity, compactness (every open cover has a finite subcover) and connectedness are topological properties preserved by **homeomorphisms**.

## Key Terms

[[56 Definitions#Metric|metric]], [[56 Definitions#Open set|open set]], [[56 Definitions#Closed set|closed set]], [[56 Definitions#Cauchy sequence|cauchy sequence]], [[56 Definitions#Complete metric space|complete metric space]], [[56 Definitions#Contraction mapping|contraction mapping]], [[56 Definitions#Compact|compact]], [[56 Definitions#Connected|connected]], [[56 Definitions#Homeomorphism|homeomorphism]]

## Summary

Generalise distance: open and closed sets, convergence, continuity, completeness, compactness and connectedness in metric and topological spaces.

---
Worked problems are in [[56 Practice Questions]] and the chapter paper is [[56 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 56})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 56, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
