---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 9
page: "source"
tags: ["oc/ch09", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> **Source** [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Source Notes|◀ 8]] [[10 Source Notes|10 ▶]]

# 9 · Trigonometry

> [!lede]
> The full notes for chapter 9, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 9 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 9})
```

## Contents
[[#9.1 Sine rule, cosine rule and area|9.1]] · [[#9.2 Graphs and exact values|9.2]] · [[#9.3 Identities|9.3]] · [[#9.4 Solving trig equations|9.4]]

## 9.1 Sine rule, cosine rule and area

> [!sec]- Read 9.1
> In any triangle with sides $a, b, c$ opposite angles $A, B, C$:
> - **sine rule** $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$ (use with a side–angle pair);
> - **cosine rule** $a^2 = b^2 + c^2 - 2bc\cos A$ (two sides and the included angle, or three sides);
> - area $= \frac12ab\sin C$.
>
> The sine rule can give two possible angles (the **ambiguous case**): if $\sin B = 0.6$, $B = 36.9°$ or $143.1°$. Check whether the obtuse one fits with the angles already known.


## 9.2 Graphs and exact values

> [!sec]- Read 9.2
> $\sin x$ and $\cos x$ have period $360°$ and range $[-1, 1]$; $\tan x$ has period $180°$ and asymptotes at $x = 90° + 180°k$. Learn the **exact values**: $\sin 30° = \frac12$, $\sin 45° = \frac{\sqrt2}2$, $\sin 60° = \frac{\sqrt3}2$, $\cos$ the other way round, $\tan 30° = \frac1{\sqrt3}$, $\tan 45° = 1$, $\tan 60° = \sqrt3$.


## 9.3 Identities

> [!sec]- Read 9.3
> For all $\theta$: $\tan\theta = \frac{\sin\theta}{\cos\theta}$ and $\sin^2\theta + \cos^2\theta = 1$. Use them to turn an equation into one trig function.


## 9.4 Solving trig equations

> [!sec]- Read 9.4
> Find the **principal value** with the inverse function, then use symmetry (or the CAST diagram) to get every solution in the range:
> - $\sin\theta = k$: $\theta$ and $180° - \theta$;
> - $\cos\theta = k$: $\theta$ and $360° - \theta$;
> - $\tan\theta = k$: $\theta$ and $\theta + 180°$;
> then add or subtract $360°$ as needed.
>
> For $\sin 2x = k$ in $0 \le x < 360°$, solve for $2x$ in $0 \le 2x < 720°$ first, then halve. For quadratics in $\sin$ or $\cos$, factorise and reject values outside $[-1, 1]$.
>
> > [!example] Solve $2\cos^2 x = 1 + \sin x$, $0° \le x < 360°$
> > Replace $\cos^2 x = 1 - \sin^2 x$: $2\sin^2 x + \sin x - 1 = 0$, $(2\sin x - 1)(\sin x + 1) = 0$. So $\sin x = \frac12$ ($30°, 150°$) or $-1$ ($270°$).

## Key Terms

[[09 Definitions#Sine rule|sine rule]], [[09 Definitions#Cosine rule|cosine rule]], [[09 Definitions#Ambiguous case|ambiguous case]], [[09 Definitions#Principal value|principal value]], [[09 Definitions#Period|period]], [[09 Definitions#Exact value|exact value]]

## Summary

Use the sine and cosine rules and $\frac12ab\sin C$ in any triangle, know the graphs and exact values of sin, cos and tan, and solve trig equations in a range.

---
Worked problems are in [[09 Practice Questions]] and the chapter paper is [[09 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 9})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
