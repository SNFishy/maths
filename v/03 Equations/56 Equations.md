---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 56
page: "eqns"
tags: ["oc/ch56", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> [[56 Source Notes|Source]] [[56 Simple Notes|Simple]] [[56 Derivations|Proofs]] [[56 Flashcards|Flashcards]] [[56 Practice Questions|Questions]] [[56 Exam Paper|Paper]] [[56 Definitions|Defs]] **Eqns** [[55 Equations|◀ 55]] [[57 Equations|57 ▶]]

# 56 · Equations

> [!hero] Chapter 56: Metric spaces and topology

> [!lede]
> Chapter 56: Metric spaces and topology

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Triangle inequality
$$ d(x, z) \le d(x, y) + d(y, z) $$
where $x, y, z \in X$.
Use to bound distances.

### Contraction estimate
$$ d(x_n, x^*) \le \frac{k^n}{1 - k}d(x_1, x_0) $$
where $T$ is a contraction with constant $k$.
Use to bound fixed-point iteration error.

### Sup metric
$$ d_\infty(f, g) = \sup_{x\in[a, b]}|f(x) - g(x)| $$
where $f, g \in C[a, b]$.
Use for uniform convergence.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
