---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 29
page: "source"
tags: ["oc/ch29", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 29"]]})
```

> [!tabs]
> **Source** [[29 Simple Notes|Simple]] [[29 Derivations|Proofs]] [[29 Flashcards|Flashcards]] [[29 Practice Questions|Questions]] [[29 Exam Paper|Paper]] [[29 Definitions|Defs]] [[29 Equations|Eqns]] [[28 Source Notes|◀ 28]] [[30 Source Notes|30 ▶]]

# 29 · Matrices

> [!lede]
> The full notes for chapter 29, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 29 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 29})
```

## Contents
[[#29.1 Matrix arithmetic|29.1]] · [[#29.2 Determinants and inverses|29.2]] · [[#29.3 Transformations|29.3]] · [[#29.4 Simultaneous equations|29.4]]

## 29.1 Matrix arithmetic

> [!sec]- Read 29.1
> An $m \times n$ matrix has $m$ rows and $n$ columns. Add entrywise (same size). The product $AB$ exists if $A$ is $m \times n$ and $B$ is $n \times p$; entry $(i, j)$ is row $i$ of $A$ dotted with column $j$ of $B$. Matrix multiplication is **associative** but **not commutative**: usually $AB \ne BA$. The **identity** $I$ has $AI = IA = A$.
>
> Matrix multiplication is **not commutative**: usually $AB \ne BA$. It is associative, $(AB)C = A(BC)$, and the identity $I$ satisfies $AI = IA = A$. The entry in row $i$, column $j$ of $AB$ is (row $i$ of $A$) · (column $j$ of $B$).
>
> > [!example] Find $AB$ and $BA$
> > $A = \begin{pmatrix}1 & 2\\0 & 1\end{pmatrix}$, $B = \begin{pmatrix}0 & 1\\1 & 0\end{pmatrix}$. $AB = \begin{pmatrix}2 & 1\\1 & 0\end{pmatrix}$ but $BA = \begin{pmatrix}0 & 1\\1 & 2\end{pmatrix}$.


## 29.2 Determinants and inverses

> [!sec]- Read 29.2
> For $\begin{pmatrix}a & b\\c & d\end{pmatrix}$, $\det = ad - bc$ and the **inverse** is $\frac{1}{ad - bc}\begin{pmatrix}d & -b\\-c & a\end{pmatrix}$. A matrix with $\det = 0$ is **singular** (no inverse). For $3\times3$ expand along a row using cofactors. $(AB)^{-1} = B^{-1}A^{-1}$ and $\det(AB) = \det A\det B$.
>
> $\det$ is the area scale factor of the transformation (in 3D, the volume scale factor); a negative determinant means the orientation is reversed (a reflection is involved). A matrix with $\det = 0$ squashes the plane onto a line or point, so no inverse can undo it. For products, $\det(AB) = \det A\det B$ and $(AB)^{-1} = B^{-1}A^{-1}$ (reverse order: "socks and shoes").
>
> > [!example] $3 \times 3$ determinant
> > $\det\begin{pmatrix}2 & 1 & 0\\1 & 3 & 1\\0 & 2 & 4\end{pmatrix} = 2(12 - 2) - 1(4 - 0) + 0 = 16$, expanding along the top row with signs $+ - +$.


## 29.3 Transformations

> [!sec]- Read 29.3
> A $2\times2$ matrix maps $\begin{pmatrix}x\\y\end{pmatrix}$ to a new point; its columns are the images of $\mathbf i$ and $\mathbf j$. Rotation by $\theta$: $\begin{pmatrix}\cos\theta & -\sin\theta\\\sin\theta & \cos\theta\end{pmatrix}$. Reflection in $y = x$: $\begin{pmatrix}0 & 1\\1 & 0\end{pmatrix}$. $|\det|$ is the **area scale factor**; a negative determinant reverses orientation. $BA$ means apply $A$ first. **Invariant points** satisfy $M\mathbf x = \mathbf x$; **invariant lines** map to themselves.
>
> To find the matrix of a transformation, ask where $\mathbf i$ and $\mathbf j$ go; those images are the columns. Rotation by $\theta$ anticlockwise: $\begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$; reflection in $y = x\tan\theta$: $\begin{pmatrix}\cos2\theta & \sin2\theta\\ \sin2\theta & -\cos2\theta\end{pmatrix}$. "$A$ then $B$" is the matrix $BA$.
>
> > [!example] Invariant lines
> > For $M = \begin{pmatrix}3 & 1\\2 & 2\end{pmatrix}$, a line $y = mx$ through the origin is invariant if $(x, mx)$ maps to a point on it: $(3 + m)x$ and $(2 + 2m)x$ with $2 + 2m = m(3 + m)$, i.e. $m^2 + m - 2 = 0$, $m = 1$ or $-2$. The lines $y = x$ and $y = -2x$ are invariant.


## 29.4 Simultaneous equations

> [!sec]- Read 29.4
> $A\mathbf x = \mathbf b$ has the unique solution $\mathbf x = A^{-1}\mathbf b$ when $\det A \ne 0$. If $\det A = 0$ there are no solutions or infinitely many. Geometrically three planes may meet at a point, along a line (sheaf), or not at all (prism, parallel planes).
>
> > [!example] $\begin{pmatrix}2 & 1\\5 & 3\end{pmatrix}\mathbf x = \begin{pmatrix}4\\11\end{pmatrix}$
> > $\det = 1$, inverse $\begin{pmatrix}3 & -1\\-5 & 2\end{pmatrix}$, $\mathbf x = \begin{pmatrix}1\\2\end{pmatrix}$.
>
> Geometrically, three equations in three unknowns are three planes. With $\det \ne 0$ they meet at a single point. With $\det = 0$: they may form a **sheaf** (meeting in a common line, infinitely many solutions), a **prism** (each pair meets but no common point), or include parallel planes (no solutions). Use elimination to tell which.
>
> > [!example] Using the inverse
> > $\begin{pmatrix}2 & 1\\5 & 3\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix} = \begin{pmatrix}4\\11\end{pmatrix}$. $\det = 1$, inverse $\begin{pmatrix}3 & -1\\-5 & 2\end{pmatrix}$, so $\begin{pmatrix}x\\y\end{pmatrix} = \begin{pmatrix}1\\2\end{pmatrix}$.

## Key Terms

[[29 Definitions#Matrix|matrix]], [[29 Definitions#Identity matrix|identity matrix]], [[29 Definitions#Determinant|determinant]], [[29 Definitions#Inverse matrix|inverse matrix]], [[29 Definitions#Singular matrix|singular matrix]], [[29 Definitions#Invariant point|invariant point]], [[29 Definitions#Invariant line|invariant line]]

## Summary

Matrices store linear maps; multiply, find determinants and inverses, and use them for transformations and simultaneous equations.

---
Worked problems are in [[29 Practice Questions]] and the chapter paper is [[29 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 29})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 29, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
