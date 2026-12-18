---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 39
page: "eqns"
tags: ["oc/ch39", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] **Eqns** [[38 Equations|◀ 38]] [[40 Equations|40 ▶]]

# 39 · Equations

> [!hero] Chapter 39: Series and convergence

> [!lede]
> Chapter 39: Series and convergence

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Ratio test
$$ L = \lim_{n\to\infty}\left|\frac{a_{n+1}}{a_n}\right|:\quad L < 1 \Rightarrow \text{converges},\ L > 1 \Rightarrow \text{diverges} $$
where $L = 1$ is inconclusive.
Use for factorials and exponentials.

### $p$-series
$$ \sum_{n=1}^\infty\frac{1}{n^p}\ \text{converges} \iff p > 1 $$
where $p$ is real.
Use as a comparison benchmark.

### Radius of convergence
$$ R = \lim_{n\to\infty}\left|\frac{c_n}{c_{n+1}}\right| $$
where the limit exists.
Use for power series.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
