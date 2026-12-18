---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 54
page: "simple"
tags: ["oc/ch54", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] **Simple** [[54 Derivations|Proofs]] [[54 Flashcards|Flashcards]] [[54 Practice Questions|Questions]] [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Simple Notes|◀ 53]] [[55 Simple Notes|55 ▶]]

# 54 · Fourier series and PDEs (simple)

> [!lede]
> Chapter 54 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 54, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 54})
```

> [!oneline] In one sentence
> Project onto sines and cosines to get Fourier coefficients, then separate variables in a PDE so each Fourier mode evolves independently.

## What this chapter is about
Fourier series write a periodic function as a sum of sines and cosines. They are the key to solving the classic partial differential equations of physics: heat flow, vibrating strings and steady-state temperatures.

## The ideas in plain words
### 54.1 Fourier series
On $[-\pi, \pi]$: $f(x) = \frac{a_0}{2} + \sum(a_n\cos nx + b_n\sin nx)$, with $a_n = \frac1\pi\int f\cos nx$ and $b_n = \frac1\pi\int f\sin nx$. Odd functions have only sine terms; even functions only cosine terms.

### 54.2 Convergence
For piecewise smooth $f$, the series converges to $f(x)$ where $f$ is continuous, and to the **average** of the left and right limits at a jump. Near jumps there is an overshoot of about $9\%$ (the Gibbs phenomenon). **Parseval's identity** links $\int f^2$ to $\sum(a_n^2 + b_n^2)$.

### 54.3 The heat equation
$u_t = ku_{xx}$. **Separation of variables**: try $u = X(x)T(t)$, which splits into two ODEs. The boundary conditions pick out $X_n = \sin\frac{n\pi x}{L}$, and the initial condition is matched with a Fourier series. High-frequency terms decay fastest, so heat smooths things out.

### 54.4 The wave equation
$u_{tt} = c^2u_{xx}$. Separation gives standing waves $\sin\frac{n\pi x}{L}\cos\frac{n\pi ct}{L}$; d'Alembert's solution $u = F(x - ct) + G(x + ct)$ shows two travelling waves.

### 54.5 Laplace's equation
$u_{xx} + u_{yy} = 0$ describes steady states. Solve on rectangles by separation, or on discs using polar coordinates.

## Worked example
> [!example] Fourier series of $f(x) = x$ on $(-\pi, \pi)$
> $f$ is odd, so $a_n = 0$. $b_n = \frac1\pi\int_{-\pi}^\pi x\sin nx\,dx = \frac{2(-1)^{n+1}}{n}$. So $x = 2\left(\sin x - \frac{\sin2x}{2} + \frac{\sin3x}{3} - \dots\right)$.
> Putting $x = \frac\pi2$ gives $\frac\pi4 = 1 - \frac13 + \frac15 - \dots$

## How exams test it
- Compute a Fourier series, then use it to sum a numerical series.
- Solve the heat or wave equation with given boundary and initial conditions.
- Explain the convergence at a discontinuity.

## Quick summary

### Fourier series (54.1–54.2)
- [[54 Definitions#Fourier coefficients|Coefficients]] by orthogonality; even ⇒ cosines, odd ⇒ sines.
- Jumps converge to the midpoint; [[54 Definitions#Gibbs phenomenon|Gibbs]] overshoot.

### PDEs (54.3–54.5)
- [[54 Definitions#Separation of variables|Separation of variables]] → eigenvalue problem.
- Heat: modes decay like $e^{-kn^2t}$. Wave: modes oscillate. Laplace: sin × sinh.

### Common mistakes
- Forgetting $\frac{a_0}{2}$.
- Using cosine modes with zero Dirichlet boundary conditions.

### Links to related chapters
- [[50 Simple Notes|50 · Inner product spaces]]: orthogonality behind Fourier.
- [[48 Simple Notes|48 · Vector calculus]]: the Laplacian.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 54})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 54, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
