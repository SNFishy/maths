---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 49
page: "defs"
tags: ["oc/ch49", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> [[49 Source Notes|Source]] [[49 Simple Notes|Simple]] [[49 Derivations|Proofs]] [[49 Flashcards|Flashcards]] [[49 Practice Questions|Questions]] [[49 Exam Paper|Paper]] **Defs** [[49 Equations|Eqns]] [[48 Definitions|◀ 48]] [[50 Definitions|50 ▶]]

# 49 · Definitions

> [!hero] Chapter 49: Complex analysis

> [!lede]
> Chapter 49: Complex analysis

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Holomorphic
Complex differentiable at every point of an open set.

### Cauchy–Riemann equations
$u_x = v_y$ and $u_y = -v_x$ for $f = u + iv$.

### Harmonic function
A function satisfying Laplace's equation $u_{xx} + u_{yy} = 0$.

### Branch cut
A curve removed from the plane to make a multivalued function single-valued.

### Laurent series
A series $\sum_{n=-\infty}^\infty a_n(z - a)^n$ valid in an annulus.

### Pole
An isolated singularity with finitely many negative powers in the Laurent series.

### Residue
The coefficient $a_{-1}$ of $(z - a)^{-1}$ in the Laurent series.

### Residue theorem
$\oint_\gamma f = 2\pi i\sum\operatorname{Res}$ over singularities inside $\gamma$.

### Entire function
A function holomorphic on all of $\mathbb C$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
