---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "source"
tags: ["oc/ch11", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> **Source** [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Source Notes|◀ 10]] [[12 Source Notes|12 ▶]]

# 11 · Differentiation

> [!lede]
> The full notes for chapter 11, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 11 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 12; Cambridge Pure Mathematics 1, chapter 5.; Boelkins, *Active Calculus*, sections 1.1–1.5 and 2.1; OpenStax *Calculus Volume 1*, sections 3.1–3.4

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 11})
```

## Contents
[[#11.1 The gradient of a curve|11.1]] · [[#11.2 Differentiating powers|11.2]] · [[#11.3 Tangents and normals|11.3]] · [[#11.4 Increasing, decreasing and stationary points|11.4]] · [[#11.5 Optimisation|11.5]] · [[#11.6 The derivative as a rate of change (after *Active Calculus* and OpenStax)|11.6]]

## 11.1 The gradient of a curve

> [!sec]- Read 11.1
> The gradient of a curve at a point is the gradient of the **tangent** there. Take a chord from $(x, f(x))$ to $(x + h, f(x + h))$; its gradient is $\frac{f(x + h) - f(x)}{h}$. As $h \to 0$ the chord becomes the tangent. This limit is the **derivative**, written $f'(x)$ or $\frac{dy}{dx}$. Finding it from the limit is called **differentiation from first principles**.
>
> > [!example] First principles for $f(x) = x^2$
> > $\frac{(x + h)^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h \to 2x$ as $h \to 0$.
>
> The notation $\frac{dy}{dx}$ reminds you it is a limit of $\frac{\delta y}{\delta x}$, a small change in $y$ over a small change in $x$. Differentiation from first principles is always: write the chord gradient, simplify so that $h$ cancels from the denominator, then let $h \to 0$.
>
> > [!example] First principles for $f(x) = x^3$
> > $\dfrac{(x + h)^3 - x^3}{h} = \dfrac{3x^2h + 3xh^2 + h^3}{h} = 3x^2 + 3xh + h^2 \to 3x^2$.
>
> > [!example] First principles for $f(x) = \frac1x$
> > $\dfrac{\frac1{x + h} - \frac1x}{h} = \dfrac{x - (x + h)}{hx(x + h)} = \dfrac{-1}{x(x + h)} \to -\dfrac1{x^2}$.


## 11.2 Differentiating powers

> [!sec]- Read 11.2
> For any real $n$, $\frac{d}{dx}x^n = nx^{n-1}$: multiply by the power, then reduce the power by one. Constants differentiate to 0, and sums are differentiated term by term: $\frac{d}{dx}(af + bg) = af' + bg'$. Rewrite roots and fractions as powers first: $\sqrt x = x^{1/2}$, $\frac{3}{x^2} = 3x^{-2}$.
>
> > [!example] Differentiate $y = \dfrac{(2x - 1)^2}{\sqrt x}$
> > Expand and split first: $\dfrac{4x^2 - 4x + 1}{x^{1/2}} = 4x^{3/2} - 4x^{1/2} + x^{-1/2}$. Then $\dfrac{dy}{dx} = 6x^{1/2} - 2x^{-1/2} - \frac12x^{-3/2}$.
>
> You cannot differentiate a product or quotient term by term; at this stage, expand or divide first (the product and quotient rules come in chapter 17).


## 11.3 Tangents and normals

> [!sec]- Read 11.3
> At $x = a$ the tangent has gradient $m = f'(a)$ and the **normal** (perpendicular to the tangent) has gradient $-\frac1m$. Use $y - y_1 = m(x - x_1)$.
>
> > [!example] Find where the normal to $y = x^2 - 3x$ at $(1, -2)$ meets the curve again
> > $y' = 2x - 3 = -1$ at $x = 1$, so the normal has gradient $1$: $y = x - 3$. Solve $x^2 - 3x = x - 3$: $x^2 - 4x + 3 = 0$, $x = 1$ or $3$. It meets the curve again at $(3, 0)$.


## 11.4 Increasing, decreasing and stationary points

> [!sec]- Read 11.4
> $f$ is **increasing** where $f'(x) > 0$ and **decreasing** where $f'(x) < 0$. A **stationary point** has $f'(x) = 0$. The **second derivative** $f''(x)$ tells its nature: $f'' > 0$ minimum, $f'' < 0$ maximum, $f'' = 0$ test further (check the sign of $f'$ either side). Where $f''$ changes sign the curve has a **point of inflection**.
>
> > [!example] Stationary points of $y = x^3 - 3x$
> > $y' = 3x^2 - 3 = 0 \Rightarrow x = \pm 1$. $y'' = 6x$: at $x = 1$, $y'' = 6 > 0$, minimum $(1, -2)$; at $x = -1$, maximum $(-1, 2)$.
>
> If $f''(a) = 0$ the second derivative test fails; look at the sign of $f'$ just left and right of $a$. For $y = x^4$, $y'' = 0$ at $x = 0$ but $y'$ goes from negative to positive, so it is a minimum. For $y = x^3$, $y'$ is positive on both sides, so $(0,0)$ is a **point of inflection**.
>
> > [!example] Find the range of values of $x$ for which $f(x) = x^3 - 6x^2 + 9x$ is decreasing
> > $f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3) < 0$ for $1 < x < 3$.


## 11.5 Optimisation

> [!sec]- Read 11.5
> Write the quantity to maximise as a function of one variable, differentiate, set to zero, solve, and justify it is a max or min. Typical: maximise the volume of an open box cut from a square sheet.
>
> > [!example] The open box
> > Squares of side $x$ are cut from a $30$ cm square sheet and the sides folded up. $V = x(30 - 2x)^2$, $0 < x < 15$. $V' = (30 - 2x)^2 - 4x(30 - 2x) = (30 - 2x)(30 - 6x) = 0$ gives $x = 5$ (as $x = 15$ gives no box). $V'' = 24x - 240 < 0$ at $x = 5$, so it is a maximum: $V = 5 \times 20^2 = 2000$ cm³.
>
> > [!example] Least surface area of a closed cylinder of volume $500$ cm³
> > $\pi r^2h = 500$, so $h = \frac{500}{\pi r^2}$ and $A = 2\pi r^2 + 2\pi rh = 2\pi r^2 + \frac{1000}r$. $A' = 4\pi r - \frac{1000}{r^2} = 0 \Rightarrow r^3 = \frac{250}{\pi}$, $r = 4.30$ cm; $A'' > 0$ so minimum, $A = 349$ cm². At the optimum $h = 2r$: the height equals the diameter.


## 11.6 The derivative as a rate of change (after *Active Calculus* and OpenStax)

> [!sec]- Read 11.6
> *Active Calculus* starts not with rules but with a ball thrown upwards. If its height is $s(t)$ metres after $t$ seconds, the **average velocity** on $[a, a + h]$ is
> $$\frac{s(a + h) - s(a)}{h},$$
> the gradient of the chord. Shrinking $h$ towards $0$ gives the **instantaneous velocity** $s'(a)$: the gradient of the tangent. That limit is the definition of the derivative, and every rule in this chapter is a shortcut for it.
>
> Two readings of the same number are worth keeping apart. **Graphically**, $f'(a)$ is the gradient of the tangent at $x = a$. **In context**, it is a rate with units: if $C(x)$ is the cost in pounds of $x$ kilograms, then $C'(10) = 3.5$ means that at $10$ kg the cost is rising by about £$3.50$ per extra kilogram. OpenStax calls this the derivative "as a rate of change" and uses it for marginal cost and population growth.
>
> The second derivative tells you how the rate itself is changing: for motion, $s''(t)$ is acceleration; on a graph, $f'' > 0$ means the curve bends upwards (concave up).
>
> > [!example] Average and instantaneous velocity
> > A ball's height is $s(t) = 20t - 5t^2$. Average velocity on $[1, 1 + h]$:
> > $\dfrac{s(1 + h) - s(1)}{h} = \dfrac{20(1 + h) - 5(1 + h)^2 - 15}{h} = \dfrac{10h - 5h^2}{h} = 10 - 5h$.
> > As $h \to 0$ this tends to $10$, so the velocity at $t = 1$ is $10$ m/s. Check with the rule: $s'(t) = 20 - 10t$, $s'(1) = 10$. ✓
>
> > [!example] Reading a derivative with units
> > The temperature of a cup of tea is $T(t)$ °C after $t$ minutes, and $T'(5) = -2.4$. This says that at $t = 5$ the tea is cooling at $2.4$ °C per minute. Estimate the temperature at $t = 5.5$ if $T(5) = 71$: $T(5.5) \approx 71 + 0.5 \times (-2.4) = 69.8$ °C. This "rate × small change" estimate is the tangent-line approximation of *Active Calculus* 1.8.

## Key Terms

[[11 Definitions#Derivative|derivative]], [[11 Definitions#Tangent|tangent]], [[11 Definitions#Normal|normal]], [[11 Definitions#Stationary point|stationary point]], [[11 Definitions#Point of inflection|point of inflection]], [[11 Definitions#Increasing function|increasing function]], [[11 Definitions#Second derivative|second derivative]]

## Summary

The derivative $\frac{dy}{dx}$ is the gradient of a curve; differentiate powers term by term to find tangents, normals and stationary points.

---
Worked problems are in [[11 Practice Questions]] and the chapter paper is [[11 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 11})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 11, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
