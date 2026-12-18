---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 50
page: "source"
tags: ["oc/ch50", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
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
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 50})
```

## Contents
[[#50.1 Inner products|50.1]] · [[#50.2 Key inequalities|50.2]] · [[#50.3 Orthonormal bases and Gram–Schmidt|50.3]] · [[#50.4 Projections and least squares|50.4]] · [[#50.5 Adjoints and the spectral theorem|50.5]]

## 50.1 Inner products

> [!sec]- Read 50.1
> A (real) **inner product** $\langle\mathbf u, \mathbf v\rangle$ is symmetric, linear in each argument and **positive definite** ($\langle\mathbf v, \mathbf v\rangle > 0$ for $\mathbf v \ne \mathbf 0$). Examples: the dot product; $\langle f, g\rangle = \int_a^bf(x)g(x)\,dx$ on functions. The **norm** is $\|\mathbf v\| = \sqrt{\langle\mathbf v, \mathbf v\rangle}$.
>
> An inner product is linear in one slot, (conjugate) symmetric, and positive definite. Besides the dot product, $\langle f, g\rangle = \int_a^bf(x)g(x)\,dx$ makes functions into an inner product space, so "orthogonal functions" makes sense: on $[-\pi, \pi]$, $\sin mx$ and $\cos nx$ are all mutually orthogonal, which is the foundation of Fourier series.


## 50.2 Key inequalities

> [!sec]- Read 50.2
> **Cauchy–Schwarz**: $|\langle\mathbf u, \mathbf v\rangle| \le \|\mathbf u\|\|\mathbf v\|$, with equality iff parallel. **Triangle inequality**: $\|\mathbf u + \mathbf v\| \le \|\mathbf u\| + \|\mathbf v\|$. **Pythagoras**: if $\mathbf u \perp \mathbf v$ then $\|\mathbf u + \mathbf v\|^2 = \|\mathbf u\|^2 + \|\mathbf v\|^2$.
>
> **Cauchy–Schwarz**: $|\langle u, v\rangle| \le \|u\|\|v\|$, with equality iff $u, v$ are parallel. Proof: $\|u - tv\|^2 \ge 0$ for every real $t$ is a quadratic in $t$ that is never negative, so its discriminant is $\le 0$. The **triangle inequality** follows.
>
> > [!example] Using Cauchy–Schwarz
> > For positive reals, $(a + b + c)\left(\frac1a + \frac1b + \frac1c\right) \ge 9$: apply it to $(\sqrt a, \sqrt b, \sqrt c)$ and $\left(\frac{1}{\sqrt a}, \frac1{\sqrt b}, \frac1{\sqrt c}\right)$.
> > In integral form, $\left(\int_0^1f\right)^2 \le \int_0^1f^2$.


## 50.3 Orthonormal bases and Gram–Schmidt

> [!sec]- Read 50.3
> An **orthonormal** basis $\{\mathbf e_i\}$ has $\langle\mathbf e_i, \mathbf e_j\rangle = \delta_{ij}$; then $\mathbf v = \sum\langle\mathbf v, \mathbf e_i\rangle\mathbf e_i$. **Gram–Schmidt** turns any basis into an orthonormal one: subtract projections onto earlier vectors, then normalise.
>
> > [!example] Gram–Schmidt on $(1, 1, 0)$, $(1, 0, 1)$
> > $\mathbf e_1 = \frac{1}{\sqrt2}(1, 1, 0)$. $\mathbf w = (1, 0, 1) - \frac12(1, 1, 0) = (\frac12, -\frac12, 1)$, $\mathbf e_2 = \frac{1}{\sqrt6}(1, -1, 2)$.
>
> **Gram–Schmidt**: $u_1 = v_1$, $u_k = v_k - \sum_{j<k}\frac{\langle v_k, u_j\rangle}{\langle u_j, u_j\rangle}u_j$, then normalise. Orthonormal bases make coordinates easy: $v = \sum\langle v, e_i\rangle e_i$ and $\|v\|^2 = \sum|\langle v, e_i\rangle|^2$ (Parseval).
>
> > [!example] Orthogonalise $1, x, x^2$ on $[-1, 1]$
> > $u_1 = 1$; $u_2 = x$ (already orthogonal: $\int_{-1}^1x\,dx = 0$); $u_3 = x^2 - \frac{\langle x^2, 1\rangle}{\langle1,1\rangle} = x^2 - \frac{2/3}{2} = x^2 - \frac13$. Up to scaling these are the **Legendre polynomials** $1, x, \frac12(3x^2 - 1)$.


## 50.4 Projections and least squares

> [!sec]- Read 50.4
> The **orthogonal projection** of $\mathbf v$ onto a subspace $W$ with orthonormal basis is $\sum\langle\mathbf v, \mathbf e_i\rangle\mathbf e_i$; it is the closest point of $W$ to $\mathbf v$. For an inconsistent $A\mathbf x = \mathbf b$, the **least squares** solution solves the **normal equations** $A^TA\mathbf x = A^T\mathbf b$. The **orthogonal complement** $W^\perp$ satisfies $V = W \oplus W^\perp$.
>
> The orthogonal projection onto a subspace $W$ gives the **closest point** in $W$. With $A$ having independent columns, the least-squares solution of an inconsistent $A\mathbf x = \mathbf b$ solves the **normal equations** $A^TA\mathbf x = A^T\mathbf b$.
>
> > [!example] Best straight line through $(0, 1)$, $(1, 2)$, $(2, 2)$, $(3, 4)$
> > $A = \begin{pmatrix}1 & 0\\1 & 1\\1 & 2\\1 & 3\end{pmatrix}$, $A^TA = \begin{pmatrix}4 & 6\\6 & 14\end{pmatrix}$, $A^T\mathbf b = \begin{pmatrix}9\\18\end{pmatrix}$. Solving: $c = 0.9$, $m = 0.9$, so $y = 0.9 + 0.9x$. (The same answer as the statistics formula $b = \frac{S_{xy}}{S_{xx}}$.)


## 50.5 Adjoints and the spectral theorem

> [!sec]- Read 50.5
> The **adjoint** $T^*$ satisfies $\langle T\mathbf u, \mathbf v\rangle = \langle\mathbf u, T^*\mathbf v\rangle$; for matrices it is the (conjugate) transpose. **Self-adjoint** operators have real eigenvalues and an orthonormal eigenbasis (**spectral theorem**). **Orthogonal** (unitary) matrices preserve inner products: $Q^TQ = I$. Positive definite matrices have all eigenvalues positive.
>
> The **adjoint** $T^*$ satisfies $\langle Tu, v\rangle = \langle u, T^*v\rangle$ (for matrices, the conjugate transpose). **Spectral theorem**: a self-adjoint operator on a finite-dimensional inner product space has real eigenvalues and an orthonormal basis of eigenvectors. Normal operators ($TT^* = T^*T$) are exactly the unitarily diagonalisable ones over $\mathbb C$.

## Key Terms

[[50 Definitions#Inner product|inner product]], [[50 Definitions#Norm|norm]], [[50 Definitions#Orthogonal|orthogonal]], [[50 Definitions#Orthonormal basis|orthonormal basis]], [[50 Definitions#Cauchy–Schwarz inequality|cauchy–schwarz inequality]], [[50 Definitions#Gram–Schmidt process|gram–schmidt process]], [[50 Definitions#Orthogonal projection|orthogonal projection]], [[50 Definitions#Self-adjoint operator|self-adjoint operator]], [[50 Definitions#Spectral theorem|spectral theorem]]

## Summary

Inner products give lengths and angles in any vector space; use orthonormal bases, Gram–Schmidt, projections, least squares and the spectral theorem.

---
Worked problems are in [[50 Practice Questions]] and the chapter paper is [[50 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 50})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 50, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
