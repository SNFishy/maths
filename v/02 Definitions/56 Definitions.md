---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 56
page: "defs"
tags: ["oc/ch56", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> [[56 Source Notes|Source]] [[56 Simple Notes|Simple]] [[56 Derivations|Proofs]] [[56 Flashcards|Flashcards]] [[56 Practice Questions|Questions]] [[56 Exam Paper|Paper]] **Defs** [[56 Equations|Eqns]] [[55 Definitions|◀ 55]] [[57 Definitions|57 ▶]]

# 56 · Definitions

> [!hero] Chapter 56: Metric spaces and topology

> [!lede]
> Chapter 56: Metric spaces and topology

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Metric
A distance function $d$ that is non-negative, zero only on equal points, symmetric and satisfies the triangle inequality.

### Open set
A set containing an open ball around each of its points.

### Closed set
A set whose complement is open; it contains all its limit points.

### Cauchy sequence
A sequence with $d(x_m, x_n) \to 0$ as $m, n \to \infty$.

### Complete metric space
A space in which every Cauchy sequence converges.

### Contraction mapping
A map with $d(Tx, Ty) \le k\,d(x, y)$ for some $k < 1$.

### Compact
Every sequence has a subsequence converging in the set (equivalently, every open cover has a finite subcover).

### Connected
Not expressible as a union of two disjoint non-empty open sets.

### Homeomorphism
A continuous bijection with continuous inverse.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
