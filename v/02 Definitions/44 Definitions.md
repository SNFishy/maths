---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 44
page: "defs"
tags: ["oc/ch44", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] **Defs** [[44 Equations|Eqns]] [[43 Definitions|◀ 43]] [[45 Definitions|45 ▶]]

# 44 · Definitions

> [!hero] Chapter 44: Ordinary differential equations

> [!lede]
> Chapter 44: Ordinary differential equations

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Order of an ODE
The order of the highest derivative appearing.

### Linear ODE
An ODE in which the unknown and its derivatives appear only to the first power and not multiplied together.

### Exact equation
$M\,dx + N\,dy = 0$ with $\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$.

### Bernoulli equation
$y' + P(x)y = Q(x)y^n$.

### Wronskian
$W(y_1, y_2) = y_1y_2' - y_1'y_2$, non-zero for independent solutions.

### Equilibrium point
A point where all derivatives of a system vanish.

### Saddle point
An equilibrium with real eigenvalues of opposite sign, unstable.

### Jacobian matrix
The matrix of partial derivatives used to linearise a system.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
