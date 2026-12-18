---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 48
page: "source"
tags: ["oc/ch48", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> **Source** [[48 Simple Notes|Simple]] [[48 Derivations|Proofs]] [[48 Flashcards|Flashcards]] [[48 Practice Questions|Questions]] [[48 Exam Paper|Paper]] [[48 Definitions|Defs]] [[48 Equations|Eqns]] [[47 Source Notes|◀ 47]] [[49 Source Notes|49 ▶]]

# 48 · Vector calculus

> [!lede]
> The full notes for chapter 48, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 48 · Source Notes
> Written for this site from standard second-year vector calculus courses, with worked examples and exam links.
>
> **Read alongside:** OpenStax *Calculus Volume 3*, section 6.4 (Green's theorem)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 48, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 48})
```

## Contents
[[#48.1 Vector fields and operators|48.1]] · [[#48.2 Line integrals|48.2]] · [[#48.3 Surface integrals|48.3]] · [[#48.4 The big theorems|48.4]] · [[#48.5 Applications|48.5]] · [[#48.6 Green's theorem as a shortcut (after OpenStax 6.4)|48.6]]

## 48.1 Vector fields and operators

> [!sec]- Read 48.1
> A **vector field** $\mathbf F(x, y, z)$ assigns a vector to each point. With $\nabla = (\partial_x, \partial_y, \partial_z)$: **divergence** $\nabla\cdot\mathbf F = \partial_xF_1 + \partial_yF_2 + \partial_zF_3$ (net outflow per unit volume) and **curl** $\nabla\times\mathbf F$ (local rotation). Identities: $\nabla\times(\nabla f) = \mathbf 0$, $\nabla\cdot(\nabla\times\mathbf F) = 0$, $\nabla\cdot\nabla f = \nabla^2f$ (the **Laplacian**).
>
> $\nabla f$ (gradient of a scalar), $\nabla\cdot\mathbf F$ (divergence: net outflow per unit volume), $\nabla\times\mathbf F$ (curl: rotation). Two identities: $\nabla\times(\nabla f) = \mathbf 0$ and $\nabla\cdot(\nabla\times\mathbf F) = 0$. On a simply connected region, $\nabla\times\mathbf F = \mathbf 0$ exactly when $\mathbf F = \nabla\phi$ for some potential $\phi$ (a **conservative** field).
>
> > [!example] Is $\mathbf F = (2xy + z, x^2, x)$ conservative?
> > $\nabla\times\mathbf F = (0 - 0, 1 - 1, 2x - 2x) = \mathbf 0$. Potential: $\phi = x^2y + xz$.


## 48.2 Line integrals

> [!sec]- Read 48.2
> $\int_C\mathbf F\cdot d\mathbf r = \int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt$: the work done by $\mathbf F$ along $C$. A field is **conservative** if $\mathbf F = \nabla\phi$; then $\int_C\mathbf F\cdot d\mathbf r = \phi(B) - \phi(A)$ is path-independent. On a simply connected region, conservative ⇔ $\nabla\times\mathbf F = \mathbf 0$.
>
> > [!example] $\mathbf F = (2xy, x^2)$ from $(0, 0)$ to $(1, 2)$
> > $\mathbf F = \nabla(x^2y)$, so the integral is $1\cdot2 - 0 = 2$ along any path.
>
> $\int_C\mathbf F\cdot d\mathbf r = \int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt$: the work done by $\mathbf F$ along $C$. For a conservative field it depends only on the endpoints: $\phi(B) - \phi(A)$, and is zero round any closed loop.
>
> > [!example] $\mathbf F = (-y, x)$ round the unit circle
> > $\mathbf r = (\cos t, \sin t)$, $\mathbf r' = (-\sin t, \cos t)$, $\mathbf F\cdot\mathbf r' = \sin^2t + \cos^2t = 1$. Integral $2\pi \ne 0$, so $\mathbf F$ is not conservative (its curl is $2\mathbf k$).


## 48.3 Surface integrals

> [!sec]- Read 48.3
> For a surface $\mathbf r(u, v)$, $d\mathbf S = (\mathbf r_u\times\mathbf r_v)\,du\,dv$. **Flux** $\iint_S\mathbf F\cdot d\mathbf S$ measures flow through $S$.
>
> For a surface $\mathbf r(u, v)$, the vector area element is $d\mathbf S = (\mathbf r_u\times\mathbf r_v)\,du\,dv$, and the flux of $\mathbf F$ is $\iint\mathbf F\cdot d\mathbf S$.
>
> > [!example] Flux of $\mathbf F = (x, y, z)$ out of the sphere of radius $a$
> > On the sphere $\mathbf F = a\hat{\mathbf n}$, so $\mathbf F\cdot\hat{\mathbf n} = a$ and the flux is $a \times 4\pi a^2 = 4\pi a^3$.


## 48.4 The big theorems

> [!sec]- Read 48.4
> **Green**: $\oint_C(P\,dx + Q\,dy) = \iint_D(Q_x - P_y)\,dA$ for a positively oriented boundary. **Stokes**: $\oint_{\partial S}\mathbf F\cdot d\mathbf r = \iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$. **Divergence (Gauss)**: $\oiint_{\partial V}\mathbf F\cdot d\mathbf S = \iiint_V\nabla\cdot\mathbf F\,dV$. Each says: the integral of a derivative over a region equals an integral over its boundary.
>
> **Green** (plane): $\oint_C P\,dx + Q\,dy = \iint_R(Q_x - P_y)\,dA$. **Stokes**: $\oint_C\mathbf F\cdot d\mathbf r = \iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$. **Divergence (Gauss)**: $\iint_{\partial V}\mathbf F\cdot d\mathbf S = \iiint_V\nabla\cdot\mathbf F\,dV$. All say "the integral of a derivative over a region equals the integral over its boundary", generalising the fundamental theorem of calculus.
>
> > [!example] Check the sphere flux with Gauss
> > $\nabla\cdot(x, y, z) = 3$, so the flux is $3 \times \frac43\pi a^3 = 4\pi a^3$ ✓.
>
> > [!example] Area by Green's theorem
> > With $P = -\frac y2$, $Q = \frac x2$: area $= \frac12\oint(x\,dy - y\,dx)$. For the ellipse $(a\cos t, b\sin t)$ this gives $\frac12\int_0^{2\pi}ab\,dt = \pi ab$.


## 48.5 Applications

> [!sec]- Read 48.5
> Green gives areas: $A = \frac12\oint(x\,dy - y\,dx)$. Gauss gives conservation laws (continuity equation) and Gauss's law in electrostatics. Stokes underlies circulation and Faraday's law.
>
> Physics in vector calculus: Gauss's law $\nabla\cdot\mathbf E = \frac{\rho}{\varepsilon_0}$; conservation of mass $\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\mathbf u) = 0$ (derived from the divergence theorem applied to any fixed volume); heat flow $\frac{\partial T}{\partial t} = k\nabla^2T$, where $\nabla^2 = \nabla\cdot\nabla$ is the Laplacian.


## 48.6 Green's theorem as a shortcut (after OpenStax 6.4)

> [!sec]- Read 48.6
> For a simple closed curve $C$ traced anticlockwise around a region $D$,
> $$\oint_C P\,dx + Q\,dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA.$$
> OpenStax uses it both ways: to turn a hard line integral into an easy double integral, and to find **areas** from a boundary alone, since choosing $P = -\frac{y}{2}$, $Q = \frac{x}{2}$ gives
> $$\text{Area}(D) = \frac12 \oint_C x\,dy - y\,dx.$$
>
> > [!example] Area of an ellipse from its boundary
> > Parametrise $x = a\cos t$, $y = b\sin t$, $0 \le t \le 2\pi$. Then $x\,dy - y\,dx = ab\cos^2 t\,dt + ab\sin^2 t\,dt = ab\,dt$.
> > Area $= \frac12 \int_0^{2\pi} ab\,dt = \pi ab$.

## Key Terms

[[48 Definitions#Vector field|vector field]], [[48 Definitions#Divergence|divergence]], [[48 Definitions#Curl|curl]], [[48 Definitions#Laplacian|laplacian]], [[48 Definitions#Line integral|line integral]], [[48 Definitions#Conservative field|conservative field]], [[48 Definitions#Flux|flux]], [[48 Definitions#Divergence theorem|divergence theorem]], [[48 Definitions#Stokes' theorem|stokes' theorem]]

## Summary

Div, grad and curl; line and surface integrals; and the theorems of Green, Stokes and Gauss that link them.

---
Worked problems are in [[48 Practice Questions]] and the chapter paper is [[48 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 48})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 48, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
