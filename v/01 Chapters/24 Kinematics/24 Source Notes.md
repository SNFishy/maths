---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "source"
tags: ["oc/ch24", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> **Source** [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Source Notes|◀ 23]] [[25 Source Notes|25 ▶]]

# 24 · Kinematics

> [!lede]
> The full notes for chapter 24, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 24 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Mechanics text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 24})
```

## Contents
[[#24.1 Quantities and units|24.1]] · [[#24.2 Graphs|24.2]] · [[#24.3 Constant acceleration (suvat)|24.3]] · [[#24.4 Vertical motion under gravity|24.4]] · [[#24.5 Variable acceleration|24.5]]

## 24.1 Quantities and units

> [!sec]- Read 24.1
> **Displacement** $s$ (m) is position relative to an origin; **velocity** $v$ (m s$^{-1}$) is the rate of change of displacement; **acceleration** $a$ (m s$^{-2}$) is the rate of change of velocity. Distance and speed are their magnitudes.


## 24.2 Graphs

> [!sec]- Read 24.2
> On a displacement–time graph the gradient is velocity. On a velocity–time graph the gradient is acceleration and the **area** under the graph is displacement (area below the axis counts as negative displacement).


## 24.3 Constant acceleration (suvat)

> [!sec]- Read 24.3
> $v = u + at$, $s = ut + \frac12at^2$, $s = \frac12(u + v)t$, $v^2 = u^2 + 2as$, $s = vt - \frac12at^2$. Pick the equation that omits the variable you neither know nor want. Choose a positive direction and stick to it.
>
> > [!example] Ball thrown up at 14 m s$^{-1}$
> > With $g = 9.8$, at the top $v = 0$: $0 = 14^2 - 2(9.8)s \Rightarrow s = 10$ m. Time to top $t = \frac{14}{9.8} = 1.43$ s.


## 24.4 Vertical motion under gravity

> [!sec]- Read 24.4
> Free fall has $a = g = 9.8$ m s$^{-2}$ downwards (ignoring air resistance). Taking up as positive, $a = -9.8$.


## 24.5 Variable acceleration

> [!sec]- Read 24.5
> $v = \frac{ds}{dt}$, $a = \frac{dv}{dt} = \frac{d^2s}{dt^2}$; reverse with $s = \int v\,dt$ and $v = \int a\,dt$, using initial conditions for constants. **suvat does not apply** when acceleration varies. In 2D, use vectors: $\mathbf r$, $\mathbf v = \dot{\mathbf r}$, $\mathbf a = \dot{\mathbf v}$.

## Key Terms

[[24 Definitions#Displacement|displacement]], [[24 Definitions#Velocity|velocity]], [[24 Definitions#Acceleration|acceleration]], [[24 Definitions#Speed|speed]], [[24 Definitions#suvat equations|suvat equations]], [[24 Definitions#Particle|particle]]

## Summary

Describe motion with displacement, velocity and acceleration; use suvat for constant acceleration and calculus otherwise.

---
Worked problems are in [[24 Practice Questions]] and the chapter paper is [[24 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 24})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
