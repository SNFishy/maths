---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 55
page: "eqns"
tags: ["oc/ch55", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] [[55 Simple Notes|Simple]] [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] **Eqns** [[54 Equations|◀ 54]] [[56 Equations|56 ▶]]

# 55 · Equations

> [!hero] Chapter 55: Numerical analysis

> [!lede]
> Chapter 55: Numerical analysis

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Newton's method error
$$ e_{n+1} \approx \frac{f''(\alpha)}{2f'(\alpha)}e_n^2 $$
where $\alpha$ is a simple root.
Use to explain quadratic convergence.

### Interpolation error
$$ f(x) - p_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\prod_{i=0}^n(x - x_i) $$
where $\xi$ lies in the interval spanned by $x$ and the nodes.
Use to bound interpolation error.

### Euler's method
$$ y_{n+1} = y_n + hf(t_n, y_n) $$
where $h$ is the step size.
Use as the simplest ODE solver.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
