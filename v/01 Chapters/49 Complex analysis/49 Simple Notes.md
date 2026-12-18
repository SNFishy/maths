---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 49
page: "simple"
tags: ["oc/ch49", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> [[49 Source Notes|Source]] **Simple** [[49 Derivations|Proofs]] [[49 Flashcards|Flashcards]] [[49 Practice Questions|Questions]] [[49 Exam Paper|Paper]] [[49 Definitions|Defs]] [[49 Equations|Eqns]] [[48 Simple Notes|◀ 48]] [[50 Simple Notes|50 ▶]]

# 49 · Complex analysis (simple)

> [!lede]
> Chapter 49 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 49})
```

> [!oneline] In one sentence
> Complex differentiability is very strong: it gives Cauchy–Riemann, Cauchy's theorem and residues, which turn contour integrals into sums of residues.

## What this chapter is about
Complex analysis is calculus with complex numbers. Functions that are complex-differentiable turn out to be extraordinarily well-behaved, and contour integration gives a powerful way to evaluate real integrals that are otherwise very hard.

## The ideas in plain words
### 49.1 Holomorphic functions
$f(z) = u + iv$ is **holomorphic** if it has a complex derivative. This forces the **Cauchy–Riemann equations** $u_x = v_y$, $u_y = -v_x$. Polynomials, $e^z$, $\sin z$ are holomorphic; $\bar z$ and $|z|$ are not.

### 49.2 Elementary functions
$e^z = e^x(\cos y + i\sin y)$ is periodic with period $2\pi i$. $\log z = \ln|z| + i\arg z$ has many values, so you choose a **branch** by restricting the argument. Powers $z^a$ are defined through the log.

### 49.3 Contour integrals and Cauchy's theorem
$\int_\gamma f(z)\,dz$ is found by parametrising the path. **Cauchy's theorem**: if $f$ is holomorphic inside and on a closed contour, the integral is $0$. The key example: $\oint_{|z|=1}\frac{dz}{z} = 2\pi i$, not $0$, because $\frac1z$ blows up inside.

### 49.4 Series and singularities
Holomorphic functions have Taylor series. Near a singularity use a **Laurent series**, with negative powers. Singularities are removable, poles (finitely many negative powers) or essential (infinitely many).

### 49.5 The residue theorem
The **residue** at a pole is the coefficient of $\frac{1}{z - a}$. $\oint f\,dz = 2\pi i \times$ (sum of residues inside). At a simple pole, $\text{Res} = \lim_{z\to a}(z - a)f(z)$.

### 49.6 Big consequences
Cauchy's integral formula, Liouville's theorem (a bounded entire function is constant) and from it the Fundamental Theorem of Algebra; the maximum modulus principle.

## Worked example
> [!example] Evaluate $\displaystyle\int_{-\infty}^\infty\frac{dx}{1 + x^2}$ by residues
> Close the contour with a large semicircle in the upper half-plane. The only pole inside is $z = i$, with residue $\frac{1}{2i}$. The integral is $2\pi i \cdot \frac{1}{2i} = \pi$ (the semicircle contributes $0$ in the limit).

> [!example] Is $f(z) = z^2$ holomorphic?
> $u = x^2 - y^2$, $v = 2xy$. $u_x = 2x = v_y$ and $u_y = -2y = -v_x$. Yes.

## How exams test it
- Check Cauchy–Riemann, or find $v$ given $u$ (harmonic conjugates).
- Find Laurent series and classify singularities.
- Real integrals via residues and a carefully chosen contour.

## Quick summary

### Differentiability (49.1–49.2)
- [[49 Definitions#Cauchy–Riemann equations|Cauchy–Riemann]]: $u_x = v_y$, $u_y = -v_x$.
- $\log$ needs a [[49 Definitions#Branch cut|branch]].

### Integration (49.3, 49.5)
- $\oint\frac{dz}{z} = 2\pi i$; Cauchy: holomorphic ⇒ zero.
- [[49 Definitions#Residue theorem|Residue theorem]] for real integrals.

### Singularities (49.4, 49.6)
- [[49 Definitions#Laurent series|Laurent series]]; removable, pole, essential.
- Liouville ⇒ fundamental theorem of algebra.

### Common mistakes
- Including poles outside the contour.
- Wrong residue formula for higher-order poles.

### Links to related chapters
- [[28 Simple Notes|28 · Complex numbers]]: arithmetic and geometry.
- [[48 Simple Notes|48 · Vector calculus]]: Green's theorem behind Cauchy's.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 49})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 49, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
