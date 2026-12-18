---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "source"
tags: ["oc/ch44", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> **Source** [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Source Notes|◀ 43]] [[45 Source Notes|45 ▶]]

# 44 · Ordinary differential equations

> [!lede]
> The full notes for chapter 44, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 44 · Source Notes
> Written for this site from standard first-year differential equations courses and the CLP-2 text, with worked examples and exam links.
>
> **Read alongside:** OpenStax *Calculus Volume 2*, section 4.4 (the logistic equation)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 44})
```

## Contents
[[#44.1 Classification and existence|44.1]] · [[#44.2 First-order techniques|44.2]] · [[#44.3 Variation of parameters and Wronskian|44.3]] · [[#44.4 Linear systems|44.4]] · [[#44.5 Phase plane and stability|44.5]] · [[#44.6 The logistic equation (after OpenStax 4.4)|44.6]]

## 44.1 Classification and existence

> [!sec]- Read 44.1
> An ODE's **order** is its highest derivative; it is **linear** if $y$ and its derivatives appear linearly. **Picard's theorem**: if $f$ and $\frac{\partial f}{\partial y}$ are continuous near $(x_0, y_0)$, $y' = f(x, y)$ with $y(x_0) = y_0$ has a unique local solution.
>
> Order = highest derivative; **linear** if $y$ and its derivatives appear only to the first power with coefficients depending on $x$ alone. **Picard–Lindelöf**: if $f$ and $\frac{\partial f}{\partial y}$ are continuous near $(x_0, y_0)$, then $y' = f(x, y)$, $y(x_0) = y_0$ has a unique local solution. Without the hypothesis uniqueness can fail: $y' = 3y^{2/3}$, $y(0) = 0$ has solutions $y = 0$ and $y = x^3$.


## 44.2 First-order techniques

> [!sec]- Read 44.2
> Separable and integrating-factor methods as before. **Exact** equations $M\,dx + N\,dy = 0$ with $M_y = N_x$ have a potential $F$ with $F_x = M$, $F_y = N$; solution $F = c$. **Bernoulli** $y' + Py = Qy^n$: substitute $v = y^{1-n}$ to get a linear equation. **Homogeneous** $y' = f(\frac yx)$: substitute $y = vx$.
>
> Beyond separable and linear equations: **exact equations** $M\,dx + N\,dy = 0$ with $M_y = N_x$ have a potential $\phi$ with $\phi_x = M$, $\phi_y = N$, and the solution is $\phi = c$. **Homogeneous** equations $y' = F(\frac yx)$ become separable with $y = vx$. **Bernoulli** equations $y' + Py = Qy^n$ become linear with $z = y^{1-n}$.
>
> > [!example] $y' = \dfrac{x^2 + y^2}{xy}$
> > $y = vx$: $v + xv' = \frac{1 + v^2}{v} = \frac1v + v$, so $xv' = \frac1v$, $v\,dv = \frac{dx}{x}$, $\frac{v^2}2 = \ln|x| + c$. So $y^2 = 2x^2(\ln|x| + c)$.
>
> > [!example] Exact: $(2xy + 3)\,dx + (x^2 - 1)\,dy = 0$
> > $M_y = 2x = N_x$ ✓. $\phi = x^2y + 3x + g(y)$ with $\phi_y = x^2 + g'(y) = x^2 - 1$, so $g = -y$. Solution $x^2y + 3x - y = c$.


## 44.3 Variation of parameters and Wronskian

> [!sec]- Read 44.3
> For $y'' + p y' + q y = g$ with independent solutions $y_1, y_2$ of the homogeneous equation, the **Wronskian** $W = y_1y_2' - y_1'y_2 \ne 0$ and a particular solution is $y_p = -y_1\int\frac{y_2g}{W} + y_2\int\frac{y_1g}{W}$. Euler–Cauchy equations $x^2y'' + axy' + by = 0$: try $y = x^m$.
>
> **Variation of parameters**: for $y'' + p y' + q y = r$ with independent homogeneous solutions $y_1, y_2$ and Wronskian $W = y_1y_2' - y_2y_1'$, a particular solution is $y_p = -y_1\int\frac{y_2r}{W}dx + y_2\int\frac{y_1r}{W}dx$. It works when the "guess the form" method doesn't.
>
> > [!example] $y'' + y = \sec x$
> > $y_1 = \cos x$, $y_2 = \sin x$, $W = 1$. $y_p = -\cos x\int\sin x\sec x\,dx + \sin x\int\cos x\sec x\,dx = \cos x\ln|\cos x| + x\sin x$.


## 44.4 Linear systems

> [!sec]- Read 44.4
> $\dot{\mathbf x} = A\mathbf x$. If $A$ has eigenpairs $(\lambda_i, \mathbf v_i)$ then $\mathbf x = \sum c_ie^{\lambda_it}\mathbf v_i$. Complex eigenvalues give spirals; repeated eigenvalues may need generalised eigenvectors.
>
> > [!example] $\dot x = x + y$, $\dot y = 4x + y$
> > $\lambda = 3$ with $(1, 2)$, $\lambda = -1$ with $(1, -2)$: $\mathbf x = c_1e^{3t}(1, 2) + c_2e^{-t}(1, -2)$. Saddle.
>
> $\dot{\mathbf x} = A\mathbf x$ has solution $\mathbf x = e^{At}\mathbf x_0$. When $A$ is diagonalisable with eigenpairs $(\lambda_i, \mathbf v_i)$: $\mathbf x = \sum c_ie^{\lambda_it}\mathbf v_i$.
>
> > [!example] $\dot x = 4x + y$, $\dot y = 2x + 3y$
> > The matrix of 43.1: $\mathbf x = c_1e^{5t}\begin{pmatrix}1\\1\end{pmatrix} + c_2e^{2t}\begin{pmatrix}1\\-2\end{pmatrix}$. Both eigenvalues are positive, so the origin is an unstable node.


## 44.5 Phase plane and stability

> [!sec]- Read 44.5
> Equilibria of $\dot{\mathbf x} = \mathbf f(\mathbf x)$ satisfy $\mathbf f = \mathbf 0$. Linearise using the **Jacobian**. Classification by eigenvalues: both negative real – stable node; both positive – unstable node; opposite signs – saddle; complex with negative real part – stable spiral; purely imaginary – centre (for the linear system).
>
> For a 2D linear system the eigenvalues classify the fixed point: real same sign → node (stable if negative); real opposite signs → saddle; complex with real part non-zero → spiral; purely imaginary → centre. In terms of trace $\tau$ and determinant $\Delta$: saddle if $\Delta < 0$; stable if $\Delta > 0$ and $\tau < 0$; spiral if $\tau^2 < 4\Delta$. For a nonlinear system, linearise with the **Jacobian** at each fixed point.
>
> > [!example] Damped pendulum $\ddot\theta + 0.5\dot\theta + \sin\theta = 0$
> > As a system $\dot\theta = \omega$, $\dot\omega = -\sin\theta - 0.5\omega$. Fixed points $(k\pi, 0)$. At $(0, 0)$ the Jacobian $\begin{pmatrix}0 & 1\\-1 & -0.5\end{pmatrix}$ has $\tau = -0.5$, $\Delta = 1$, $\tau^2 < 4\Delta$: a stable spiral (the pendulum swings and settles). At $(\pi, 0)$: $\begin{pmatrix}0 & 1\\1 & -0.5\end{pmatrix}$, $\Delta = -1$: a saddle (balanced upside down, unstable). Try it in the Graph Lab phase-portrait tab.


## 44.6 The logistic equation (after OpenStax 4.4)

> [!sec]- Read 44.6
> Exponential growth $P' = kP$ ignores crowding. The **logistic** model adds a carrying capacity $K$:
> $$\frac{dP}{dt} = kP\left(1 - \frac{P}{K}\right).$$
> The equilibria are $P = 0$ (unstable) and $P = K$ (stable). Separating variables and using partial fractions gives
> $$P(t) = \frac{K}{1 + A e^{-kt}}, \qquad A = \frac{K - P_0}{P_0}.$$
> Growth is fastest when $P = \frac{K}{2}$, the point of inflection of the S-shaped curve.
>
> > [!example] When does the population reach half capacity?
> > $k = 0.5$, $K = 1000$, $P(0) = 100$, so $A = 9$ and $P = \dfrac{1000}{1 + 9e^{-0.5t}}$.
> > $P = 500$ when $9e^{-0.5t} = 1$, so $t = 2\ln 9 \approx 4.39$.

## Key Terms

[[44 Definitions#Order of an ODE|order of an ode]], [[44 Definitions#Linear ODE|linear ode]], [[44 Definitions#Exact equation|exact equation]], [[44 Definitions#Bernoulli equation|bernoulli equation]], [[44 Definitions#Wronskian|wronskian]], [[44 Definitions#Equilibrium point|equilibrium point]], [[44 Definitions#Saddle point|saddle point]], [[44 Definitions#Jacobian matrix|jacobian matrix]]

## Summary

Classify ODEs, solve exact and Bernoulli equations, use variation of parameters, solve linear systems with eigenvalues, and analyse phase planes.

---
Worked problems are in [[44 Practice Questions]] and the chapter paper is [[44 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
