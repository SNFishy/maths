---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 13
page: "source"
tags: ["oc/ch13", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 13"]]})
```

> [!tabs]
> **Source** [[13 Simple Notes|Simple]] [[13 Derivations|Proofs]] [[13 Flashcards|Flashcards]] [[13 Practice Questions|Questions]] [[13 Exam Paper|Paper]] [[13 Definitions|Defs]] [[13 Equations|Eqns]] [[12 Source Notes|◀ 12]] [[14 Source Notes|14 ▶]]

# 13 · Vectors

> [!lede]
> The full notes for chapter 13, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 13 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 13})
```

## Contents
[[#13.1 Vectors and scalars|13.1]] · [[#13.2 Adding and scaling|13.2]] · [[#13.3 Position vectors|13.3]] · [[#13.4 Direction and geometry|13.4]] · [[#13.5 Vectors in mechanics|13.5]]

## 13.1 Vectors and scalars

> [!sec]- Read 13.1
> A **vector** has magnitude and direction; a **scalar** has magnitude only. In 2D or 3D write $\mathbf a = x\mathbf i + y\mathbf j + z\mathbf k$ or as a column $\begin{pmatrix}x\\y\\z\end{pmatrix}$. The **magnitude** is $|\mathbf a| = \sqrt{x^2 + y^2 + z^2}$ and a **unit vector** in the direction of $\mathbf a$ is $\frac{\mathbf a}{|\mathbf a|}$.


## 13.2 Adding and scaling

> [!sec]- Read 13.2
> Add componentwise; geometrically place vectors nose to tail (the triangle law). $k\mathbf a$ is parallel to $\mathbf a$ with $|k|$ times the length; negative $k$ reverses direction. Two vectors are **parallel** if one is a scalar multiple of the other.


## 13.3 Position vectors

> [!sec]- Read 13.3
> The **position vector** of $A$ is $\overrightarrow{OA} = \mathbf a$. Then $\overrightarrow{AB} = \mathbf b - \mathbf a$ and the distance $AB = |\mathbf b - \mathbf a|$. The midpoint of $AB$ is $\frac12(\mathbf a + \mathbf b)$. Points are **collinear** if $\overrightarrow{AB}$ is a multiple of $\overrightarrow{AC}$.
>
> > [!example] Do $A(1, 2)$, $B(3, 5)$, $C(7, 11)$ lie on a line?
> > $\overrightarrow{AB} = (2, 3)$, $\overrightarrow{AC} = (6, 9) = 3\overrightarrow{AB}$. Yes, collinear.


## 13.4 Direction and geometry

> [!sec]- Read 13.4
> The angle a 2D vector $x\mathbf i + y\mathbf j$ makes with $\mathbf i$ is $\tan^{-1}\frac yx$ (check the quadrant). In geometric proofs, express every vector in terms of two base vectors and compare coefficients: if $\lambda\mathbf a + \mu\mathbf b = \mathbf 0$ with $\mathbf a$, $\mathbf b$ non-parallel, then $\lambda = \mu = 0$.


## 13.5 Vectors in mechanics

> [!sec]- Read 13.5
> Displacement, velocity, acceleration and force are vectors. Speed is the magnitude of velocity. Resultant forces are vector sums.

## Key Terms

[[13 Definitions#Vector|vector]], [[13 Definitions#Scalar|scalar]], [[13 Definitions#Magnitude|magnitude]], [[13 Definitions#Unit vector|unit vector]], [[13 Definitions#Position vector|position vector]], [[13 Definitions#Collinear|collinear]]

## Summary

Vectors have size and direction; add them nose to tail, scale them, and use position vectors to solve geometry problems.

---
Worked problems are in [[13 Practice Questions]] and the chapter paper is [[13 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 13})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 13, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
