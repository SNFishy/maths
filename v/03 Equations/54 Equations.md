---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 54
page: "eqns"
tags: ["oc/ch54", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] [[54 Simple Notes|Simple]] [[54 Derivations|Proofs]] [[54 Flashcards|Flashcards]] [[54 Practice Questions|Questions]] [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] **Eqns** [[53 Equations|◀ 53]] [[55 Equations|55 ▶]]

# 54 · Equations

> [!hero] Chapter 54: Fourier series and PDEs

> [!lede]
> Chapter 54: Fourier series and PDEs

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Fourier coefficients
$$ a_n = \frac1L\int_{-L}^Lf(x)\cos\frac{n\pi x}{L}dx, \qquad b_n = \frac1L\int_{-L}^Lf(x)\sin\frac{n\pi x}{L}dx $$
where $f$ has period $2L$.
Use to compute Fourier series.

### Heat equation solution
$$ u(x, t) = \sum_{n=1}^\infty b_ne^{-k(n\pi/L)^2t}\sin\frac{n\pi x}{L} $$
where $u = 0$ at $x = 0, L$ and $b_n$ are sine coefficients of $u(x, 0)$.
Use for diffusion in a rod.

### d'Alembert's formula
$$ u(x, t) = \tfrac12\big[f(x - ct) + f(x + ct)\big] + \frac{1}{2c}\int_{x-ct}^{x+ct}g(s)\,ds $$
where $u(x, 0) = f$ and $u_t(x, 0) = g$.
Use for waves on an infinite string.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
