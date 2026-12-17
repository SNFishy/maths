---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 44
page: "source"
tags: ["oc/ch44", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> **Source** [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Source Notes|◀ 43]] [[45 Source Notes|45 ▶]]

# 44 · Ordinary differential equations

> [!lede]
> The full notes for chapter 44, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 44 · Source Notes
> Written for this site from standard first-year differential equations courses and the CLP-2 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 44})
```

## Contents
[[#44.1 Classification and existence|44.1]] · [[#44.2 First-order techniques|44.2]] · [[#44.3 Variation of parameters and Wronskian|44.3]] · [[#44.4 Linear systems|44.4]] · [[#44.5 Phase plane and stability|44.5]]

## 44.1 Classification and existence

> [!sec]- Read 44.1
> An ODE's **order** is its highest derivative; it is **linear** if $y$ and its derivatives appear linearly. **Picard's theorem**: if $f$ and $\frac{\partial f}{\partial y}$ are continuous near $(x_0, y_0)$, $y' = f(x, y)$ with $y(x_0) = y_0$ has a unique local solution.


## 44.2 First-order techniques

> [!sec]- Read 44.2
> Separable and integrating-factor methods as before. **Exact** equations $M\,dx + N\,dy = 0$ with $M_y = N_x$ have a potential $F$ with $F_x = M$, $F_y = N$; solution $F = c$. **Bernoulli** $y' + Py = Qy^n$: substitute $v = y^{1-n}$ to get a linear equation. **Homogeneous** $y' = f(\frac yx)$: substitute $y = vx$.


## 44.3 Variation of parameters and Wronskian

> [!sec]- Read 44.3
> For $y'' + p y' + q y = g$ with independent solutions $y_1, y_2$ of the homogeneous equation, the **Wronskian** $W = y_1y_2' - y_1'y_2 \ne 0$ and a particular solution is $y_p = -y_1\int\frac{y_2g}{W} + y_2\int\frac{y_1g}{W}$. Euler–Cauchy equations $x^2y'' + axy' + by = 0$: try $y = x^m$.


## 44.4 Linear systems

> [!sec]- Read 44.4
> $\dot{\mathbf x} = A\mathbf x$. If $A$ has eigenpairs $(\lambda_i, \mathbf v_i)$ then $\mathbf x = \sum c_ie^{\lambda_it}\mathbf v_i$. Complex eigenvalues give spirals; repeated eigenvalues may need generalised eigenvectors.
>
> > [!example] $\dot x = x + y$, $\dot y = 4x + y$
> > $\lambda = 3$ with $(1, 2)$, $\lambda = -1$ with $(1, -2)$: $\mathbf x = c_1e^{3t}(1, 2) + c_2e^{-t}(1, -2)$. Saddle.


## 44.5 Phase plane and stability

> [!sec]- Read 44.5
> Equilibria of $\dot{\mathbf x} = \mathbf f(\mathbf x)$ satisfy $\mathbf f = \mathbf 0$. Linearise using the **Jacobian**. Classification by eigenvalues: both negative real – stable node; both positive – unstable node; opposite signs – saddle; complex with negative real part – stable spiral; purely imaginary – centre (for the linear system).

## Key Terms

[[44 Definitions#Order of an ODE|order of an ode]], [[44 Definitions#Linear ODE|linear ode]], [[44 Definitions#Exact equation|exact equation]], [[44 Definitions#Bernoulli equation|bernoulli equation]], [[44 Definitions#Wronskian|wronskian]], [[44 Definitions#Equilibrium point|equilibrium point]], [[44 Definitions#Saddle point|saddle point]], [[44 Definitions#Jacobian matrix|jacobian matrix]]

## Summary

Classify ODEs, solve exact and Bernoulli equations, use variation of parameters, solve linear systems with eigenvalues, and analyse phase planes.

---
Worked problems are in [[44 Practice Questions]] and the chapter paper is [[44 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 44})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 44, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
