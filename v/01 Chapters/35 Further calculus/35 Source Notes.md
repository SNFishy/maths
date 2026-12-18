---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 35
page: "source"
tags: ["oc/ch35", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> **Source** [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Source Notes|◀ 34]] [[36 Source Notes|36 ▶]]

# 35 · Further calculus

> [!lede]
> The full notes for chapter 35, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 35 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and the CLP-2 integral calculus text, with worked examples and exam links.
>
> **Read alongside:** CLP-2, sections 1.8–1.10 and 2.1–2.3 (trigonometric integrals and substitutions, partial fractions, areas, volumes, averages); M103 notes (Edelstein-Keshet), the chapters on volumes and arc length.; OpenStax *Calculus Volume 2*, section 3.7 (improper integrals)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 35})
```

## Contents
[[#35.1 Inverse trig integrals|35.1]] · [[#35.2 Partial fractions with quadratic factors|35.2]] · [[#35.3 Volumes and mean value|35.3]] · [[#35.4 Arc length and surface area|35.4]] · [[#35.5 Reduction formulae|35.5]] · [[#35.6 Improper integrals (after OpenStax 3.7)|35.6]]

## 35.1 Inverse trig integrals

> [!sec]- Read 35.1
> $\frac{d}{dx}\arcsin x = \frac{1}{\sqrt{1 - x^2}}$, $\frac{d}{dx}\arctan x = \frac{1}{1 + x^2}$. So $\int\frac{dx}{\sqrt{a^2 - x^2}} = \arcsin\frac xa + c$ and $\int\frac{dx}{a^2 + x^2} = \frac1a\arctan\frac xa + c$. Complete the square first for quadratics like $x^2 + 4x + 13 = (x + 2)^2 + 9$.
>
> > [!example] $\displaystyle\int\frac{dx}{9 + 4x^2}$ and $\int\frac{dx}{\sqrt{5 - 4x - x^2}}$
> > $\frac14\int\frac{dx}{\frac94 + x^2} = \frac14\cdot\frac23\arctan\frac{2x}3 = \frac16\arctan\frac{2x}{3} + c$.
> > $5 - 4x - x^2 = 9 - (x + 2)^2$, so the second is $\arcsin\frac{x + 2}{3} + c$.
>
> Which family? $\sqrt{a^2 - x^2}$ → arcsin (or $x = a\sin\theta$); $a^2 + x^2$ → arctan; $\sqrt{x^2 + a^2}$ → arsinh; $\sqrt{x^2 - a^2}$ → arcosh.


## 35.2 Partial fractions with quadratic factors

> [!sec]- Read 35.2
> $\frac{px^2 + qx + r}{(x - a)(x^2 + b^2)} = \frac{A}{x - a} + \frac{Bx + C}{x^2 + b^2}$. The quadratic part integrates to a log plus an arctan.
>
> > [!example] $\displaystyle\int\frac{4x^2 + 3}{(x - 1)(x^2 + 1)}\,dx$
> > $\frac{A}{x - 1} + \frac{Bx + C}{x^2 + 1}$. $x = 1$: $7 = 2A$, $A = \frac72$. Compare $x^2$: $4 = A + B$, $B = \frac12$. Constant: $3 = A - C$, $C = \frac12$. Integral: $\frac72\ln|x - 1| + \frac14\ln(x^2 + 1) + \frac{1}{2}\arctan x + c$.


## 35.3 Volumes and mean value

> [!sec]- Read 35.3
> About the $x$-axis $V = \pi\int y^2dx$; about the $y$-axis $V = \pi\int x^2dy$; for parametric curves $V = \pi\int y^2\frac{dx}{dt}dt$. The **mean value** of $f$ on $[a, b]$ is $\frac{1}{b - a}\int_a^bf(x)\,dx$.
>
> > [!example] Mean of $\sin x$ on $[0, \pi]$
> > $\frac1\pi\int_0^\pi\sin x\,dx = \frac2\pi$.
>
> The **mean value** of $f$ on $[a, b]$ is $\frac{1}{b - a}\int_a^bf(x)\,dx$: the height of the rectangle with the same area.
>
> > [!example] Mean value of $\sin^2x$ over $[0, \pi]$
> > $\frac1\pi\int_0^\pi\frac12(1 - \cos2x)dx = \frac12$. (This is why the RMS value of an AC voltage $V_0\sin\omega t$ is $\frac{V_0}{\sqrt2}$.)
>
> > [!example] Volume about the $y$-axis
> > The region between $y = x^2$, the $y$-axis and $y = 4$ is rotated about the $y$-axis: $V = \pi\int_0^4x^2\,dy = \pi\int_0^4y\,dy = 8\pi$.


## 35.4 Arc length and surface area

> [!sec]- Read 35.4
> Arc length $s = \int_a^b\sqrt{1 + \left(\frac{dy}{dx}\right)^2}dx$, or $\int\sqrt{\dot x^2 + \dot y^2}\,dt$ parametrically. Surface area of revolution about the $x$-axis: $S = 2\pi\int y\,ds$.
>
> **Why the arc length formula**: a short piece of curve is nearly straight, with length $\sqrt{\delta x^2 + \delta y^2} = \sqrt{1 + (\frac{\delta y}{\delta x})^2}\,\delta x$.
>
> > [!example] Length of $y = \cosh x$ from $0$ to $\ln 2$
> > $\sqrt{1 + \sinh^2x} = \cosh x$, so $s = \sinh(\ln 2) = \frac{2 - \frac12}{2} = \frac34$.
>
> > [!example] Surface area of a sphere
> > Rotate $x = r\cos t$, $y = r\sin t$, $0 \le t \le \pi$, about the $x$-axis: $S = 2\pi\int y\sqrt{\dot x^2 + \dot y^2}\,dt = 2\pi\int_0^\pi r\sin t\cdot r\,dt = 4\pi r^2$.


## 35.5 Reduction formulae

> [!sec]- Read 35.5
> For integrals like $I_n = \int_0^{\pi/2}\sin^nx\,dx$, integration by parts gives $I_n = \frac{n - 1}{n}I_{n-2}$, letting you compute $I_n$ from $I_0$ or $I_1$.
>
> > [!example] Derive a reduction formula for $I_n = \int_0^1 x^ne^x\,dx$
> > Parts with $u = x^n$: $I_n = [x^ne^x]_0^1 - n\int_0^1x^{n-1}e^xdx = e - nI_{n-1}$. With $I_0 = e - 1$: $I_1 = 1$, $I_2 = e - 2$, $I_3 = 6 - 2e$.


## 35.6 Improper integrals (after OpenStax 3.7)

> [!sec]- Read 35.6
> An integral is **improper** when the interval is infinite or the integrand blows up inside it. OpenStax's rule is to replace the bad point with a letter and take a limit:
> $$\int_1^\infty f(x)\,dx = \lim_{t \to \infty} \int_1^t f(x)\,dx, \qquad \int_0^1 f(x)\,dx = \lim_{t \to 0^+} \int_t^1 f(x)\,dx.$$
> If the limit exists the integral **converges**; otherwise it **diverges**. The family to memorise is $\int_1^\infty \frac{1}{x^p}\,dx$, which converges exactly when $p > 1$.
>
> > [!example] Three quick cases
> > $\int_1^\infty \frac{1}{x^2}\,dx = \lim_{t\to\infty}\left[-\frac1x\right]_1^t = \lim_{t\to\infty}\left(1 - \frac1t\right) = 1$.
> > $\int_1^\infty \frac{1}{x}\,dx = \lim_{t\to\infty} \ln t$, which is infinite, so it diverges.
> > $\int_0^1 \frac{1}{\sqrt{x}}\,dx = \lim_{t\to 0^+}\left[2\sqrt{x}\right]_t^1 = 2$, even though the integrand is unbounded.

## Key Terms

[[35 Definitions#Mean value of a function|mean value of a function]], [[35 Definitions#Arc length|arc length]], [[35 Definitions#Surface of revolution|surface of revolution]], [[35 Definitions#Reduction formula|reduction formula]], [[35 Definitions#Completing the square|completing the square]]

## Summary

Integrate with inverse trig and hyperbolic results, find volumes about either axis, mean values, arc lengths and surface areas.

---
Worked problems are in [[35 Practice Questions]] and the chapter paper is [[35 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 35})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 35, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
