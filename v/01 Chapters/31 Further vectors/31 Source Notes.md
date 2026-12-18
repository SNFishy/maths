---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "source"
tags: ["oc/ch31", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> **Source** [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Source Notes|◀ 30]] [[32 Source Notes|32 ▶]]

# 31 · Further vectors

> [!lede]
> The full notes for chapter 31, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 31 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 31})
```

## Contents
[[#31.1 The scalar product|31.1]] · [[#31.2 Lines in 3D|31.2]] · [[#31.3 Planes|31.3]] · [[#31.4 The vector product|31.4]] · [[#31.5 Distances|31.5]]

## 31.1 The scalar product

> [!sec]- Read 31.1
> $\mathbf a\cdot\mathbf b = a_1b_1 + a_2b_2 + a_3b_3 = |\mathbf a||\mathbf b|\cos\theta$. Vectors are **perpendicular** iff $\mathbf a\cdot\mathbf b = 0$. Use it to find angles between lines (via direction vectors) and between planes (via normals).
>
> The angle between two vectors is found from $\cos\theta = \frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|}$; the angle between two lines uses their direction vectors (take the acute angle). Algebra rules: $\mathbf a\cdot\mathbf b = \mathbf b\cdot\mathbf a$, $\mathbf a\cdot(\mathbf b + \mathbf c) = \mathbf a\cdot\mathbf b + \mathbf a\cdot\mathbf c$, $\mathbf a\cdot\mathbf a = |\mathbf a|^2$.
>
> > [!example] Prove the angle in a semicircle is a right angle
> > Centre $O$, diameter $AB$ with $\overrightarrow{OA} = \mathbf a$, $\overrightarrow{OB} = -\mathbf a$, and $P$ on the circle with $\overrightarrow{OP} = \mathbf p$, $|\mathbf p| = |\mathbf a|$. Then $\overrightarrow{AP}\cdot\overrightarrow{BP} = (\mathbf p - \mathbf a)\cdot(\mathbf p + \mathbf a) = |\mathbf p|^2 - |\mathbf a|^2 = 0$. ∎


## 31.2 Lines in 3D

> [!sec]- Read 31.2
> A line through $A$ with direction $\mathbf d$: $\mathbf r = \mathbf a + \lambda\mathbf d$. Cartesian form: $\frac{x - a_1}{d_1} = \frac{y - a_2}{d_2} = \frac{z - a_3}{d_3}$. Two lines either intersect, are parallel, or are **skew** (neither).
>
> Two lines in 3D can be **parallel** (directions multiples), **intersecting** (equate the position vectors, solve two components for $\lambda, \mu$, check the third), or **skew** (neither).
>
> > [!example] Do the lines meet?
> > $\mathbf r = (1, 2, 0) + \lambda(1, -1, 2)$ and $\mathbf r = (4, 1, 3) + \mu(2, 0, 1)$. $x$: $1 + \lambda = 4 + 2\mu$; $y$: $2 - \lambda = 1$, so $\lambda = 1$, $\mu = -1$. $z$: $2\lambda = 2$ and $3 + \mu = 2$: not equal, so the lines are skew.


## 31.3 Planes

> [!sec]- Read 31.3
> A plane with normal $\mathbf n$ through $A$: $\mathbf r\cdot\mathbf n = \mathbf a\cdot\mathbf n$, i.e. $n_1x + n_2y + n_3z = d$. Parametric form $\mathbf r = \mathbf a + \lambda\mathbf b + \mu\mathbf c$. The angle between a line and a plane is $90°$ minus the angle between the line and the normal.
>
> > [!example] Plane through three points
> > $A(1, 0, 2)$, $B(3, 1, 1)$, $C(0, 2, 3)$. $\overrightarrow{AB} = (2, 1, -1)$, $\overrightarrow{AC} = (-1, 2, 1)$. Normal $\overrightarrow{AB}\times\overrightarrow{AC} = (3, -1, 5)$. Plane $3x - y + 5z = 3 + 0 + 10 = 13$.
>
> > [!example] Line meets plane
> > $\mathbf r = (2, 1, -1) + t(1, 1, 2)$ meets $3x - y + 5z = 13$ where $3(2 + t) - (1 + t) + 5(-1 + 2t) = 13$, i.e. $12t = 13$, so $t = \frac{13}{12}$ and the point is $\left(\frac{37}{12}, \frac{25}{12}, \frac{7}{6}\right)$. The angle between a line and a plane is $90°$ minus the angle between the line and the normal.


## 31.4 The vector product

> [!sec]- Read 31.4
> $\mathbf a\times\mathbf b = \begin{pmatrix}a_2b_3 - a_3b_2\\a_3b_1 - a_1b_3\\a_1b_2 - a_2b_1\end{pmatrix}$, perpendicular to both with magnitude $|\mathbf a||\mathbf b|\sin\theta$ (the area of the parallelogram). $\mathbf b\times\mathbf a = -\mathbf a\times\mathbf b$. Use it to find a normal to a plane through three points. The **scalar triple product** $\mathbf a\cdot(\mathbf b\times\mathbf c)$ is the volume of the parallelepiped.
>
> $|\mathbf a\times\mathbf b|$ is the area of the parallelogram on $\mathbf a$ and $\mathbf b$, so the triangle $ABC$ has area $\frac12|\overrightarrow{AB}\times\overrightarrow{AC}|$. The order matters: $\mathbf b\times\mathbf a = -\mathbf a\times\mathbf b$. The **scalar triple product** $\mathbf a\cdot(\mathbf b\times\mathbf c)$ is the volume of the parallelepiped, and is zero exactly when the three vectors are coplanar.


## 31.5 Distances

> [!sec]- Read 31.5
> Point to plane $n_1x + n_2y + n_3z = d$: $\frac{|n_1x_0 + n_2y_0 + n_3z_0 - d|}{|\mathbf n|}$. Between skew lines: $\frac{|(\mathbf b - \mathbf a)\cdot(\mathbf d_1\times\mathbf d_2)|}{|\mathbf d_1\times\mathbf d_2|}$. Point to line: minimise, or use $\frac{|(\mathbf p - \mathbf a)\times\mathbf d|}{|\mathbf d|}$.
>
> > [!example] Distance from $(1, 2, 3)$ to $2x - y + 2z = 1$
> > $\frac{|2 - 2 + 6 - 1|}{3} = \frac53$.
>
> > [!example] Distance from a point to a line
> > Point $P(3, 1, 2)$ and line $\mathbf r = (1, 0, 0) + \lambda(1, 2, 2)$. The foot $F$ has $\overrightarrow{PF}\perp\mathbf d$: $F = (1 + \lambda, 2\lambda, 2\lambda)$, $\overrightarrow{PF} = (\lambda - 2, 2\lambda - 1, 2\lambda - 2)$, and $\overrightarrow{PF}\cdot(1, 2, 2) = 9\lambda - 8 = 0$, so $\lambda = \frac89$. $|PF| = \frac19|(-10, 7, -2)| = \frac{\sqrt{153}}{9} = 1.37$.
>
> The shortest distance between skew lines is along their **common perpendicular**, whose direction is $\mathbf d_1\times\mathbf d_2$; project any vector joining the lines onto it.

## Key Terms

[[31 Definitions#Scalar product|scalar product]], [[31 Definitions#Vector product|vector product]], [[31 Definitions#Direction vector|direction vector]], [[31 Definitions#Normal vector|normal vector]], [[31 Definitions#Skew lines|skew lines]], [[31 Definitions#Scalar triple product|scalar triple product]]

## Summary

Use the scalar and vector products to find angles, normals, lines and planes in 3D, and distances between them.

---
Worked problems are in [[31 Practice Questions]] and the chapter paper is [[31 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 31})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
