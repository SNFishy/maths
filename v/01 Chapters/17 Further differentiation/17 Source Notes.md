---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 17
page: "source"
tags: ["oc/ch17", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> **Source** [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Source Notes|◀ 16]] [[18 Source Notes|18 ▶]]

# 17 · Further differentiation

> [!lede]
> The full notes for chapter 17, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 17 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.
>
> **Read alongside:** Cambridge Pure Mathematics 1, chapter 5 (the chain rule); CLP-2 appendix on derivatives; Siklos, the STEP problems on calculus.; *Active Calculus*, sections 2.2–2.7, 3.1 and 3.5; OpenStax *Calculus Volume 1*, sections 3.5–3.9 and 4.1

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 17})
```

## Contents
[[#17.1 Standard derivatives|17.1]] · [[#17.2 The chain rule|17.2]] · [[#17.3 Product and quotient rules|17.3]] · [[#17.4 Implicit differentiation|17.4]] · [[#17.5 Rates of change and concavity|17.5]] · [[#17.6 Related rates (after OpenStax and *Active Calculus*)|17.6]]

## 17.1 Standard derivatives

> [!sec]- Read 17.1
> $\frac{d}{dx}e^{kx} = ke^{kx}$, $\frac{d}{dx}\ln x = \frac1x$, $\frac{d}{dx}a^x = a^x\ln a$, $\frac{d}{dx}\sin kx = k\cos kx$, $\frac{d}{dx}\cos kx = -k\sin kx$, $\frac{d}{dx}\tan x = \sec^2x$ (radians).
>
> Where the results come from. $\frac{d}{dx}e^x = e^x$ is the defining property of $e$. Since $\ln$ is the inverse of $e^x$, its graph is the reflection in $y = x$, so gradients become reciprocals: if $y = \ln x$ then $x = e^y$, $\frac{dx}{dy} = e^y = x$, and $\frac{dy}{dx} = \frac1x$. For $\sin x$, first principles needs the two limits $\frac{\sin h}{h} \to 1$ and $\frac{\cos h - 1}{h} \to 0$ (true only in radians):
> $\dfrac{\sin(x + h) - \sin x}{h} = \sin x\dfrac{\cos h - 1}{h} + \cos x\dfrac{\sin h}{h} \to \cos x$.
>
> The rest follow with the rules below: $\frac{d}{dx}\sec x = \sec x\tan x$, $\frac{d}{dx}\csc x = -\csc x\cot x$, $\frac{d}{dx}\cot x = -\csc^2x$, $\frac{d}{dx}a^x = a^x\ln a$ (write $a^x = e^{x\ln a}$).


## 17.2 The chain rule

> [!sec]- Read 17.2
> For a function of a function, $\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}$: differentiate the outside, keep the inside, multiply by the derivative of the inside. E.g. $\frac{d}{dx}(3x^2 + 1)^5 = 5(3x^2 + 1)^4\cdot 6x$. Also $\frac{dy}{dx} = 1\big/\frac{dx}{dy}$.
>
> > [!example] Differentiate $y = \ln(\cos 3x)$ and $y = e^{\sin^2x}$
> > $\frac{d}{dx}\ln(\cos3x) = \frac{1}{\cos3x}\cdot(-3\sin3x) = -3\tan3x$.
> > $\frac{d}{dx}e^{\sin^2x} = e^{\sin^2x}\cdot2\sin x\cos x = \sin2x\,e^{\sin^2x}$.
>
> The rule $\frac{dy}{dx} = 1\big/\frac{dx}{dy}$ gives derivatives of inverse functions. For $y = \arcsin x$: $x = \sin y$, $\frac{dx}{dy} = \cos y = \sqrt{1 - x^2}$ (positive on the range of arcsin), so $\frac{dy}{dx} = \frac{1}{\sqrt{1 - x^2}}$.


## 17.3 Product and quotient rules

> [!sec]- Read 17.3
> **Product rule**: $(uv)' = u'v + uv'$. **Quotient rule**: $\left(\frac uv\right)' = \frac{u'v - uv'}{v^2}$.
>
> > [!example] Differentiate $x^2e^{3x}$
> > $u = x^2$, $v = e^{3x}$: $2xe^{3x} + 3x^2e^{3x} = xe^{3x}(2 + 3x)$.
>
> **Why the product rule holds.** $u(x + h)v(x + h) - u(x)v(x) = u(x + h)[v(x + h) - v(x)] + v(x)[u(x + h) - u(x)]$; divide by $h$ and let $h \to 0$ to get $uv' + vu'$. The quotient rule is the product rule applied to $u \times v^{-1}$ with the chain rule.
>
> > [!example] Differentiate $y = \dfrac{\sin x}{x^2}$ and find the gradient at $x = \pi$
> > $y' = \dfrac{x^2\cos x - 2x\sin x}{x^4} = \dfrac{x\cos x - 2\sin x}{x^3}$. At $x = \pi$: $\dfrac{-\pi}{\pi^3} = -\dfrac{1}{\pi^2}$.
>
> > [!example] Stationary points of $y = x^2e^{-x}$
> > $y' = 2xe^{-x} - x^2e^{-x} = xe^{-x}(2 - x) = 0$ at $x = 0$ (minimum, $y = 0$) and $x = 2$ (maximum, $y = 4e^{-2}$). $e^{-x}$ is never zero, so factor it out and ignore it.


## 17.4 Implicit differentiation

> [!sec]- Read 17.4
> When $y$ is not the subject, differentiate every term with respect to $x$, treating $y$ as a function of $x$: $\frac{d}{dx}y^2 = 2y\frac{dy}{dx}$, $\frac{d}{dx}(xy) = y + x\frac{dy}{dx}$. Then collect the $\frac{dy}{dx}$ terms.
>
> > [!example] Tangent to $x^2 + 3xy + y^2 = 11$ at $(1, 2)$
> > $2x + 3y + 3x\frac{dy}{dx} + 2y\frac{dy}{dx} = 0 \Rightarrow \frac{dy}{dx} = -\frac{2x + 3y}{3x + 2y}$. At $(1, 2)$: $-\frac{8}{7}$. Tangent $y - 2 = -\frac87(x - 1)$, i.e. $8x + 7y = 22$.
>
> Stationary points on an implicit curve: set the numerator of $\frac{dy}{dx}$ to zero, which gives a relation between $x$ and $y$, then substitute back into the curve.
>
> > [!example] Differentiate $y = 2^x$ implicitly
> > $\ln y = x\ln2 \Rightarrow \frac1y\frac{dy}{dx} = \ln2 \Rightarrow \frac{dy}{dx} = 2^x\ln2$. Taking logs first (*logarithmic differentiation*) also handles $y = x^x$: $\ln y = x\ln x$, so $\frac{dy}{dx} = x^x(\ln x + 1)$.


## 17.5 Rates of change and concavity

> [!sec]- Read 17.5
> Connected rates: $\frac{dV}{dt} = \frac{dV}{dr}\cdot\frac{dr}{dt}$. A curve is **convex** where $f'' > 0$ and **concave** where $f'' < 0$; a point of inflection is where $f''$ changes sign.
>
> > [!example] A conical funnel
> > Water leaves an inverted cone (semi-vertical angle $30°$) at $2$ cm³ s⁻¹. When the depth is $h$, the radius is $h\tan30° = \frac{h}{\sqrt3}$, so $V = \frac13\pi r^2h = \frac{\pi h^3}{9}$. $\frac{dV}{dh} = \frac{\pi h^2}{3}$. When $h = 6$: $\frac{dh}{dt} = \frac{dV/dt}{dV/dh} = \frac{-2}{12\pi} = -0.0531$ cm s⁻¹.
>
> > [!example] Find the points of inflection of $y = x^4 - 6x^2$
> > $y'' = 12x^2 - 12 = 0$ at $x = \pm1$, and $y''$ changes sign at each (negative between, positive outside), so both are points of inflection: $(\pm1, -5)$. The curve is concave on $-1 < x < 1$ and convex elsewhere.


## 17.6 Related rates (after OpenStax and *Active Calculus*)

> [!sec]- Read 17.6
> In a related-rates problem two quantities are linked by an equation and both change with time. Differentiate the equation **with respect to $t$** (chain rule on every variable), then substitute the values at the instant you care about. OpenStax's four-step method: draw and label a diagram; write an equation linking the variables; differentiate with respect to $t$; substitute and solve. Substitute numbers only **after** differentiating, otherwise you lose the variables you need.
>
> > [!example] A ladder sliding down a wall
> > A $5$ m ladder leans on a wall. The foot slides away at $0.5$ m/s. How fast is the top sliding down when the foot is $3$ m from the wall?
> > $x^2 + y^2 = 25$, so $2x\dfrac{dx}{dt} + 2y\dfrac{dy}{dt} = 0$. When $x = 3$, $y = 4$: $2(3)(0.5) + 2(4)\dfrac{dy}{dt} = 0$, so $\dfrac{dy}{dt} = -0.375$ m/s. The top slides down at $0.375$ m/s.
>
> > [!example] Filling a cone
> > Water flows at $2$ cm³/s into an inverted cone with height $12$ cm and top radius $4$ cm. How fast is the depth rising when the depth is $6$ cm?
> > Similar triangles give $r = \frac{h}{3}$, so $V = \frac13\pi r^2 h = \frac{\pi h^3}{27}$ and $\dfrac{dV}{dt} = \frac{\pi h^2}{9}\dfrac{dh}{dt}$. At $h = 6$: $2 = 4\pi\dfrac{dh}{dt}$, so $\dfrac{dh}{dt} = \dfrac{1}{2\pi} \approx 0.159$ cm/s.

## Key Terms

[[17 Definitions#Chain rule|chain rule]], [[17 Definitions#Product rule|product rule]], [[17 Definitions#Quotient rule|quotient rule]], [[17 Definitions#Implicit differentiation|implicit differentiation]], [[17 Definitions#Convex|convex]], [[17 Definitions#Concave|concave]], [[17 Definitions#Connected rates of change|connected rates of change]]

## Summary

The chain, product and quotient rules, plus derivatives of $e^x$, $\ln x$ and trig functions, let you differentiate almost anything.

---
Worked problems are in [[17 Practice Questions]] and the chapter paper is [[17 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 17})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
