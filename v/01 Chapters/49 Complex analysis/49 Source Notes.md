---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 49
page: "source"
tags: ["oc/ch49", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> **Source** [[49 Simple Notes|Simple]] [[49 Derivations|Proofs]] [[49 Flashcards|Flashcards]] [[49 Practice Questions|Questions]] [[49 Exam Paper|Paper]] [[49 Definitions|Defs]] [[49 Equations|Eqns]] [[48 Source Notes|◀ 48]] [[50 Source Notes|50 ▶]]

# 49 · Complex analysis

> [!lede]
> The full notes for chapter 49, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 49 · Source Notes
> Written for this site from standard second-year complex analysis courses and the Siklos advanced problems collection, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 49})
```

## Contents
[[#49.1 Holomorphic functions|49.1]] · [[#49.2 Elementary functions|49.2]] · [[#49.3 Contour integrals and Cauchy's theorem|49.3]] · [[#49.4 Series and singularities|49.4]] · [[#49.5 The residue theorem|49.5]] · [[#49.6 Big consequences|49.6]]

## 49.1 Holomorphic functions

> [!sec]- Read 49.1
> $f(z) = u + iv$ is **holomorphic** (complex differentiable) on an open set if $f'(z) = \lim_{h\to0}\frac{f(z + h) - f(z)}{h}$ exists there, $h$ complex. This forces the **Cauchy–Riemann equations** $u_x = v_y$, $u_y = -v_x$; then $u$ and $v$ are **harmonic**. $\bar z$ and $|z|^2$ are not holomorphic (except $|z|^2$ at 0).


## 49.2 Elementary functions

> [!sec]- Read 49.2
> $e^z = e^x(\cos y + i\sin y)$ is periodic with period $2\pi i$. $\log z = \ln|z| + i\arg z$ is multivalued; choose a **branch** by cutting the plane. $z^a = e^{a\log z}$.


## 49.3 Contour integrals and Cauchy's theorem

> [!sec]- Read 49.3
> $\int_\gamma f(z)\,dz = \int_a^bf(\gamma(t))\gamma'(t)\,dt$. Key example: $\oint_{|z|=r}\frac{dz}{z} = 2\pi i$. **Cauchy's theorem**: if $f$ is holomorphic inside and on a simple closed contour $\gamma$ then $\oint_\gamma f = 0$. **Cauchy's integral formula**: $f(a) = \frac{1}{2\pi i}\oint\frac{f(z)}{z - a}dz$; so holomorphic functions are infinitely differentiable.


## 49.4 Series and singularities

> [!sec]- Read 49.4
> Holomorphic functions have Taylor series. Near an isolated singularity, $f$ has a **Laurent series** $\sum_{n=-\infty}^\infty a_n(z - a)^n$. The singularity is **removable** (no negative powers), a **pole of order $m$** (finitely many, lowest $(z - a)^{-m}$), or **essential** (infinitely many, like $e^{1/z}$). The **residue** is $a_{-1}$.


## 49.5 The residue theorem

> [!sec]- Read 49.5
> $\oint_\gamma f = 2\pi i\sum\operatorname{Res}$ over poles inside. For a simple pole $\operatorname{Res}_{z=a}f = \lim(z - a)f(z)$, or $\frac{p(a)}{q'(a)}$ for $f = \frac pq$. Real integrals: $\int_{-\infty}^\infty\frac{dx}{1 + x^2}$ via a semicircle gives $2\pi i\cdot\frac{1}{2i} = \pi$.
>
> > [!example] $\int_0^{2\pi}\frac{d\theta}{2 + \cos\theta}$
> > With $z = e^{i\theta}$ the integral becomes $\oint\frac{2\,dz}{i(z^2 + 4z + 1)}$; the pole inside is $-2 + \sqrt3$, giving $\frac{2\pi}{\sqrt3}$.


## 49.6 Big consequences

> [!sec]- Read 49.6
> **Liouville**: bounded entire functions are constant, which proves the **fundamental theorem of algebra**. **Maximum modulus**: $|f|$ has no interior maximum unless $f$ is constant.

## Key Terms

[[49 Definitions#Holomorphic|holomorphic]], [[49 Definitions#Cauchy–Riemann equations|cauchy–riemann equations]], [[49 Definitions#Harmonic function|harmonic function]], [[49 Definitions#Branch cut|branch cut]], [[49 Definitions#Laurent series|laurent series]], [[49 Definitions#Pole|pole]], [[49 Definitions#Residue|residue]], [[49 Definitions#Residue theorem|residue theorem]], [[49 Definitions#Entire function|entire function]]

## Summary

Holomorphic functions satisfy the Cauchy–Riemann equations; contour integrals, Cauchy's theorem, Laurent series and residues evaluate hard real integrals.

---
Worked problems are in [[49 Practice Questions]] and the chapter paper is [[49 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 49})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
