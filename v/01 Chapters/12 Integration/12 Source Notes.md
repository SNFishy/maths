---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "source"
tags: ["oc/ch12", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> **Source** [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Source Notes|◀ 11]] [[13 Source Notes|13 ▶]]

# 12 · Integration

> [!lede]
> The full notes for chapter 12, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 12 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 12})
```

## Contents
[[#12.1 Integration as anti-differentiation|12.1]] · [[#12.2 Finding the constant|12.2]] · [[#12.3 Definite integrals|12.3]] · [[#12.4 Areas|12.4]]

## 12.1 Integration as anti-differentiation

> [!sec]- Read 12.1
> If $F'(x) = f(x)$ then $F$ is an **antiderivative** of $f$ and we write $\int f(x)\,dx = F(x) + c$. The **constant of integration** $c$ appears because constants differentiate to zero. For powers, $\int x^n\,dx = \frac{x^{n+1}}{n+1} + c$ for $n \ne -1$: raise the power by one and divide by the new power.
>
> > [!example] Integrate $6x^2 - \frac{4}{x^3}$
> > $= 2x^3 - 4\cdot\frac{x^{-2}}{-2} + c = 2x^3 + \frac{2}{x^2} + c$.


## 12.2 Finding the constant

> [!sec]- Read 12.2
> Given a gradient function and a point on the curve, integrate and then substitute the point to find $c$. This picks out one curve from the family of curves $y = F(x) + c$.


## 12.3 Definite integrals

> [!sec]- Read 12.3
> $\int_a^b f(x)\,dx = F(b) - F(a)$. The constant cancels. The **fundamental theorem of calculus** links this to area: if $f \ge 0$ on $[a, b]$, the definite integral is the area between the curve, the $x$-axis and the lines $x = a$, $x = b$.


## 12.4 Areas

> [!sec]- Read 12.4
> Area below the $x$-axis gives a **negative** integral. To find a total area when a curve crosses the axis, split at the roots and add the absolute values. The area between two curves is $\int_a^b (\text{top} - \text{bottom})\,dx$ where $a$, $b$ are the intersection $x$-values.
>
> > [!example] Area between $y = x^2$ and $y = 2x$
> > They meet at $x = 0, 2$. Area $= \int_0^2 (2x - x^2)\,dx = [x^2 - \tfrac{x^3}{3}]_0^2 = 4 - \tfrac83 = \tfrac43$.

## Key Terms

[[12 Definitions#Antiderivative|antiderivative]], [[12 Definitions#Indefinite integral|indefinite integral]], [[12 Definitions#Constant of integration|constant of integration]], [[12 Definitions#Definite integral|definite integral]], [[12 Definitions#Fundamental theorem of calculus|fundamental theorem of calculus]]

## Summary

Integration reverses differentiation; definite integrals give the signed area under a curve.

---
Worked problems are in [[12 Practice Questions]] and the chapter paper is [[12 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
