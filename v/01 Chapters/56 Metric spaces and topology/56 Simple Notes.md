---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 56
page: "simple"
tags: ["oc/ch56", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> [[56 Source Notes|Source]] **Simple** [[56 Derivations|Proofs]] [[56 Flashcards|Flashcards]] [[56 Practice Questions|Questions]] [[56 Exam Paper|Paper]] [[56 Definitions|Defs]] [[56 Equations|Eqns]] [[55 Simple Notes|◀ 55]] [[57 Simple Notes|57 ▶]]

# 56 · Metric spaces and topology (simple)

> [!lede]
> Chapter 56 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 56, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 56})
```

> [!oneline] In one sentence
> A metric gives balls; balls give open sets; open sets give continuity, and completeness, compactness and connectedness are the big structural properties.

## What this chapter is about
Metric spaces take the idea of **distance** and strip it down to a few rules. Then convergence, continuity, completeness and compactness, all from analysis, work in any setting: points in $\mathbb R^n$, functions, sequences. Topology goes one step further and keeps only the idea of open sets.

## The ideas in plain words
### 56.1 Metrics
A metric $d$ satisfies $d(x, y) \ge 0$ with equality only when $x = y$, symmetry, and the triangle inequality. Examples: Euclidean distance, the taxicab metric, the discrete metric, and $d(f, g) = \sup|f - g|$ on functions.

### 56.2 Open and closed sets
A set is **open** if every point has a small ball around it inside the set. It is **closed** if its complement is open, equivalently if it contains all its limit points. Sets can be both (like the whole space) or neither (like $[0, 1)$).

### 56.3 Continuity and convergence
$x_n \to x$ means $d(x_n, x) \to 0$. $f$ is continuous if preimages of open sets are open, which matches the $\varepsilon$–$\delta$ definition.

### 56.4 Completeness
A space is **complete** if every Cauchy sequence converges in it. $\mathbb R$ is complete, $\mathbb Q$ is not ($\sqrt2$ is "missing"). The **contraction mapping theorem** in a complete space guarantees unique fixed points, which proves existence theorems for ODEs.

### 56.5 Compactness and connectedness
A metric space is **compact** if every sequence has a convergent subsequence; in $\mathbb R^n$ that means closed and bounded (Heine–Borel). Continuous functions on compact sets are bounded and attain their bounds. **Connected** means it cannot be split into two disjoint non-empty open sets.

### 56.6 Topological spaces
A topology is just a collection of "open" sets closed under unions and finite intersections. Metric spaces are one example, but many topologies come from no metric at all.

## Worked example
> [!example] Is $(0, 1]$ compact in $\mathbb R$?
> No: it is not closed. The sequence $\frac1n$ has no subsequence converging to a point of $(0, 1]$.

> [!example] Show $d(x, y) = |x - y|^{1/2}$ is a metric on $\mathbb R$
> Positivity and symmetry are clear. Triangle: $\sqrt{|x - z|} \le \sqrt{|x - y| + |y - z|} \le \sqrt{|x - y|} + \sqrt{|y - z|}$, since $\sqrt{a + b} \le \sqrt a + \sqrt b$.

## How exams test it
- Check the metric axioms for a given function.
- Decide whether sets are open, closed, compact or connected, with proof.
- Use the contraction mapping theorem.

## Quick summary

### Basics (56.1–56.3)
- [[56 Definitions#Metric|Metric]] axioms; [[56 Definitions#Open set|open]] = ball around each point.
- Uniform limits of continuous functions are continuous.

### Structure (56.4–56.6)
- [[56 Definitions#Complete metric space|Complete]]; contraction mapping theorem.
- [[56 Definitions#Compact|Compact]] in $\mathbb R^n$ = closed + bounded.
- Connected sets map to connected sets.

### Common mistakes
- Thinking "not open" means "closed".
- Thinking closed and bounded means compact in every metric space.

### Links to related chapters
- [[38 Simple Notes|38 · Sequences and limits]]: the real-line version.
- [[57 Simple Notes|57 · Measure and integration]]: $L^p$ spaces are metric spaces.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 56})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 56, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
