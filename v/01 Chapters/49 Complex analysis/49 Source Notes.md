---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 49
page: "source"
tags: ["oc/ch49", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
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
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 49})
```

## Contents
[[#49.1 Holomorphic functions|49.1]] · [[#49.2 Elementary functions|49.2]] · [[#49.3 Contour integrals and Cauchy's theorem|49.3]] · [[#49.4 Series and singularities|49.4]] · [[#49.5 The residue theorem|49.5]] · [[#49.6 Big consequences|49.6]]

## 49.1 Holomorphic functions

> [!sec]- Read 49.1
> $f(z) = u + iv$ is **holomorphic** (complex differentiable) on an open set if $f'(z) = \lim_{h\to0}\frac{f(z + h) - f(z)}{h}$ exists there, $h$ complex. This forces the **Cauchy–Riemann equations** $u_x = v_y$, $u_y = -v_x$; then $u$ and $v$ are **harmonic**. $\bar z$ and $|z|^2$ are not holomorphic (except $|z|^2$ at 0).
>
> $f = u + iv$ is **holomorphic** if it is complex-differentiable; this forces the **Cauchy–Riemann equations** $u_x = v_y$, $u_y = -v_x$. Then $u$ and $v$ are harmonic ($\nabla^2u = 0$). $\bar z$ is nowhere complex-differentiable, and $|z|^2$ is complex-differentiable only at $0$, so neither is holomorphic anywhere.
>
> > [!example] Find $v$ so that $u = x^2 - y^2 + 2x$ is the real part of a holomorphic $f$
> > $v_y = u_x = 2x + 2 \Rightarrow v = 2xy + 2y + g(x)$. $v_x = 2y + g' = -u_y = 2y$, so $g$ is constant. $f = z^2 + 2z + c$.


## 49.2 Elementary functions

> [!sec]- Read 49.2
> $e^z = e^x(\cos y + i\sin y)$ is periodic with period $2\pi i$. $\log z = \ln|z| + i\arg z$ is multivalued; choose a **branch** by cutting the plane. $z^a = e^{a\log z}$.
>
> $e^z = e^x(\cos y + i\sin y)$ is periodic with period $2\pi i$ and never zero. $\log z = \ln|z| + i\arg z$ is many-valued; choosing a **branch** (e.g. $-\pi < \arg z \le \pi$) makes it holomorphic off a branch cut. Powers $z^a = e^{a\log z}$ inherit the many values.
>
> > [!example] $i^i$
> > $\log i = i\left(\frac\pi2 + 2k\pi\right)$, so $i^i = e^{i\log i} = e^{-\pi/2 - 2k\pi}$: all real; the principal value is $e^{-\pi/2} \approx 0.208$.


## 49.3 Contour integrals and Cauchy's theorem

> [!sec]- Read 49.3
> $\int_\gamma f(z)\,dz = \int_a^bf(\gamma(t))\gamma'(t)\,dt$. Key example: $\oint_{|z|=r}\frac{dz}{z} = 2\pi i$. **Cauchy's theorem**: if $f$ is holomorphic inside and on a simple closed contour $\gamma$ then $\oint_\gamma f = 0$. **Cauchy's integral formula**: $f(a) = \frac{1}{2\pi i}\oint\frac{f(z)}{z - a}dz$; so holomorphic functions are infinitely differentiable.
>
> $\int_\gamma f(z)\,dz = \int_a^bf(\gamma(t))\gamma'(t)\,dt$. **Cauchy's theorem**: if $f$ is holomorphic on and inside a simple closed curve, $\oint f\,dz = 0$. **Cauchy's integral formula**: $f(a) = \frac{1}{2\pi i}\oint\frac{f(z)}{z - a}dz$, and differentiating, $f^{(n)}(a) = \frac{n!}{2\pi i}\oint\frac{f(z)}{(z - a)^{n+1}}dz$.
>
> > [!example] $\oint_{|z|=1}\dfrac{dz}{z^n}$
> > With $z = e^{it}$: $\int_0^{2\pi}ie^{i(1-n)t}dt$, which is $2\pi i$ if $n = 1$ and $0$ otherwise. This single fact underlies the whole residue theorem.
>
> > [!example] $\oint_{|z|=2}\dfrac{e^z}{(z - 1)^3}dz$
> > $= \frac{2\pi i}{2!}\frac{d^2}{dz^2}e^z\Big|_{z=1} = \pi ie$.


## 49.4 Series and singularities

> [!sec]- Read 49.4
> Holomorphic functions have Taylor series. Near an isolated singularity, $f$ has a **Laurent series** $\sum_{n=-\infty}^\infty a_n(z - a)^n$. The singularity is **removable** (no negative powers), a **pole of order $m$** (finitely many, lowest $(z - a)^{-m}$), or **essential** (infinitely many, like $e^{1/z}$). The **residue** is $a_{-1}$.
>
> Holomorphic functions have Taylor series; near an isolated singularity they have **Laurent series** $\sum_{n=-\infty}^\infty c_n(z - a)^n$. The singularity is **removable** (no negative powers), a **pole of order $m$** (lowest power $-m$), or **essential** (infinitely many negative powers, like $e^{1/z}$ at $0$). The **residue** is $c_{-1}$.
>
> > [!example] Laurent series of $\dfrac{1}{z(z - 1)}$ in $0 < |z| < 1$
> > $-\frac1z\cdot\frac{1}{1 - z} = -\frac1z - 1 - z - z^2 - \cdots$. Residue at $0$ is $-1$.


## 49.5 The residue theorem

> [!sec]- Read 49.5
> $\oint_\gamma f = 2\pi i\sum\operatorname{Res}$ over poles inside. For a simple pole $\operatorname{Res}_{z=a}f = \lim(z - a)f(z)$, or $\frac{p(a)}{q'(a)}$ for $f = \frac pq$. Real integrals: $\int_{-\infty}^\infty\frac{dx}{1 + x^2}$ via a semicircle gives $2\pi i\cdot\frac{1}{2i} = \pi$.
>
> > [!example] $\int_0^{2\pi}\frac{d\theta}{2 + \cos\theta}$
> > With $z = e^{i\theta}$ the integral becomes $\oint\frac{2\,dz}{i(z^2 + 4z + 1)}$; the pole inside is $-2 + \sqrt3$, giving $\frac{2\pi}{\sqrt3}$.
>
> $\oint_\gamma f\,dz = 2\pi i\sum\operatorname{Res}$ at the poles inside $\gamma$. At a simple pole $\operatorname{Res}_af = \lim_{z\to a}(z - a)f(z)$, or $\frac{p(a)}{q'(a)}$ for $f = \frac pq$.
>
> > [!example] $\displaystyle\int_{-\infty}^\infty\frac{dx}{(x^2 + 1)(x^2 + 4)}$
> > Close in the upper half-plane (the big arc contributes $0$). Poles at $i$ and $2i$. $\operatorname{Res}_i = \frac{1}{2i\cdot3} = \frac{1}{6i}$, $\operatorname{Res}_{2i} = \frac{1}{(-3)(4i)} = -\frac{1}{12i}$. Integral $2\pi i\left(\frac1{6i} - \frac{1}{12i}\right) = \frac{\pi}{6}$.
>
> > [!example] $\displaystyle\int_0^{2\pi}\frac{d\theta}{2 + \cos\theta}$
> > $z = e^{i\theta}$, $\cos\theta = \frac{z + z^{-1}}{2}$, $d\theta = \frac{dz}{iz}$: $\oint\frac{2\,dz}{i(z^2 + 4z + 1)}$. Roots $-2 \pm\sqrt3$; only $-2 + \sqrt3$ is inside. Residue $\frac{2}{i\cdot2\sqrt3}$, so the integral is $\frac{2\pi}{\sqrt3}$.


## 49.6 Big consequences

> [!sec]- Read 49.6
> **Liouville**: bounded entire functions are constant, which proves the **fundamental theorem of algebra**. **Maximum modulus**: $|f|$ has no interior maximum unless $f$ is constant.
>
> **Liouville**: a bounded entire function is constant, which gives a two-line proof of the **fundamental theorem of algebra** (if $p$ had no root, $\frac1p$ would be bounded and entire). **Maximum modulus**: $|f|$ has no interior maximum unless $f$ is constant. **Identity theorem**: if two holomorphic functions agree on a set with a limit point, they agree everywhere (so $\sin^2z + \cos^2z = 1$ holds for complex $z$ because it holds for real $z$).

## Key Terms

[[49 Definitions#Holomorphic|holomorphic]], [[49 Definitions#Cauchy–Riemann equations|cauchy–riemann equations]], [[49 Definitions#Harmonic function|harmonic function]], [[49 Definitions#Branch cut|branch cut]], [[49 Definitions#Laurent series|laurent series]], [[49 Definitions#Pole|pole]], [[49 Definitions#Residue|residue]], [[49 Definitions#Residue theorem|residue theorem]], [[49 Definitions#Entire function|entire function]]

## Summary

Holomorphic functions satisfy the Cauchy–Riemann equations; contour integrals, Cauchy's theorem, Laurent series and residues evaluate hard real integrals.

---
Worked problems are in [[49 Practice Questions]] and the chapter paper is [[49 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 49})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
