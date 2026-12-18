---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 18
page: "eqns"
tags: ["oc/ch18", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> [[18 Source Notes|Source]] [[18 Simple Notes|Simple]] [[18 Derivations|Proofs]] [[18 Flashcards|Flashcards]] [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] **Eqns** [[17 Equations|◀ 17]] [[19 Equations|19 ▶]]

# 18 · Equations

> [!hero] Chapter 18: Further integration

> [!lede]
> Chapter 18: Further integration

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Log integral
$$ \int\frac{f'(x)}{f(x)}dx = \ln|f(x)| + c $$
where $f(x) \ne 0$.
Use when the numerator is the derivative of the denominator.

### Integration by parts
$$ \int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx $$
where $u$ is chosen to simplify on differentiating.
Use for products like $x\sin x$, $x^2e^x$, $\ln x$.

### Volume of revolution
$$ V = \pi\int_a^b y^2\,dx $$
where the region is rotated $2\pi$ about the $x$-axis.
Use for solids of revolution.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
