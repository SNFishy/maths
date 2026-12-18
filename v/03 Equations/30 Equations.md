---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 30
page: "eqns"
tags: ["oc/ch30", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] **Eqns** [[29 Equations|◀ 29]] [[31 Equations|31 ▶]]

# 30 · Equations

> [!hero] Chapter 30: Induction, series and roots of polynomials

> [!lede]
> Chapter 30: Induction, series and roots of polynomials

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Standard sums
$$ \sum_{r=1}^n r = \tfrac12n(n+1), \quad \sum_{r=1}^n r^2 = \tfrac16n(n+1)(2n+1), \quad \sum_{r=1}^n r^3 = \tfrac14n^2(n+1)^2 $$
where $n$ is a positive integer.
Use to sum polynomial series.

### Roots of a cubic
$$ \alpha + \beta + \gamma = -\frac ba, \quad \alpha\beta + \beta\gamma + \gamma\alpha = \frac ca, \quad \alpha\beta\gamma = -\frac da $$
where $ax^3 + bx^2 + cx + d = 0$.
Use to find symmetric functions of roots.

### Method of differences
$$ \sum_{r=1}^n\big(f(r) - f(r + 1)\big) = f(1) - f(n + 1) $$
where $f$ is any function.
Use for telescoping sums.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
