---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 18
page: "source"
tags: ["oc/ch18", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> **Source** [[18 Simple Notes|Simple]] [[18 Derivations|Proofs]] [[18 Flashcards|Flashcards]] [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Source Notes|◀ 17]] [[19 Source Notes|19 ▶]]

# 18 · Further integration

> [!lede]
> The full notes for chapter 18, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 18 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.
>
> **Read alongside:** CLP-2, chapter 1 (1.4 substitution, 1.7 integration by parts, 1.8 trigonometric integrals, 1.10 partial fractions) and chapter 2 (2.2 volumes, 2.4 separable equations); M103 notes (Edelstein-Keshet), the chapters on techniques of integration.; *Active Calculus*, sections 5.3–5.5 and 6.1–6.2; OpenStax *Calculus Volume 2*, sections 2.1–2.3 and 3.1–3.4

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 18})
```

## Contents
[[#18.1 Standard integrals|18.1]] · [[#18.2 Using identities|18.2]] · [[#18.3 Integration by substitution|18.3]] · [[#18.4 Integration by parts|18.4]] · [[#18.5 Partial fractions|18.5]] · [[#18.6 Volumes and differential equations|18.6]] · [[#18.7 Which technique? (after *Active Calculus* 5.5)|18.7]]

## 18.1 Standard integrals

> [!sec]- Read 18.1
> $\int e^{kx}dx = \frac1ke^{kx} + c$, $\int\frac1x dx = \ln|x| + c$, $\int\cos kx\,dx = \frac1k\sin kx + c$, $\int\sin kx\,dx = -\frac1k\cos kx + c$, $\int\sec^2kx\,dx = \frac1k\tan kx + c$. Reverse chain rule: $\int\frac{f'(x)}{f(x)}dx = \ln|f(x)| + c$ and $\int f'(x)(f(x))^n dx = \frac{(f(x))^{n+1}}{n+1} + c$.
>
> Reverse chain rule: if the integrand is (a function of a linear expression), $\int f(ax + b)\,dx = \frac1aF(ax + b) + c$. If the top is (a multiple of) the derivative of the bottom, $\int\frac{f'(x)}{f(x)}dx = \ln|f(x)| + c$; and $\int f'(x)[f(x)]^n\,dx = \frac{[f(x)]^{n+1}}{n + 1} + c$.
>
> > [!example] Recognise the patterns
> > $\int\tan x\,dx = \int\frac{\sin x}{\cos x}dx = -\ln|\cos x| + c = \ln|\sec x| + c$.
> > $\int\frac{3x^2}{x^3 + 5}dx = \ln|x^3 + 5| + c$. $\int x(x^2 - 1)^4dx = \frac{1}{10}(x^2 - 1)^5 + c$.
>
> The $|\,|$ in $\ln|x|$ matters: for $x < 0$, $\frac{d}{dx}\ln(-x) = \frac1x$ as well.


## 18.2 Using identities

> [!sec]- Read 18.2
> Use $\cos^2x = \frac12(1 + \cos2x)$ and $\sin^2x = \frac12(1 - \cos2x)$ to integrate squares; $\tan^2x = \sec^2x - 1$.
>
> > [!example] $\displaystyle\int_0^{\pi/4}\sin^2x\,dx$ and $\int\sin^3x\,dx$
> > $\int_0^{\pi/4}\frac12(1 - \cos2x)\,dx = \frac12\left[x - \frac12\sin2x\right]_0^{\pi/4} = \frac\pi8 - \frac14$.
> > Odd powers: keep one factor back. $\sin^3x = \sin x(1 - \cos^2x)$, so $\int\sin^3x\,dx = -\cos x + \frac13\cos^3x + c$ (reverse chain rule on $\cos^2x\sin x$).
>
> Products like $\sin 3x\cos x$ become sums with $\sin A\cos B = \frac12[\sin(A + B) + \sin(A - B)]$.


## 18.3 Integration by substitution

> [!sec]- Read 18.3
> Choose $u = g(x)$, replace $dx$ using $\frac{du}{dx}$, change the limits, integrate in $u$.
>
> > [!example] $\int_0^1 x(x^2 + 1)^3dx$
> > $u = x^2 + 1$, $du = 2x\,dx$, limits 1 to 2: $\frac12\int_1^2u^3du = \frac18[u^4]_1^2 = \frac{15}8$.
>
> How to choose $u$: try the "inside" of a bracket or root, or the thing whose derivative also appears. Always express **everything** (including $dx$ and the limits) in terms of $u$ before integrating.
>
> > [!example] $\displaystyle\int_1^5\frac{x}{\sqrt{2x - 1}}\,dx$
> > $u = 2x - 1$, $x = \frac{u + 1}2$, $dx = \frac12du$; limits $1$ to $9$. $\int_1^9\frac{(u + 1)/2}{\sqrt u}\cdot\frac12du = \frac14\int_1^9(u^{1/2} + u^{-1/2})du = \frac14\left[\frac23u^{3/2} + 2u^{1/2}\right]_1^9 = \frac14\left(24 - \frac83\right) = \frac{16}{3}$.
>
> > [!example] A trigonometric substitution
> > $\int_0^1\sqrt{1 - x^2}\,dx$ with $x = \sin\theta$: $\int_0^{\pi/2}\cos^2\theta\,d\theta = \frac\pi4$, the area of a quarter of the unit circle, as it should be.


## 18.4 Integration by parts

> [!sec]- Read 18.4
> $\int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx$. Choose $u$ to be what gets simpler when differentiated (LATE: logs, algebra, trig, exponentials). For $\int\ln x\,dx$ take $u = \ln x$, $\frac{dv}{dx} = 1$.
>
> **Where it comes from**: integrate the product rule $(uv)' = u'v + uv'$. The aim is that $\int v u'\,dx$ is easier than the original.
>
> > [!example] $\displaystyle\int x^2e^{x}\,dx$ (parts twice)
> > $u = x^2$: $x^2e^x - \int2xe^x\,dx$. Again with $u = 2x$: $\int 2xe^x\,dx = 2xe^x - 2e^x$. Answer $e^x(x^2 - 2x + 2) + c$.
>
> > [!example] $\displaystyle\int e^x\sin x\,dx$ (the integral comes back)
> > Parts twice gives $I = e^x\sin x - e^x\cos x - I$, so $I = \frac12e^x(\sin x - \cos x) + c$.


## 18.5 Partial fractions

> [!sec]- Read 18.5
> Split $\frac{px + q}{(x - a)(x - b)} = \frac{A}{x - a} + \frac{B}{x - b}$, then each part integrates to a log. A repeated factor $(x - a)^2$ needs $\frac{A}{x - a} + \frac{B}{(x - a)^2}$.
>
> Find the constants by substituting the roots of the denominator (the "cover-up" idea) and, for repeated factors, by comparing a coefficient. If the top has degree ≥ the bottom, divide first.
>
> > [!example] $\displaystyle\int\frac{5x + 3}{(x + 1)(x - 1)^2}\,dx$
> > $\frac{5x + 3}{(x + 1)(x - 1)^2} = \frac{A}{x + 1} + \frac{B}{x - 1} + \frac{C}{(x - 1)^2}$. $x = 1$: $8 = 2C$, $C = 4$. $x = -1$: $-2 = 4A$, $A = -\frac12$. Compare $x^2$: $0 = A + B$, $B = \frac12$. Integral: $-\frac12\ln|x + 1| + \frac12\ln|x - 1| - \frac{4}{x - 1} + c$.


## 18.6 Volumes and differential equations

> [!sec]- Read 18.6
> Volume of revolution about the $x$-axis: $V = \pi\int_a^b y^2dx$. A **separable** differential equation $\frac{dy}{dx} = f(x)g(y)$ is solved by $\int\frac{1}{g(y)}dy = \int f(x)\,dx$. Use initial conditions to find the constant.
>
> **Why $\pi\int y^2dx$**: slice the solid into discs of radius $y$ and thickness $\delta x$; each has volume $\pi y^2\,\delta x$, and summing then letting $\delta x \to 0$ gives the integral. About the $y$-axis use $\pi\int x^2\,dy$.
>
> > [!example] Volume when $y = \sqrt x\,e^{x}$, $0 \le x \le 1$, is rotated about the $x$-axis
> > $V = \pi\int_0^1xe^{2x}dx = \pi\left[\frac{x e^{2x}}2 - \frac{e^{2x}}4\right]_0^1 = \pi\left(\frac{e^2}4 + \frac14\right) = \frac\pi4(e^2 + 1)$.
>
> > [!example] Newton's law of cooling
> > $\frac{d\theta}{dt} = -k(\theta - 20)$, $\theta(0) = 90$. Separate: $\int\frac{d\theta}{\theta - 20} = -\int k\,dt$, so $\ln(\theta - 20) = -kt + c$, $\theta = 20 + 70e^{-kt}$. If $\theta(10) = 55$, then $e^{-10k} = \frac12$ and $k = \frac{\ln2}{10}$. The tea reaches $30°$ when $e^{-kt} = \frac17$, $t = \frac{10\ln7}{\ln2} = 28.1$ minutes.


## 18.7 Which technique? (after *Active Calculus* 5.5)

> [!sec]- Read 18.7
> *Active Calculus* ends its techniques chapter with a decision list rather than a new method. Before integrating, ask in this order:
>
> 1. **Is it a standard integral**, or one after simplifying (expand brackets, split a fraction, use an identity)?
> 2. **Is there a function and its derivative?** If the integrand looks like $g(f(x))f'(x)$, substitute $u = f(x)$.
> 3. **Is it a product of unlike types** (polynomial × exponential, polynomial × trig, anything × $\ln x$)? Use parts, choosing $u$ as the factor that gets simpler when differentiated (with $\ln x$ always as $u$).
> 4. **Is it a rational function?** Divide if the top's degree is at least the bottom's, then use partial fractions.
>
> > [!example] Sorting four integrals
> > $\int x e^{x^2}dx$: the derivative of $x^2$ is there, so $u = x^2$ gives $\tfrac12 e^{x^2} + c$.
> > $\int x e^{x}dx$: a product with no inner derivative, so parts: $xe^x - e^x + c$.
> > $\int \dfrac{3}{(x - 1)(x + 2)}dx$: partial fractions $\dfrac{1}{x - 1} - \dfrac{1}{x + 2}$, giving $\ln\left|\dfrac{x - 1}{x + 2}\right| + c$.
> > $\int \sin^2 x\,dx$: an identity first, $\sin^2 x = \tfrac12(1 - \cos 2x)$, giving $\tfrac{x}{2} - \tfrac{\sin 2x}{4} + c$.
>
> > [!example] Volume by slicing (OpenStax 2.2)
> > Rotate $y = \sqrt{x}$, $0 \le x \le 4$, about the $x$-axis. Each slice is a disc of radius $\sqrt x$, so $V = \int_0^4 \pi x\,dx = \pi\left[\frac{x^2}{2}\right]_0^4 = 8\pi$.

## Key Terms

[[18 Definitions#Reverse chain rule|reverse chain rule]], [[18 Definitions#Integration by substitution|integration by substitution]], [[18 Definitions#Integration by parts|integration by parts]], [[18 Definitions#Partial fractions|partial fractions]], [[18 Definitions#Volume of revolution|volume of revolution]], [[18 Definitions#Separable differential equation|separable differential equation]]

## Summary

Integrate standard functions, then use substitution, integration by parts and partial fractions; find volumes and solve separable differential equations.

---
Worked problems are in [[18 Practice Questions]] and the chapter paper is [[18 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 18})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
