---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 26
page: "source"
tags: ["oc/ch26", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> **Source** [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Source Notes|◀ 25]] [[27 Source Notes|27 ▶]]

# 26 · Projectiles

> [!lede]
> The full notes for chapter 26, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 26 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Mechanics text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 26})
```

## Contents
[[#26.1 The model|26.1]] · [[#26.2 Components of the initial velocity|26.2]] · [[#26.3 Time of flight, greatest height, range|26.3]] · [[#26.4 Trajectory|26.4]] · [[#26.5 Velocity at a point|26.5]]

## 26.1 The model

> [!sec]- Read 26.1
> A **projectile** is a particle moving under gravity alone (no air resistance, no spin). Horizontal acceleration is 0; vertical acceleration is $g$ downwards. The two directions are linked only by time $t$.


## 26.2 Components of the initial velocity

> [!sec]- Read 26.2
> Launched at speed $U$ and angle $\theta$ above the horizontal: horizontal $U\cos\theta$, vertical $U\sin\theta$. Then $x = Ut\cos\theta$, $y = Ut\sin\theta - \frac12gt^2$.


## 26.3 Time of flight, greatest height, range

> [!sec]- Read 26.3
> On level ground: time of flight $T = \frac{2U\sin\theta}{g}$; greatest height $H = \frac{U^2\sin^2\theta}{2g}$ (when vertical velocity is 0); range $R = \frac{U^2\sin2\theta}{g}$, maximal at $\theta = 45°$.
>
> > [!example] $U = 20$ m s$^{-1}$, $\theta = 30°$
> > Vertical $10$, horizontal $10\sqrt3$. Flight time $\frac{20}{9.8} = 2.04$ s, range $10\sqrt3\times2.04 = 35.3$ m.


## 26.4 Trajectory

> [!sec]- Read 26.4
> Eliminating $t$: $y = x\tan\theta - \frac{gx^2}{2U^2\cos^2\theta} = x\tan\theta - \frac{gx^2}{2U^2}(1 + \tan^2\theta)$. This is a parabola. Given a target point, this is a quadratic in $\tan\theta$, usually giving two launch angles.


## 26.5 Velocity at a point

> [!sec]- Read 26.5
> At time $t$ the velocity is $(U\cos\theta, U\sin\theta - gt)$; its magnitude is the speed and $\tan^{-1}\frac{v_y}{v_x}$ its direction.

## Key Terms

[[26 Definitions#Projectile|projectile]], [[26 Definitions#Time of flight|time of flight]], [[26 Definitions#Greatest height|greatest height]], [[26 Definitions#Range|range]], [[26 Definitions#Trajectory|trajectory]], [[26 Definitions#Angle of projection|angle of projection]]

## Summary

Treat horizontal and vertical motion separately: constant horizontal velocity, constant downward acceleration $g$.

---
Worked problems are in [[26 Practice Questions]] and the chapter paper is [[26 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 26})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
