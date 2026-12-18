---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 17
page: "simple"
tags: ["oc/ch17", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] **Simple** [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Simple Notes|◀ 16]] [[18 Simple Notes|18 ▶]]

# 17 · Further differentiation (simple)

> [!lede]
> Chapter 17 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 17})
```

> [!oneline] In one sentence
> Spot the structure: composite uses the chain rule, a product the product rule, a fraction the quotient rule, and implicit equations differentiate every term.

## What this chapter is about
Chapter 11 only differentiated powers of $x$. This chapter adds the standard functions ($e^x$, $\ln x$, $\sin x$, …) and the rules for combining them: chain, product and quotient. With these you can differentiate almost anything.

## The ideas in plain words
### 17.1 Standard derivatives
Learn these: $\frac{d}{dx}e^{kx} = ke^{kx}$, $\frac{d}{dx}\ln x = \frac1x$, $\frac{d}{dx}\sin kx = k\cos kx$, $\frac{d}{dx}\cos kx = -k\sin kx$, $\frac{d}{dx}\tan kx = k\sec^2 kx$. Angles **must** be in radians.

### 17.2 The chain rule
For a function inside another function, differentiate the outside (leaving the inside alone), then multiply by the derivative of the inside: $\frac{dy}{dx} = \frac{dy}{du}\times\frac{du}{dx}$. For example $\frac{d}{dx}(3x + 1)^5 = 5(3x + 1)^4 \times 3$.

### 17.3 Product and quotient rules
For $y = uv$: $\frac{dy}{dx} = u\frac{dv}{dx} + v\frac{du}{dx}$. For $y = \frac uv$: $\frac{dy}{dx} = \frac{v u' - u v'}{v^2}$. Spot which rule you need by asking "is this two things multiplied, divided, or one inside another?"

### 17.4 Implicit differentiation
When $y$ is mixed up with $x$ (like $x^2 + y^2 = 25$), differentiate every term with respect to $x$, remembering that $\frac{d}{dx}(y^n) = ny^{n-1}\frac{dy}{dx}$ by the chain rule. Then collect the $\frac{dy}{dx}$ terms and make it the subject.

### 17.5 Rates of change and concavity
Connected rates use the chain rule: $\frac{dV}{dt} = \frac{dV}{dr}\times\frac{dr}{dt}$. The second derivative describes the bend: $f'' > 0$ means the curve is **convex** (bends upwards, like a cup) and $f'' < 0$ means it is **concave** (bends downwards, like a cap). A **point of inflection** is where $f''$ changes sign.

## Worked example
> [!example] Differentiate $y = x^2e^{3x}$
> Product rule with $u = x^2$, $v = e^{3x}$: $\frac{dy}{dx} = x^2 \cdot 3e^{3x} + 2x e^{3x} = xe^{3x}(3x + 2)$.

> [!example] Gradient of $x^2 + xy + y^2 = 7$ at $(1, 2)$
> $2x + \left(y + x\frac{dy}{dx}\right) + 2y\frac{dy}{dx} = 0$. At $(1, 2)$: $2 + 2 + \frac{dy}{dx} + 4\frac{dy}{dx} = 0$, so $\frac{dy}{dx} = -\frac45$.

## How exams test it
- Stationary points of functions like $xe^{-x}$ or $\frac{\ln x}{x}$, which need product or quotient rule.
- Implicit differentiation, then tangents or points where the tangent is horizontal.
- Connected rates of change, e.g. a spreading circle of oil.

## Quick summary

### Standard results (17.1)
- $e^{kx} \to ke^{kx}$, $\ln x \to \frac1x$, $\sin kx \to k\cos kx$.

### Rules (17.2–17.3)
- [[17 Definitions#Chain rule|Chain]]: outside derivative × inside derivative.
- [[17 Definitions#Product rule|Product]]: $u'v + uv'$. [[17 Definitions#Quotient rule|Quotient]]: $\frac{u'v - uv'}{v^2}$.

### Implicit and rates (17.4–17.5)
- $\frac{d}{dx}y^n = ny^{n-1}\frac{dy}{dx}$.
- Connected rates multiply.
- [[17 Definitions#Convex|Convex]] $f'' > 0$.

### Common mistakes
- Forgetting the inner derivative.
- Getting the quotient rule numerator in the wrong order.

### Links to related chapters
- [[11 Simple Notes|11 · Differentiation]]: the power rule.
- [[19 Simple Notes|19 · Parametric equations and numerical methods]]: parametric derivatives.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 17})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
