---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 48
page: "simple"
tags: ["oc/ch48", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> [[48 Source Notes|Source]] **Simple** [[48 Derivations|Proofs]] [[48 Flashcards|Flashcards]] [[48 Practice Questions|Questions]] [[48 Exam Paper|Paper]] [[48 Definitions|Defs]] [[48 Equations|Eqns]] [[47 Simple Notes|◀ 47]] [[49 Simple Notes|49 ▶]]

# 48 · Vector calculus (simple)

> [!lede]
> Chapter 48 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 48, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 48})
```

> [!oneline] In one sentence
> Div measures spreading, curl measures spinning, and Green, Stokes and Gauss trade an integral of a derivative inside a region for an integral round its boundary.

## What this chapter is about
Vector calculus does calculus on vector fields, like wind velocity or an electric field. It measures how a field spreads out (divergence) and swirls (curl), and its big theorems link integrals over a region to integrals over its boundary.

## The ideas in plain words
### 48.1 Vector fields and operators
A vector field assigns a vector to every point. **Divergence** $\nabla \cdot \mathbf F$ measures outflow from a point (a source or sink). **Curl** $\nabla \times \mathbf F$ measures rotation. A field with zero curl (on a nice region) is **conservative**: $\mathbf F = \nabla\phi$.

### 48.2 Line integrals
$\int_C\mathbf F \cdot d\mathbf r$ adds up the component of $\mathbf F$ along a path, like the work done by a force. Parametrise the curve, substitute and integrate in $t$. For conservative fields the answer depends only on the endpoints: $\phi(B) - \phi(A)$.

### 48.3 Surface integrals
$\iint_S\mathbf F \cdot d\mathbf S$ measures **flux**, how much of the field flows through a surface. Parametrise the surface and use the normal vector $\mathbf r_u \times \mathbf r_v$.

### 48.4 The big theorems
**Green** (2D): a line integral round a closed curve equals a double integral of $Q_x - P_y$ inside. **Stokes**: circulation round a curve equals the flux of the curl through any surface it bounds. **Divergence theorem**: flux out of a closed surface equals the integral of the divergence inside.

### 48.5 Applications
These theorems turn hard integrals into easier ones and give the physics laws (Gauss's law, continuity of fluids) in differential form.

## Worked example
> [!example] Is $\mathbf F = (2xy, x^2)$ conservative? Find $\int_C\mathbf F \cdot d\mathbf r$ from $(0, 0)$ to $(1, 2)$.
> $\frac{\partial}{\partial x}(x^2) = 2x = \frac{\partial}{\partial y}(2xy)$, so yes, with $\phi = x^2y$. The integral is $\phi(1, 2) - \phi(0, 0) = 2$, along any path.

> [!example] Flux of $\mathbf F = (x, y, z)$ out of the sphere of radius $R$
> $\nabla \cdot \mathbf F = 3$, so by the divergence theorem the flux is $3 \times \frac43\pi R^3 = 4\pi R^3$.

## How exams test it
- Compute div and curl, and find a potential function.
- Evaluate a line integral directly, then check it with Green's theorem.
- Use Stokes or the divergence theorem to avoid a hard surface integral.

## Quick summary

### Operators (48.1)
- [[48 Definitions#Divergence|div]] and [[48 Definitions#Curl|curl]]; curl grad $= \mathbf 0$, div curl $= 0$.

### Integrals (48.2–48.3)
- Line integrals as work; [[48 Definitions#Conservative field|conservative]] ⇒ path-independent.
- Flux through surfaces.

### Theorems (48.4–48.5)
- Green (plane), Stokes (surface), [[48 Definitions#Divergence theorem|Gauss]] (volume).

### Common mistakes
- Wrong orientation of the boundary.
- Assuming curl-free implies conservative on regions with holes.

### Links to related chapters
- [[47 Simple Notes|47 · Multivariable calculus]]: partial derivatives and multiple integrals.
- [[54 Simple Notes|54 · Fourier series and PDEs]]: Laplace's equation.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 48})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 48, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
