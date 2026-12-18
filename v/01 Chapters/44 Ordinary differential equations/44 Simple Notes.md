---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "simple"
tags: ["oc/ch44", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] **Simple** [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Simple Notes|◀ 43]] [[45 Simple Notes|45 ▶]]

# 44 · Ordinary differential equations (simple)

> [!lede]
> Chapter 44 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 44})
```

> [!oneline] In one sentence
> Match the equation to a method (separable, linear, exact, Bernoulli, constant-coefficient), and for systems read solutions and stability off the eigenvalues.

## What this chapter is about
This chapter builds a general theory of ordinary differential equations: when solutions exist, more solving techniques, systems of equations solved with eigenvalues, and qualitative methods that show how solutions behave without solving.

## The ideas in plain words
### 44.1 Classification and existence
Classify by **order** (highest derivative) and whether it is **linear**. The Picard–Lindelöf theorem says that if $f$ is nice (Lipschitz) then $y' = f(x, y)$, $y(x_0) = y_0$ has exactly one solution near $x_0$.

### 44.2 First-order techniques
Separable, integrating factor, exact equations (where $M\,dx + N\,dy$ is the differential of some function), and substitutions such as $y = vx$ for homogeneous equations or Bernoulli's substitution.

### 44.3 Variation of parameters and Wronskian
For linear equations where guessing a particular integral fails, **variation of parameters** builds one from the complementary solutions. The **Wronskian** $W = y_1y_2' - y_2y_1'$ is non-zero exactly when two solutions are independent.

### 44.4 Linear systems
$\mathbf x' = A\mathbf x$ is solved with the eigenvalues and eigenvectors of $A$: $\mathbf x = c_1e^{\lambda_1t}\mathbf v_1 + c_2e^{\lambda_2t}\mathbf v_2$.

### 44.5 Phase plane and stability
Plot $(x, y)$ trajectories. The eigenvalues decide the picture at an equilibrium: both negative gives a stable node, opposite signs a saddle, complex with negative real part a stable spiral, purely imaginary a centre.

## Worked example
> [!example] Classify the equilibrium of $x' = -x + y$, $y' = -2y$
> $A = \begin{pmatrix}-1 & 1\\ 0 & -2\end{pmatrix}$ has eigenvalues $-1$ and $-2$, both negative: a stable node. All trajectories approach the origin.

> [!example] Solve the exact equation $(2xy + 1)\,dx + x^2\,dy = 0$
> $\frac{\partial}{\partial y}(2xy + 1) = 2x = \frac{\partial}{\partial x}(x^2)$, so it is exact, with $F = x^2y + x$. Solution: $x^2y + x = c$.

## How exams test it
- Check exactness or find an integrating factor.
- Solve a $2 \times 2$ system with eigenvectors, then sketch the phase portrait.
- Classify equilibria of a nonlinear system by linearising (the Jacobian).

## Quick summary

### First order (44.1–44.2)
- [[44 Definitions#Exact equation|Exact]] if $M_y = N_x$; [[44 Definitions#Bernoulli equation|Bernoulli]] via $v = y^{1-n}$.

### Second order (44.3)
- [[44 Definitions#Wronskian|Wronskian]] tests independence; variation of parameters for any RHS.

### Systems (44.4–44.5)
- $\mathbf x = \sum c_ie^{\lambda_it}\mathbf v_i$.
- Eigenvalue signs give node, saddle, spiral, centre.

### Common mistakes
- Forgetting to check exactness.
- Misreading a saddle as stable.

### Links to related chapters
- [[36 Simple Notes|36 · Differential equations]]: A-level methods.
- [[54 Simple Notes|54 · Fourier series and PDEs]]: partial differential equations.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
