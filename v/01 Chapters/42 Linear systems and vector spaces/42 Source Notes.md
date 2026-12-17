---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 42
page: "source"
tags: ["oc/ch42", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> **Source** [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Source Notes|◀ 41]] [[43 Source Notes|43 ▶]]

# 42 · Linear systems and vector spaces

> [!lede]
> The full notes for chapter 42, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 42 · Source Notes
> Written for this site from the Open University M103 text and standard first-year linear algebra courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 42})
```

## Contents
[[#42.1 Gaussian elimination|42.1]] · [[#42.2 Vector spaces|42.2]] · [[#42.3 Span, independence, basis|42.3]] · [[#42.4 Linear maps|42.4]] · [[#42.5 Solution structure|42.5]]

## 42.1 Gaussian elimination

> [!sec]- Read 42.1
> Write $A\mathbf x = \mathbf b$ as an augmented matrix and use **row operations** (swap rows, scale a row by non-zero $k$, add a multiple of one row to another) to reach **row echelon form**, then **reduced row echelon form** (RREF). Pivot columns give **leading variables**; the rest are **free**. A row $[0 \cdots 0 \mid c]$ with $c \ne 0$ means no solution.


## 42.2 Vector spaces

> [!sec]- Read 42.2
> A **vector space** over $\mathbb R$ is a set with addition and scalar multiplication satisfying the usual axioms. Examples: $\mathbb R^n$, polynomials of degree $\le n$, $m\times n$ matrices, continuous functions. A **subspace** is a non-empty subset closed under addition and scalar multiplication (equivalently contains $\mathbf 0$ and is closed under linear combinations).


## 42.3 Span, independence, basis

> [!sec]- Read 42.3
> The **span** of $\mathbf v_1, \ldots, \mathbf v_k$ is all linear combinations. They are **linearly independent** if $\sum\lambda_i\mathbf v_i = \mathbf 0 \Rightarrow$ all $\lambda_i = 0$. A **basis** is an independent spanning set; every basis has the same size, the **dimension**. In $\mathbb R^n$, $n$ vectors form a basis iff the matrix with them as columns has non-zero determinant.


## 42.4 Linear maps

> [!sec]- Read 42.4
> $T: V \to W$ is **linear** if $T(\mathbf u + \mathbf v) = T\mathbf u + T\mathbf v$ and $T(\lambda\mathbf v) = \lambda T\mathbf v$. Its **kernel** $\ker T = \{\mathbf v: T\mathbf v = \mathbf 0\}$ and **image** are subspaces. **Rank–nullity**: $\dim V = \operatorname{rank}T + \operatorname{nullity}T$.
>
> > [!example] $A = \begin{pmatrix}1 & 2 & 3\\2 & 4 & 6\end{pmatrix}$
> > RREF $\begin{pmatrix}1 & 2 & 3\\0 & 0 & 0\end{pmatrix}$: rank 1, nullity $3 - 1 = 2$.


## 42.5 Solution structure

> [!sec]- Read 42.5
> The solutions of $A\mathbf x = \mathbf b$ (if any) are $\mathbf x_p + \ker A$: one particular solution plus the null space. For square $A$ the following are equivalent: $A$ invertible, $\det A \ne 0$, rank $n$, $\ker A = \{\mathbf 0\}$, columns form a basis.

## Key Terms

[[42 Definitions#Row echelon form|row echelon form]], [[42 Definitions#Reduced row echelon form|reduced row echelon form]], [[42 Definitions#Vector space|vector space]], [[42 Definitions#Subspace|subspace]], [[42 Definitions#Linearly independent|linearly independent]], [[42 Definitions#Span|span]], [[42 Definitions#Basis|basis]], [[42 Definitions#Dimension|dimension]], [[42 Definitions#Rank–nullity theorem|rank–nullity theorem]]

## Summary

Solve linear systems by row reduction, then generalise to vector spaces: span, independence, basis, dimension, rank and nullity.

---
Worked problems are in [[42 Practice Questions]] and the chapter paper is [[42 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 42})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 42, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
