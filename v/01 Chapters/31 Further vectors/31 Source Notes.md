---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 31
page: "source"
tags: ["oc/ch31", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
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
await dv.view("_Scripts/readtrack", {ch: 31, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 31})
```

## Contents
[[#31.1 The scalar product|31.1]] · [[#31.2 Lines in 3D|31.2]] · [[#31.3 Planes|31.3]] · [[#31.4 The vector product|31.4]] · [[#31.5 Distances|31.5]]

## 31.1 The scalar product

> [!sec]- Read 31.1
> $\mathbf a\cdot\mathbf b = a_1b_1 + a_2b_2 + a_3b_3 = |\mathbf a||\mathbf b|\cos\theta$. Vectors are **perpendicular** iff $\mathbf a\cdot\mathbf b = 0$. Use it to find angles between lines (via direction vectors) and between planes (via normals).


## 31.2 Lines in 3D

> [!sec]- Read 31.2
> A line through $A$ with direction $\mathbf d$: $\mathbf r = \mathbf a + \lambda\mathbf d$. Cartesian form: $\frac{x - a_1}{d_1} = \frac{y - a_2}{d_2} = \frac{z - a_3}{d_3}$. Two lines either intersect, are parallel, or are **skew** (neither).


## 31.3 Planes

> [!sec]- Read 31.3
> A plane with normal $\mathbf n$ through $A$: $\mathbf r\cdot\mathbf n = \mathbf a\cdot\mathbf n$, i.e. $n_1x + n_2y + n_3z = d$. Parametric form $\mathbf r = \mathbf a + \lambda\mathbf b + \mu\mathbf c$. The angle between a line and a plane is $90°$ minus the angle between the line and the normal.


## 31.4 The vector product

> [!sec]- Read 31.4
> $\mathbf a\times\mathbf b = \begin{pmatrix}a_2b_3 - a_3b_2\\a_3b_1 - a_1b_3\\a_1b_2 - a_2b_1\end{pmatrix}$, perpendicular to both with magnitude $|\mathbf a||\mathbf b|\sin\theta$ (the area of the parallelogram). $\mathbf b\times\mathbf a = -\mathbf a\times\mathbf b$. Use it to find a normal to a plane through three points. The **scalar triple product** $\mathbf a\cdot(\mathbf b\times\mathbf c)$ is the volume of the parallelepiped.


## 31.5 Distances

> [!sec]- Read 31.5
> Point to plane $n_1x + n_2y + n_3z = d$: $\frac{|n_1x_0 + n_2y_0 + n_3z_0 - d|}{|\mathbf n|}$. Between skew lines: $\frac{|(\mathbf b - \mathbf a)\cdot(\mathbf d_1\times\mathbf d_2)|}{|\mathbf d_1\times\mathbf d_2|}$. Point to line: minimise, or use $\frac{|(\mathbf p - \mathbf a)\times\mathbf d|}{|\mathbf d|}$.
>
> > [!example] Distance from $(1, 2, 3)$ to $2x - y + 2z = 1$
> > $\frac{|2 - 2 + 6 - 1|}{3} = \frac53$.

## Key Terms

[[31 Definitions#Scalar product|scalar product]], [[31 Definitions#Vector product|vector product]], [[31 Definitions#Direction vector|direction vector]], [[31 Definitions#Normal vector|normal vector]], [[31 Definitions#Skew lines|skew lines]], [[31 Definitions#Scalar triple product|scalar triple product]]

## Summary

Use the scalar and vector products to find angles, normals, lines and planes in 3D, and distances between them.

---
Worked problems are in [[31 Practice Questions]] and the chapter paper is [[31 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 31})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 31, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
