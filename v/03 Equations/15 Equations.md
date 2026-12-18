---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 15
page: "eqns"
tags: ["oc/ch15", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] **Eqns** [[14 Equations|◀ 14]] [[16 Equations|16 ▶]]

# 15 · Equations

> [!hero] Chapter 15: Sequences and series

> [!lede]
> Chapter 15: Sequences and series

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Arithmetic sequence
$$ u_n = a + (n-1)d, \qquad S_n = \frac n2\big(2a + (n-1)d\big) $$
where $a$ is the first term and $d$ the common difference.
Use for constant-difference sequences.

### Geometric sequence
$$ u_n = ar^{n-1}, \qquad S_n = \frac{a(1 - r^n)}{1 - r} $$
where $r \ne 1$ is the common ratio.
Use for constant-ratio sequences.

### Sum to infinity
$$ S_\infty = \frac{a}{1 - r} $$
where $|r| < 1$.
Use for convergent geometric series.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
