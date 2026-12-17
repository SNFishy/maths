---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 17
page: "source"
tags: ["oc/ch17", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> **Source** [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Source Notes|◀ 16]] [[18 Source Notes|18 ▶]]

# 17 · Further differentiation

> [!lede]
> The full notes for chapter 17, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 17 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 17})
```

## Contents
[[#17.1 Standard derivatives|17.1]] · [[#17.2 The chain rule|17.2]] · [[#17.3 Product and quotient rules|17.3]] · [[#17.4 Implicit differentiation|17.4]] · [[#17.5 Rates of change and concavity|17.5]]

## 17.1 Standard derivatives

> [!sec]- Read 17.1
> $\frac{d}{dx}e^{kx} = ke^{kx}$, $\frac{d}{dx}\ln x = \frac1x$, $\frac{d}{dx}a^x = a^x\ln a$, $\frac{d}{dx}\sin kx = k\cos kx$, $\frac{d}{dx}\cos kx = -k\sin kx$, $\frac{d}{dx}\tan x = \sec^2x$ (radians).


## 17.2 The chain rule

> [!sec]- Read 17.2
> For a function of a function, $\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}$: differentiate the outside, keep the inside, multiply by the derivative of the inside. E.g. $\frac{d}{dx}(3x^2 + 1)^5 = 5(3x^2 + 1)^4\cdot 6x$. Also $\frac{dy}{dx} = 1\big/\frac{dx}{dy}$.


## 17.3 Product and quotient rules

> [!sec]- Read 17.3
> **Product rule**: $(uv)' = u'v + uv'$. **Quotient rule**: $\left(\frac uv\right)' = \frac{u'v - uv'}{v^2}$.
>
> > [!example] Differentiate $x^2e^{3x}$
> > $u = x^2$, $v = e^{3x}$: $2xe^{3x} + 3x^2e^{3x} = xe^{3x}(2 + 3x)$.


## 17.4 Implicit differentiation

> [!sec]- Read 17.4
> When $y$ is not the subject, differentiate every term with respect to $x$, treating $y$ as a function of $x$: $\frac{d}{dx}y^2 = 2y\frac{dy}{dx}$, $\frac{d}{dx}(xy) = y + x\frac{dy}{dx}$. Then collect the $\frac{dy}{dx}$ terms.


## 17.5 Rates of change and concavity

> [!sec]- Read 17.5
> Connected rates: $\frac{dV}{dt} = \frac{dV}{dr}\cdot\frac{dr}{dt}$. A curve is **convex** where $f'' > 0$ and **concave** where $f'' < 0$; a point of inflection is where $f''$ changes sign.

## Key Terms

[[17 Definitions#Chain rule|chain rule]], [[17 Definitions#Product rule|product rule]], [[17 Definitions#Quotient rule|quotient rule]], [[17 Definitions#Implicit differentiation|implicit differentiation]], [[17 Definitions#Convex|convex]], [[17 Definitions#Concave|concave]], [[17 Definitions#Connected rates of change|connected rates of change]]

## Summary

The chain, product and quotient rules, plus derivatives of $e^x$, $\ln x$ and trig functions, let you differentiate almost anything.

---
Worked problems are in [[17 Practice Questions]] and the chapter paper is [[17 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 17})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
