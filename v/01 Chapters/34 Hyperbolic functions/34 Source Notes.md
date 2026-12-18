---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 34
page: "source"
tags: ["oc/ch34", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> **Source** [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Source Notes|◀ 33]] [[35 Source Notes|35 ▶]]

# 34 · Hyperbolic functions

> [!lede]
> The full notes for chapter 34, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 34 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 34})
```

## Contents
[[#34.1 Definitions|34.1]] · [[#34.2 Identities|34.2]] · [[#34.3 Inverse functions|34.3]] · [[#34.4 Calculus|34.4]] · [[#34.5 Equations|34.5]]

## 34.1 Definitions

> [!sec]- Read 34.1
> $\sinh x = \frac{e^x - e^{-x}}{2}$, $\cosh x = \frac{e^x + e^{-x}}{2}$, $\tanh x = \frac{\sinh x}{\cosh x}$. $\cosh$ is even with minimum 1 at 0 (a catenary shape); $\sinh$ is odd and increasing; $\tanh$ lies between $-1$ and $1$ with asymptotes $y = \pm1$.
>
> The names come from the identity $\cosh^2 - \sinh^2 = 1$, which says $(\cosh t, \sinh t)$ lies on the hyperbola $x^2 - y^2 = 1$, just as $(\cos t, \sin t)$ lies on the circle. $\cosh x$ is the shape of a hanging chain (a **catenary**). $\tanh x$ rises from $-1$ to $1$ with asymptotes $y = \pm1$.


## 34.2 Identities

> [!sec]- Read 34.2
> $\cosh^2x - \sinh^2x = 1$, $\sinh2x = 2\sinh x\cosh x$, $\cosh2x = \cosh^2x + \sinh^2x$. **Osborn's rule**: convert a trig identity by replacing each trig function with its hyperbolic version and changing the sign of any product of two sines.
>
> **Osborn's rule** (replace $\cos$ by $\cosh$, $\sin$ by $\sinh$, and change sign wherever there is a product of two sinh terms, including inside $\tanh^2$) works because $\cosh x = \cos(ix)$ and $\sinh x = -i\sin(ix)$.
>
> > [!example] Prove $\cosh 2x = 1 + 2\sinh^2x$ from the definitions
> > $1 + 2\cdot\frac{(e^x - e^{-x})^2}4 = 1 + \frac{e^{2x} - 2 + e^{-2x}}{2} = \frac{e^{2x} + e^{-2x}}{2} = \cosh2x$. ∎


## 34.3 Inverse functions

> [!sec]- Read 34.3
> $\operatorname{arsinh}x = \ln(x + \sqrt{x^2 + 1})$, $\operatorname{arcosh}x = \ln(x + \sqrt{x^2 - 1})$ ($x \ge 1$), $\operatorname{artanh}x = \frac12\ln\frac{1 + x}{1 - x}$ ($|x| < 1$).
>
> > [!example] Solve $\cosh x = 2$
> > $x = \pm\operatorname{arcosh}2 = \pm\ln(2 + \sqrt3)$.
>
> > [!example] Derive $\operatorname{arsinh}x = \ln(x + \sqrt{x^2 + 1})$
> > $x = \sinh y = \frac{e^y - e^{-y}}2$, so $e^{2y} - 2xe^y - 1 = 0$, a quadratic in $e^y$: $e^y = x \pm\sqrt{x^2 + 1}$. Since $e^y > 0$ take the plus sign: $y = \ln(x + \sqrt{x^2 + 1})$.


## 34.4 Calculus

> [!sec]- Read 34.4
> $\frac{d}{dx}\sinh x = \cosh x$, $\frac{d}{dx}\cosh x = \sinh x$ (no minus sign), $\frac{d}{dx}\tanh x = \operatorname{sech}^2x$. $\frac{d}{dx}\operatorname{arsinh}x = \frac{1}{\sqrt{x^2 + 1}}$, $\frac{d}{dx}\operatorname{arcosh}x = \frac{1}{\sqrt{x^2 - 1}}$. Hence $\int\frac{dx}{\sqrt{x^2 + a^2}} = \operatorname{arsinh}\frac xa + c$ and $\int\frac{dx}{\sqrt{x^2 - a^2}} = \operatorname{arcosh}\frac xa + c$.
>
> The inverse hyperbolic functions give integrals that trig cannot: $\int\frac{dx}{\sqrt{x^2 + a^2}} = \operatorname{arsinh}\frac xa + c$ and $\int\frac{dx}{\sqrt{x^2 - a^2}} = \operatorname{arcosh}\frac xa + c$ ($x > a$).
>
> > [!example] $\displaystyle\int_0^3\frac{dx}{\sqrt{x^2 + 16}}$
> > $= \operatorname{arsinh}\frac34 = \ln\left(\frac34 + \frac54\right) = \ln2$.
>
> > [!example] $\displaystyle\int\frac{dx}{\sqrt{x^2 + 4x + 13}}$
> > Complete the square: $(x + 2)^2 + 9$. $= \operatorname{arsinh}\frac{x + 2}{3} + c$.


## 34.5 Equations

> [!sec]- Read 34.5
> Solve $a\cosh x + b\sinh x = c$ by writing in exponentials, multiplying by $e^x$ and solving the quadratic in $e^x$.
>
> > [!example] Solve $5\cosh x - 3\sinh x = 5$
> > $\frac52(e^x + e^{-x}) - \frac32(e^x - e^{-x}) = 5 \Rightarrow e^x + 4e^{-x} = 5 \Rightarrow e^{2x} - 5e^x + 4 = 0$. $e^x = 1$ or $4$: $x = 0$ or $\ln4$.

## Key Terms

[[34 Definitions#Hyperbolic sine|hyperbolic sine]], [[34 Definitions#Hyperbolic cosine|hyperbolic cosine]], [[34 Definitions#Hyperbolic tangent|hyperbolic tangent]], [[34 Definitions#Osborn's rule|osborn's rule]], [[34 Definitions#Inverse hyperbolic function|inverse hyperbolic function]], [[34 Definitions#Catenary|catenary]]

## Summary

$\sinh$, $\cosh$ and $\tanh$ are built from $e^x$; they have identities like trig, logarithmic inverses, and simple derivatives.

---
Worked problems are in [[34 Practice Questions]] and the chapter paper is [[34 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 34})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
