---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 48
page: "source"
tags: ["oc/ch48", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> **Source** [[48 Simple Notes|Simple]] [[48 Derivations|Proofs]] [[48 Flashcards|Flashcards]] [[48 Practice Questions|Questions]] [[48 Exam Paper|Paper]] [[48 Definitions|Defs]] [[48 Equations|Eqns]] [[47 Source Notes|◀ 47]] [[49 Source Notes|49 ▶]]

# 48 · Vector calculus

> [!lede]
> The full notes for chapter 48, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 48 · Source Notes
> Written for this site from standard second-year vector calculus courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 48, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 48})
```

## Contents
[[#48.1 Vector fields and operators|48.1]] · [[#48.2 Line integrals|48.2]] · [[#48.3 Surface integrals|48.3]] · [[#48.4 The big theorems|48.4]] · [[#48.5 Applications|48.5]]

## 48.1 Vector fields and operators

> [!sec]- Read 48.1
> A **vector field** $\mathbf F(x, y, z)$ assigns a vector to each point. With $\nabla = (\partial_x, \partial_y, \partial_z)$: **divergence** $\nabla\cdot\mathbf F = \partial_xF_1 + \partial_yF_2 + \partial_zF_3$ (net outflow per unit volume) and **curl** $\nabla\times\mathbf F$ (local rotation). Identities: $\nabla\times(\nabla f) = \mathbf 0$, $\nabla\cdot(\nabla\times\mathbf F) = 0$, $\nabla\cdot\nabla f = \nabla^2f$ (the **Laplacian**).


## 48.2 Line integrals

> [!sec]- Read 48.2
> $\int_C\mathbf F\cdot d\mathbf r = \int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt$: the work done by $\mathbf F$ along $C$. A field is **conservative** if $\mathbf F = \nabla\phi$; then $\int_C\mathbf F\cdot d\mathbf r = \phi(B) - \phi(A)$ is path-independent. On a simply connected region, conservative ⇔ $\nabla\times\mathbf F = \mathbf 0$.
>
> > [!example] $\mathbf F = (2xy, x^2)$ from $(0, 0)$ to $(1, 2)$
> > $\mathbf F = \nabla(x^2y)$, so the integral is $1\cdot2 - 0 = 2$ along any path.


## 48.3 Surface integrals

> [!sec]- Read 48.3
> For a surface $\mathbf r(u, v)$, $d\mathbf S = (\mathbf r_u\times\mathbf r_v)\,du\,dv$. **Flux** $\iint_S\mathbf F\cdot d\mathbf S$ measures flow through $S$.


## 48.4 The big theorems

> [!sec]- Read 48.4
> **Green**: $\oint_C(P\,dx + Q\,dy) = \iint_D(Q_x - P_y)\,dA$ for a positively oriented boundary. **Stokes**: $\oint_{\partial S}\mathbf F\cdot d\mathbf r = \iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$. **Divergence (Gauss)**: $\oiint_{\partial V}\mathbf F\cdot d\mathbf S = \iiint_V\nabla\cdot\mathbf F\,dV$. Each says: the integral of a derivative over a region equals an integral over its boundary.


## 48.5 Applications

> [!sec]- Read 48.5
> Green gives areas: $A = \frac12\oint(x\,dy - y\,dx)$. Gauss gives conservation laws (continuity equation) and Gauss's law in electrostatics. Stokes underlies circulation and Faraday's law.

## Key Terms

[[48 Definitions#Vector field|vector field]], [[48 Definitions#Divergence|divergence]], [[48 Definitions#Curl|curl]], [[48 Definitions#Laplacian|laplacian]], [[48 Definitions#Line integral|line integral]], [[48 Definitions#Conservative field|conservative field]], [[48 Definitions#Flux|flux]], [[48 Definitions#Divergence theorem|divergence theorem]], [[48 Definitions#Stokes' theorem|stokes' theorem]]

## Summary

Div, grad and curl; line and surface integrals; and the theorems of Green, Stokes and Gauss that link them.

---
Worked problems are in [[48 Practice Questions]] and the chapter paper is [[48 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 48})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 48, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
