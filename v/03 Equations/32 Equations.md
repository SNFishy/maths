---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 32
page: "eqns"
tags: ["oc/ch32", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] **Eqns** [[31 Equations|◀ 31]] [[33 Equations|33 ▶]]

# 32 · Equations

> [!hero] Chapter 32: Maclaurin series and limits

> [!lede]
> Chapter 32: Maclaurin series and limits

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Maclaurin series
$$ f(x) = f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \cdots + \frac{f^{(r)}(0)}{r!}x^r + \cdots $$
where $f$ is infinitely differentiable at 0.
Use to approximate functions near 0.

### Exponential and trig series
$$ e^x = \sum_{r=0}^\infty\frac{x^r}{r!}, \quad \sin x = \sum_{r=0}^\infty\frac{(-1)^rx^{2r+1}}{(2r+1)!}, \quad \cos x = \sum_{r=0}^\infty\frac{(-1)^rx^{2r}}{(2r)!} $$
where $x$ is any real number.
Use as building blocks.

### Logarithmic series
$$ \ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots $$
where $-1 < x \le 1$.
Use for logs near 1.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
