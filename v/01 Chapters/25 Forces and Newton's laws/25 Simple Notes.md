---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 25
page: "simple"
tags: ["oc/ch25", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> [[25 Source Notes|Source]] **Simple** [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Simple Notes|◀ 24]] [[26 Simple Notes|26 ▶]]

# 25 · Forces and Newton's laws (simple)

> [!lede]
> Chapter 25 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 25})
```

> [!oneline] In one sentence
> Draw every force, resolve along and perpendicular to the motion, then resultant = $ma$ (or zero in equilibrium).

## What this chapter is about
Forces explain **why** things move. Newton's laws connect the forces on an object to its acceleration, and with them you can solve problems about lifts, cars towing trailers, and particles connected by strings.

## The ideas in plain words
### 25.1 Forces
The main forces are weight ($W = mg$, downwards), the normal reaction (perpendicular to a surface), tension (along a string, pulling away from the object), thrust, friction and air resistance. Always draw a clear **force diagram** first, with every force labelled.

### 25.2 Newton's laws
1st law: with no resultant force, an object stays at rest or moves at constant velocity. 2nd law: resultant force $= ma$. 3rd law: if $A$ pushes $B$, then $B$ pushes $A$ equally hard in the opposite direction. Most questions are just $F = ma$ applied carefully.

### 25.3 Resolving
When forces act at angles, split each into components along two perpendicular directions. A force $F$ at angle $\theta$ to the horizontal has components $F\cos\theta$ horizontally and $F\sin\theta$ vertically. On a slope, resolve parallel and perpendicular to the slope.

### 25.4 Connected particles
For two particles joined by a light inextensible string, they share the same acceleration and the tension is the same on both sides (over a smooth pulley). Write $F = ma$ for each particle separately, then solve together.

### 25.5 Lifts and towing
In a lift, the reaction from the floor is $R = m(g + a)$ when accelerating upwards. For a car towing a trailer, the tow bar is a tension (or a thrust when braking).

## Worked example
> [!example] Masses $3$ kg and $2$ kg hang over a smooth pulley. Find the acceleration and tension.
> $3$ kg: $3g - T = 3a$. $2$ kg: $T - 2g = 2a$. Adding: $g = 5a$, so $a = 1.96$ m/s². Then $T = 2(9.8 + 1.96) = 23.52$ N.

## How exams test it
- Connected particles on a table with a pulley, then "after the string breaks…".
- Resolving on a rough or smooth slope.
- State the modelling assumptions: light, inextensible string, smooth pulley, particle.

## Quick summary

### Forces and laws (25.1–25.2)
- [[25 Definitions#Weight|Weight]] $mg$; [[25 Definitions#Normal reaction|reaction]] perpendicular to surface.
- $F = ma$; equilibrium means $F = 0$.

### Resolving (25.3)
- Slope angle $\alpha$: $mg\sin\alpha$ along, $mg\cos\alpha$ into.

### Systems (25.4–25.5)
- Same tension both sides of a smooth pulley; one equation per particle.

### Common mistakes
- Including $ma$ as a force on the diagram.
- Taking $R = mg$ on a slope or when other forces act vertically.

### Links to related chapters
- [[27 Simple Notes|27 · Moments and friction]]: friction and rotation.
- [[24 Simple Notes|24 · Kinematics]]: using the acceleration found.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 25})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
