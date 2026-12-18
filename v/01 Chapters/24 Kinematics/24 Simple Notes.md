---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "simple"
tags: ["oc/ch24", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> [[24 Source Notes|Source]] **Simple** [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Simple Notes|◀ 23]] [[25 Simple Notes|25 ▶]]

# 24 · Kinematics (simple)

> [!lede]
> Chapter 24 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 24})
```

> [!oneline] In one sentence
> Gradients turn displacement into velocity into acceleration; areas and integrals go back; suvat only when acceleration is constant.

## What this chapter is about
Kinematics describes motion: where something is, how fast it is going and how its speed changes. It ignores **why** it moves (that is forces, chapter 25).

## The ideas in plain words
### 24.1 Quantities and units
Displacement, velocity and acceleration are vectors (they have a direction); distance and speed are their sizes. Use SI units: metres, seconds, m/s, m/s². Pick a positive direction at the start and stick to it.

### 24.2 Graphs
On a displacement–time graph, the gradient is velocity. On a velocity–time graph, the gradient is acceleration and the **area** under the graph is displacement. Many questions are just areas of trapeziums.

### 24.3 Constant acceleration
The **suvat** equations hold when acceleration is constant: $v = u + at$, $s = ut + \frac12at^2$, $v^2 = u^2 + 2as$, $s = \frac12(u + v)t$, $s = vt - \frac12at^2$. List the five letters, mark the three you know and the one you want, and pick the equation without the fifth.

### 24.4 Vertical motion under gravity
Objects in free fall have acceleration $g = 9.8$ m/s² downwards. At the highest point the velocity is $0$. If "up" is positive, $a = -9.8$.

### 24.5 Variable acceleration
When acceleration is not constant, use calculus: $v = \frac{ds}{dt}$, $a = \frac{dv}{dt}$, and integrate to go the other way ($s = \int v\,dt$), using given conditions to find constants.

## Worked example
> [!example] A ball is thrown up at $14$ m/s. How high does it go and when does it land?
> Top: $v^2 = u^2 + 2as$ gives $0 = 196 - 19.6s$, so $s = 10$ m. Landing: $0 = 14t - 4.9t^2$ gives $t = \frac{14}{4.9} = 2.86$ s.

> [!example] $v = 3t^2 - 12t$. When is the particle at rest, and how far does it travel in the first $4$ s?
> $3t(t - 4) = 0$ gives $t = 0, 4$. $s = t^3 - 6t^2$, so $s(4) = 64 - 96 = -32$. It moves backwards the whole time, so the distance is $32$ m.

## How exams test it
- Sketch a velocity–time graph, then use areas to find an unknown time.
- Two particles meeting: set their displacements equal.
- Variable acceleration needing differentiation and integration, with the distance–displacement difference.

## Quick summary

### Graphs (24.1–24.2)
- $v$–$t$ gradient = acceleration, area = displacement.

### suvat (24.3–24.4)
- Five [[24 Definitions#suvat equations|suvat]] equations; pick the one missing the unwanted variable.
- Gravity: $g = 9.8$ m s$^{-2}$ down.

### Calculus (24.5)
- Differentiate $s \to v \to a$; integrate back with constants.

### Common mistakes
- Using suvat with variable acceleration.
- Mixing up signs for up and down.

### Links to related chapters
- [[26 Simple Notes|26 · Projectiles]]: suvat in two dimensions.
- [[25 Simple Notes|25 · Forces and Newton's laws]]: where acceleration comes from.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 24})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
