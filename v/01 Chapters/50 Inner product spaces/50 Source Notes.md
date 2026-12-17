---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 50
page: "source"
tags: ["oc/ch50", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 50"]]})
```

> [!tabs]
> **Source** [[50 Simple Notes|Simple]] [[50 Derivations|Proofs]] [[50 Flashcards|Flashcards]] [[50 Practice Questions|Questions]] [[50 Exam Paper|Paper]] [[50 Definitions|Defs]] [[50 Equations|Eqns]] [[49 Source Notes|◀ 49]] [[51 Source Notes|51 ▶]]

# 50 · Inner product spaces

> [!lede]
> The full notes for chapter 50, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 50 · Source Notes
> Written for this site from standard second-year linear algebra courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 50})
```

## Contents
[[#50.1 Inner products|50.1]] · [[#50.2 Key inequalities|50.2]] · [[#50.3 Orthonormal bases and Gram–Schmidt|50.3]] · [[#50.4 Projections and least squares|50.4]] · [[#50.5 Adjoints and the spectral theorem|50.5]]

## 50.1 Inner products

> [!sec]- Read 50.1
> A (real) **inner product** $\langle\mathbf u, \mathbf v\rangle$ is symmetric, linear in each argument and **positive definite** ($\langle\mathbf v, \mathbf v\rangle > 0$ for $\mathbf v \ne \mathbf 0$). Examples: the dot product; $\langle f, g\rangle = \int_a^bf(x)g(x)\,dx$ on functions. The **norm** is $\|\mathbf v\| = \sqrt{\langle\mathbf v, \mathbf v\rangle}$.


## 50.2 Key inequalities

> [!sec]- Read 50.2
> **Cauchy–Schwarz**: $|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\|\mathbf v\|$, with equality iff parallel. **Triangle inequality**: $\|\mathbf u + \mathbf v\| \le \|\mathbf u\| + \|\mathbf v\|$. **Pythagoras**: if $\mathbf u \perp \mathbf v$ then $\|\mathbf u + \mathbf v\|^2 = \|\mathbf u\|^2 + \|\mathbf v\|^2$.


## 50.3 Orthonormal bases and Gram–Schmidt

> [!sec]- Read 50.3
> An **orthonormal** basis $\{\mathbf e_i\}$ has $\langle\mathbf e_i, \mathbf e_j\rangle = \delta_{ij}$; then $\mathbf v = \sum\langle\mathbf v, \mathbf e_i\rangle\mathbf e_i$. **Gram–Schmidt** turns any basis into an orthonormal one: subtract projections onto earlier vectors, then normalise.
>
> > [!example] Gram–Schmidt on $(1, 1, 0)$, $(1, 0, 1)$
> > $\mathbf e_1 = \frac{1}{\sqrt2}(1, 1, 0)$. $\mathbf w = (1, 0, 1) - \frac12(1, 1, 0) = (\frac12, -\frac12, 1)$, $\mathbf e_2 = \frac{1}{\sqrt6}(1, -1, 2)$.


## 50.4 Projections and least squares

> [!sec]- Read 50.4
> The **orthogonal projection** of $\mathbf v$ onto a subspace $W$ with orthonormal basis is $\sum\langle\mathbf v, \mathbf e_i\rangle\mathbf e_i$; it is the closest point of $W$ to $\mathbf v$. For an inconsistent $A\mathbf x = \mathbf b$, the **least squares** solution solves the **normal equations** $A^TA\mathbf x = A^T\mathbf b$. The **orthogonal complement** $W^\perp$ satisfies $V = W \oplus W^\perp$.


## 50.5 Adjoints and the spectral theorem

> [!sec]- Read 50.5
> The **adjoint** $T^*$ satisfies $\langle T\mathbf u, \mathbf v\rangle = \langle\mathbf u, T^*\mathbf v\rangle$; for matrices it is the (conjugate) transpose. **Self-adjoint** operators have real eigenvalues and an orthonormal eigenbasis (**spectral theorem**). **Orthogonal** (unitary) matrices preserve inner products: $Q^TQ = I$. Positive definite matrices have all eigenvalues positive.

## Key Terms

[[50 Definitions#Inner product|inner product]], [[50 Definitions#Norm|norm]], [[50 Definitions#Orthogonal|orthogonal]], [[50 Definitions#Orthonormal basis|orthonormal basis]], [[50 Definitions#Cauchy–Schwarz inequality|cauchy–schwarz inequality]], [[50 Definitions#Gram–Schmidt process|gram–schmidt process]], [[50 Definitions#Orthogonal projection|orthogonal projection]], [[50 Definitions#Self-adjoint operator|self-adjoint operator]], [[50 Definitions#Spectral theorem|spectral theorem]]

## Summary

Inner products give lengths and angles in any vector space; use orthonormal bases, Gram–Schmidt, projections, least squares and the spectral theorem.

---
Worked problems are in [[50 Practice Questions]] and the chapter paper is [[50 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 50})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
