---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 36
page: "source"
tags: ["oc/ch36", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> **Source** [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Source Notes|◀ 35]] [[37 Source Notes|37 ▶]]

# 36 · Differential equations

> [!lede]
> The full notes for chapter 36, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 36 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and the CLP-2 integral calculus text, with worked examples and exam links.
>
> **Read alongside:** OpenStax *Calculus Volume 2*, sections 4.2 (direction fields and numerical methods) and 4.4 (the logistic equation); Boelkins, *Active Calculus*, sections 7.2–7.3

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 36})
```

## Contents
[[#36.1 First-order linear equations|36.1]] · [[#36.2 Second-order homogeneous|36.2]] · [[#36.3 Non-homogeneous|36.3]] · [[#36.4 Oscillations|36.4]] · [[#36.5 Coupled systems|36.5]] · [[#36.6 Slope fields and Euler's method (after OpenStax 4.2 and *Active Calculus* 7.3)|36.6]]

## 36.1 First-order linear equations

> [!sec]- Read 36.1
> $\frac{dy}{dx} + P(x)y = Q(x)$. Multiply by the **integrating factor** $e^{\int P\,dx}$; the left side becomes $\frac{d}{dx}\left(ye^{\int P\,dx}\right)$. Integrate both sides.
>
> > [!example] $\frac{dy}{dx} + \frac{2}{x}y = 1$
> > IF $= x^2$: $(x^2y)' = x^2 \Rightarrow x^2y = \frac{x^3}{3} + c \Rightarrow y = \frac x3 + \frac{c}{x^2}$.
>
> **Why the integrating factor works**: we want a function $\mu$ with $\frac{d}{dx}(\mu y) = \mu y' + \mu Py$. By the product rule this needs $\mu' = \mu P$, so $\mu = e^{\int P\,dx}$.
>
> > [!example] $x\dfrac{dy}{dx} + 2y = x^2$, $y(1) = 1$
> > Divide by $x$ first: $y' + \frac2xy = x$. IF $e^{2\ln x} = x^2$. $\frac{d}{dx}(x^2y) = x^3 \Rightarrow x^2y = \frac{x^4}4 + c$. $y(1) = 1$ gives $c = \frac34$: $y = \frac{x^2}4 + \frac{3}{4x^2}$.


## 36.2 Second-order homogeneous

> [!sec]- Read 36.2
> $a\ddot y + b\dot y + cy = 0$. Try $y = e^{mt}$: **auxiliary equation** $am^2 + bm + c = 0$.
> - Distinct real roots: $y = Ae^{m_1t} + Be^{m_2t}$.
> - Repeated root: $y = (A + Bt)e^{mt}$.
> - Complex roots $p \pm qi$: $y = e^{pt}(A\cos qt + B\sin qt)$.
>
> **Why $e^{mt}$**: differentiating an exponential gives a multiple of itself, so substituting $y = e^{mt}$ turns the differential equation into the auxiliary equation. For complex roots $p \pm qi$, $e^{(p \pm qi)t} = e^{pt}(\cos qt \pm i\sin qt)$, and real combinations give sines and cosines.
>
> > [!example] $\ddot y + 4\dot y + 13y = 0$, $y(0) = 2$, $\dot y(0) = 0$
> > $m^2 + 4m + 13 = 0$, $m = -2 \pm 3i$. $y = e^{-2t}(A\cos3t + B\sin3t)$. $y(0) = 2$: $A = 2$. $\dot y(0) = -2A + 3B = 0$: $B = \frac43$. So $y = e^{-2t}(2\cos3t + \frac43\sin3t)$.


## 36.3 Non-homogeneous

> [!sec]- Read 36.3
> General solution = **complementary function** (homogeneous solution) + **particular integral**. Try a PI of the same form as the right side: polynomial → polynomial; $e^{kt}$ → $\lambda e^{kt}$; $\sin$ or $\cos$ → $\lambda\cos + \mu\sin$. If the trial is part of the CF, multiply by $t$.
>
> If the trial PI already appears in the complementary function, multiply it by $t$ (and by $t^2$ if that also appears).
>
> > [!example] $\ddot y - 3\dot y + 2y = 4e^{t}$
> > CF: $m = 1, 2$, $y_c = Ae^t + Be^{2t}$. Since $e^t$ is in the CF, try $y_p = kte^t$: $\dot y_p = k(1 + t)e^t$, $\ddot y_p = k(2 + t)e^t$. Substituting: $k[(2 + t) - 3(1 + t) + 2t]e^t = -ke^t = 4e^t$, $k = -4$. General solution $y = Ae^t + Be^{2t} - 4te^t$.


## 36.4 Oscillations

> [!sec]- Read 36.4
> Simple harmonic motion $\ddot x = -\omega^2x$ gives $x = A\cos\omega t + B\sin\omega t$, period $\frac{2\pi}{\omega}$. Adding resistance $\ddot x + 2k\dot x + \omega^2x = 0$ gives **damping**: heavy ($k > \omega$, real roots), critical ($k = \omega$), light ($k < \omega$, decaying oscillations). A forcing term gives forced oscillations.
>
> Damped oscillation $\ddot x + 2k\dot x + \omega^2x = 0$: **light damping** ($k < \omega$) gives decaying oscillations; **critical damping** ($k = \omega$) returns fastest without oscillating; **heavy damping** ($k > \omega$) returns slowly without oscillating. A forcing term $F\cos\Omega t$ gives a steady oscillation at the forcing frequency; with no damping and $\Omega = \omega$ the amplitude grows without bound (**resonance**).
>
> > [!example] Simple harmonic motion
> > A particle moves with $\ddot x = -9x$, starting at $x = 4$ from rest. $x = 4\cos3t$: amplitude $4$, period $\frac{2\pi}3$, greatest speed $12$ (at the centre). Speed at $x$ satisfies $v^2 = \omega^2(a^2 - x^2) = 9(16 - x^2)$.


## 36.5 Coupled systems

> [!sec]- Read 36.5
> Two first-order linear equations $\dot x = ax + by$, $\dot y = cx + dy$: differentiate one and substitute to get a second-order equation in one variable (e.g. predator–prey linearisations).
>
> > [!example] A coupled linear system
> > $\dot x = x + 2y$, $\dot y = 3x$. Differentiate the first: $\ddot x = \dot x + 2\dot y = \dot x + 6x$, so $\ddot x - \dot x - 6x = 0$, $m = 3, -2$: $x = Ae^{3t} + Be^{-2t}$. Then $y = \frac12(\dot x - x) = Ae^{3t} - \frac32Be^{-2t}$. Initial conditions fix $A$ and $B$. (The same system can be solved with eigenvalues: see chapter 43.)


## 36.6 Slope fields and Euler's method (after OpenStax 4.2 and *Active Calculus* 7.3)

> [!sec]- Read 36.6
> A first-order equation $\frac{dy}{dx} = f(x, y)$ tells you the gradient of the solution at every point. Drawing a short line of that gradient at each grid point gives a **slope field**, and any solution curve follows the lines. This is how you see what solutions do before you can solve the equation.
>
> **Euler's method** turns the same idea into numbers: from $(x_n, y_n)$ step along the tangent,
> $$x_{n+1} = x_n + h, \qquad y_{n+1} = y_n + h\,f(x_n, y_n).$$
> Smaller $h$ gives a better answer, and halving $h$ roughly halves the error.
>
> > [!example] Two Euler steps
> > $\frac{dy}{dx} = x + y$, $y(0) = 1$, $h = 0.1$.
> > $y_1 = 1 + 0.1(0 + 1) = 1.1$, then $y_2 = 1.1 + 0.1(0.1 + 1.1) = 1.22$.
> > The exact solution is $y = 2e^x - x - 1$, so $y(0.2) = 1.2428\ldots$. Euler is too low, because the solution curve bends upwards away from each tangent line.

## Key Terms

[[36 Definitions#Differential equation|differential equation]], [[36 Definitions#Integrating factor|integrating factor]], [[36 Definitions#Auxiliary equation|auxiliary equation]], [[36 Definitions#Complementary function|complementary function]], [[36 Definitions#Particular integral|particular integral]], [[36 Definitions#Simple harmonic motion|simple harmonic motion]], [[36 Definitions#Critical damping|critical damping]]

## Summary

Solve first-order equations with integrating factors and second-order linear equations with the auxiliary equation; model oscillations and coupled systems.

---
Worked problems are in [[36 Practice Questions]] and the chapter paper is [[36 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 36})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 36, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
