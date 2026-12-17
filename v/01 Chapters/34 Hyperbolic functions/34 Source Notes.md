---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 34
page: "source"
tags: ["oc/ch34", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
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
await dv.view("_Scripts/readtrack", {ch: 34, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 34})
```

## Contents
[[#34.1 Definitions|34.1]] · [[#34.2 Identities|34.2]] · [[#34.3 Inverse functions|34.3]] · [[#34.4 Calculus|34.4]] · [[#34.5 Equations|34.5]]

## 34.1 Definitions

> [!sec]- Read 34.1
> $\sinh x = \frac{e^x - e^{-x}}{2}$, $\cosh x = \frac{e^x + e^{-x}}{2}$, $\tanh x = \frac{\sinh x}{\cosh x}$. $\cosh$ is even with minimum 1 at 0 (a catenary shape); $\sinh$ is odd and increasing; $\tanh$ lies between $-1$ and $1$ with asymptotes $y = \pm1$.


## 34.2 Identities

> [!sec]- Read 34.2
> $\cosh^2x - \sinh^2x = 1$, $\sinh2x = 2\sinh x\cosh x$, $\cosh2x = \cosh^2x + \sinh^2x$. **Osborn's rule**: convert a trig identity by replacing each trig function with its hyperbolic version and changing the sign of any product of two sines.


## 34.3 Inverse functions

> [!sec]- Read 34.3
> $\operatorname{arsinh}x = \ln(x + \sqrt{x^2 + 1})$, $\operatorname{arcosh}x = \ln(x + \sqrt{x^2 - 1})$ ($x \ge 1$), $\operatorname{artanh}x = \frac12\ln\frac{1 + x}{1 - x}$ ($|x| < 1$).
>
> > [!example] Solve $\cosh x = 2$
> > $x = \pm\operatorname{arcosh}2 = \pm\ln(2 + \sqrt3)$.


## 34.4 Calculus

> [!sec]- Read 34.4
> $\frac{d}{dx}\sinh x = \cosh x$, $\frac{d}{dx}\cosh x = \sinh x$ (no minus sign), $\frac{d}{dx}\tanh x = \operatorname{sech}^2x$. $\frac{d}{dx}\operatorname{arsinh}x = \frac{1}{\sqrt{x^2 + 1}}$, $\frac{d}{dx}\operatorname{arcosh}x = \frac{1}{\sqrt{x^2 - 1}}$. Hence $\int\frac{dx}{\sqrt{x^2 + a^2}} = \operatorname{arsinh}\frac xa + c$ and $\int\frac{dx}{\sqrt{x^2 - a^2}} = \operatorname{arcosh}\frac xa + c$.


## 34.5 Equations

> [!sec]- Read 34.5
> Solve $a\cosh x + b\sinh x = c$ by writing in exponentials, multiplying by $e^x$ and solving the quadratic in $e^x$.

## Key Terms

[[34 Definitions#Hyperbolic sine|hyperbolic sine]], [[34 Definitions#Hyperbolic cosine|hyperbolic cosine]], [[34 Definitions#Hyperbolic tangent|hyperbolic tangent]], [[34 Definitions#Osborn's rule|osborn's rule]], [[34 Definitions#Inverse hyperbolic function|inverse hyperbolic function]], [[34 Definitions#Catenary|catenary]]

## Summary

$\sinh$, $\cosh$ and $\tanh$ are built from $e^x$; they have identities like trig, logarithmic inverses, and simple derivatives.

---
Worked problems are in [[34 Practice Questions]] and the chapter paper is [[34 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 34})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
