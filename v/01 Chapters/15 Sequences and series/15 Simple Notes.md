---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "simple"
tags: ["oc/ch15", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] **Simple** [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Simple Notes|◀ 14]] [[16 Simple Notes|16 ▶]]

# 15 · Sequences and series (simple)

> [!lede]
> Short notes for chapter 15: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

> [!oneline] In one sentence
> Arithmetic: $a + (n-1)d$ and $\frac n2(2a + (n-1)d)$; geometric: $ar^{n-1}$ and $\frac{a(1 - r^n)}{1 - r}$, with $\frac a{1-r}$ when $|r| < 1$.

## Types (15.1)
- Formula for $u_n$ or [[15 Definitions#Recurrence relation|recurrence]]; increasing, decreasing, periodic.

## Arithmetic and geometric (15.2–15.3)
- [[15 Definitions#Arithmetic sequence|AP]]: add $d$. [[15 Definitions#Geometric sequence|GP]]: multiply by $r$.
- [[15 Definitions#Sum to infinity|Sum to infinity]] only if $|r| < 1$.

## Sigma and models (15.4–15.5)
- Count terms: $\sum_{r=a}^b$ has $b - a + 1$ terms.
- "When does it first exceed" means logs and round up.

## Common mistakes
- Using $ar^n$ for the $n$th term.
- Using $S_\infty$ when $|r| \ge 1$.

## Links to related chapters
- [[08 Simple Notes|08 · The binomial expansion]]: another series.
- [[39 Simple Notes|39 · Series and convergence]]: convergence in general.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
