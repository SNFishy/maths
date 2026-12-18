---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "source"
tags: ["oc/ch12", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> **Source** [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Source Notes|◀ 11]] [[13 Source Notes|13 ▶]]

# 12 · Integration

> [!lede]
> The full notes for chapter 12, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 12 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 13; Cambridge Pure Mathematics 1, chapter 6; M103 notes (Edelstein-Keshet), chapters 1–3 on areas and the definite integral; CLP-2, section 1.1.; Boelkins, *Active Calculus*, sections 4.1–4.4; OpenStax *Calculus Volume 1*, sections 5.1–5.3

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 12})
```

## Contents
[[#12.1 Integration as anti-differentiation|12.1]] · [[#12.2 Finding the constant|12.2]] · [[#12.3 Definite integrals|12.3]] · [[#12.4 Areas|12.4]] · [[#12.5 Riemann sums and the Fundamental Theorem (after *Active Calculus*)|12.5]]

## 12.1 Integration as anti-differentiation

> [!sec]- Read 12.1
> If $F'(x) = f(x)$ then $F$ is an **antiderivative** of $f$ and we write $\int f(x)\,dx = F(x) + c$. The **constant of integration** $c$ appears because constants differentiate to zero. For powers, $\int x^n\,dx = \frac{x^{n+1}}{n+1} + c$ for $n \ne -1$: raise the power by one and divide by the new power.
>
> > [!example] Integrate $6x^2 - \frac{4}{x^3}$
> > $= 2x^3 - 4\cdot\frac{x^{-2}}{-2} + c = 2x^3 + \frac{2}{x^2} + c$.
>
> Integration reverses differentiation, so every result can be checked by differentiating your answer. As with differentiation, products and quotients must be expanded or split before integrating term by term.
>
> > [!example] Find $\displaystyle\int \frac{(x + 2)^2}{x^4}\,dx$
> > $\dfrac{x^2 + 4x + 4}{x^4} = x^{-2} + 4x^{-3} + 4x^{-4}$. Integral: $-x^{-1} - 2x^{-2} - \frac43x^{-3} + c$.


## 12.2 Finding the constant

> [!sec]- Read 12.2
> Given a gradient function and a point on the curve, integrate and then substitute the point to find $c$. This picks out one curve from the family of curves $y = F(x) + c$.
>
> > [!example] A curve has $\dfrac{dy}{dx} = 3\sqrt x - 2$ and passes through $(4, 9)$. Find its equation
> > $y = 2x^{3/2} - 2x + c$. At $x = 4$: $16 - 8 + c = 9$, so $c = 1$: $y = 2x^{3/2} - 2x + 1$.


## 12.3 Definite integrals

> [!sec]- Read 12.3
> $\int_a^b f(x)\,dx = F(b) - F(a)$. The constant cancels. The **fundamental theorem of calculus** links this to area: if $f \ge 0$ on $[a, b]$, the definite integral is the area between the curve, the $x$-axis and the lines $x = a$, $x = b$.
>
> **Why the integral is an area** (the idea behind the fundamental theorem). Let $A(x)$ be the area under $y = f(x)$ from a fixed point up to $x$. Increasing $x$ by a small $h$ adds a thin strip of area roughly $f(x)h$, so $\frac{A(x + h) - A(x)}{h} \approx f(x)$, and in the limit $A'(x) = f(x)$. So the area function is an antiderivative of $f$. The same picture explains Riemann sums: the area is the limit of the sum of rectangle areas $\sum f(x_i)\,\delta x$ as the strips get thinner, which is where the notation $\int f(x)\,dx$ comes from.
>
> Useful properties: $\int_a^a f = 0$; $\int_b^a f = -\int_a^b f$; $\int_a^b f + \int_b^c f = \int_a^c f$.


## 12.4 Areas

> [!sec]- Read 12.4
> Area below the $x$-axis gives a **negative** integral. To find a total area when a curve crosses the axis, split at the roots and add the absolute values. The area between two curves is $\int_a^b (\text{top} - \text{bottom})\,dx$ where $a$, $b$ are the intersection $x$-values.
>
> > [!example] Area between $y = x^2$ and $y = 2x$
> > They meet at $x = 0, 2$. Area $= \int_0^2 (2x - x^2)\,dx = [x^2 - \tfrac{x^3}{3}]_0^2 = 4 - \tfrac83 = \tfrac43$.
>
> > [!example] Find the total area between $y = x(x - 2)(x + 1)$ and the $x$-axis
> > Roots $-1, 0, 2$. $y = x^3 - x^2 - 2x$, $F(x) = \frac{x^4}4 - \frac{x^3}3 - x^2$. $\int_{-1}^0 = 0 - F(-1) = -(\frac14 + \frac13 - 1) = \frac5{12}$ (above the axis). $\int_0^2 = F(2) = 4 - \frac83 - 4 = -\frac83$ (below). Total area $\frac{5}{12} + \frac83 = \frac{37}{12}$. A single integral from $-1$ to $2$ would give $-\frac94$, which is wrong.
>
> > [!example] Area between a curve and a line
> > The region between $y = 6 + x - x^2$ and $y = x + 2$: they meet where $x^2 = 4$, $x = \pm 2$. Area $= \int_{-2}^2 (4 - x^2)\,dx = [4x - \frac{x^3}3]_{-2}^2 = \frac{32}{3}$.


## 12.5 Riemann sums and the Fundamental Theorem (after *Active Calculus*)

> [!sec]- Read 12.5
> *Active Calculus* introduces integration through distance travelled. If a car's velocity is constant, distance is velocity × time: the area of a rectangle under the velocity graph. If velocity changes, cut the time into small pieces, treat velocity as constant on each and add up the rectangles. That sum is a **Riemann sum**:
> $$\sum_{i=1}^{n} f(x_i)\,\Delta x, \qquad \Delta x = \frac{b - a}{n}.$$
> Using left ends, right ends or midpoints gives slightly different totals; as $n \to \infty$ they all approach the same number, $\displaystyle\int_a^b f(x)\,dx$.
>
> The **Fundamental Theorem of Calculus** says that this limit can be found without any sums: if $F' = f$ then
> $$\int_a^b f(x)\,dx = F(b) - F(a).$$
> In the velocity picture, $F$ is position and $F(b) - F(a)$ is the change in position, which is exactly the area under the velocity graph. Areas below the axis count as negative (moving backwards).
>
> > [!example] Left and right sums for $\int_0^2 x^2\,dx$ with $n = 4$
> > $\Delta x = 0.5$, points $0, 0.5, 1, 1.5, 2$, values $0, 0.25, 1, 2.25, 4$.
> > Left sum: $0.5(0 + 0.25 + 1 + 2.25) = 1.75$. Right sum: $0.5(0.25 + 1 + 2.25 + 4) = 3.75$.
> > Exact: $\left[\frac{x^3}{3}\right]_0^2 = \frac83 \approx 2.667$, between the two, as it must be for an increasing function.
>
> > [!example] Displacement and distance
> > A particle has velocity $v(t) = t^2 - 4t + 3$ m/s for $0 \le t \le 3$. Displacement: $\int_0^3 v\,dt = [\tfrac{t^3}{3} - 2t^2 + 3t]_0^3 = 9 - 18 + 9 = 0$: it ends where it started. But $v < 0$ on $(1, 3)$, so the **distance** is $\int_0^1 v\,dt - \int_1^3 v\,dt = \frac43 + \frac43 = \frac83$ m.

## Key Terms

[[12 Definitions#Antiderivative|antiderivative]], [[12 Definitions#Indefinite integral|indefinite integral]], [[12 Definitions#Constant of integration|constant of integration]], [[12 Definitions#Definite integral|definite integral]], [[12 Definitions#Fundamental theorem of calculus|fundamental theorem of calculus]]

## Summary

Integration reverses differentiation; definite integrals give the signed area under a curve.

---
Worked problems are in [[12 Practice Questions]] and the chapter paper is [[12 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
