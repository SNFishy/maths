---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 26
page: "simple"
tags: ["oc/ch26", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] **Simple** [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Simple Notes|◀ 25]] [[27 Simple Notes|27 ▶]]

# 26 · Projectiles (simple)

> [!lede]
> Chapter 26 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 26})
```

> [!oneline] In one sentence
> Split into horizontal (constant speed) and vertical (suvat with $g$), and use time to link them.

## What this chapter is about
A projectile is anything thrown or launched that then moves only under gravity: a ball, a stone, a long-jumper. The key idea is that horizontal and vertical motion are **independent**: the horizontal speed never changes, while the vertical motion is ordinary suvat with $a = -g$.

## The ideas in plain words
### 26.1 The model
Treat the object as a particle, ignore air resistance and spin, and take $g$ as constant. Only gravity acts once the object is released.

### 26.2 Components of the initial velocity
A launch speed $U$ at angle $\theta$ above the horizontal gives $U\cos\theta$ horizontally and $U\sin\theta$ vertically.

### 26.3 Time of flight, greatest height, range
Time of flight: when vertical displacement returns to $0$ (or to the landing height). Greatest height: when vertical velocity is $0$. Range: horizontal speed × time of flight. For level ground, range $= \frac{U^2\sin2\theta}{g}$, largest at $45°$.

### 26.4 Trajectory
Eliminating $t$ gives $y = x\tan\theta - \frac{gx^2}{2U^2\cos^2\theta}$, a parabola. Useful for "does it clear the wall?" questions.

### 26.5 Velocity at a point
Find the horizontal and vertical components at that time, then combine by Pythagoras for the speed and use $\tan$ for the direction.

## Worked example
> [!example] A ball is kicked at $20$ m/s at $30°$ above horizontal ground.
> Components: $20\cos30° = 17.32$ m/s and $20\sin30° = 10$ m/s.
> Time of flight: $0 = 10t - 4.9t^2$ gives $t = 2.04$ s. Range $= 17.32 \times 2.04 = 35.3$ m. Greatest height $= \frac{10^2}{2 \times 9.8} = 5.10$ m.

## How exams test it
- Launch from a cliff, landing below the starting height.
- Find the angle needed to hit a target, often leading to a quadratic in $\tan\theta$.
- Time for which the particle is above a given height.
- Criticise the model: air resistance would reduce the range.

## Quick summary

### Components (26.1–26.2)
- $U\cos\theta$ across, $U\sin\theta$ up; [[26 Definitions#Projectile|projectile]] model ignores air resistance.

### Key results (26.3–26.5)
- Top: vertical velocity 0. Land: $y = 0$.
- [[26 Definitions#Range|Range]] $\frac{U^2\sin2\theta}{g}$, max at 45°.
- [[26 Definitions#Trajectory|Trajectory]] is a parabola.

### Common mistakes
- Putting $g$ in the horizontal equation.
- Using total speed in the vertical suvat.

### Links to related chapters
- [[24 Simple Notes|24 · Kinematics]]: suvat.
- [[16 Simple Notes|16 · Radians and trigonometric identities]]: $\sin2\theta$ and $\sec^2\theta$.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 26})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
