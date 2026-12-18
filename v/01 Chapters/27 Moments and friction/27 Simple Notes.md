---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 27
page: "simple"
tags: ["oc/ch27", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> [[27 Source Notes|Source]] **Simple** [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Simple Notes|◀ 26]] [[28 Simple Notes|28 ▶]]

# 27 · Moments and friction (simple)

> [!lede]
> Chapter 27 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 27})
```

> [!oneline] In one sentence
> Friction is at most $\mu R$; for a rigid body in equilibrium resolve both ways and take moments about a well-chosen point.

## What this chapter is about
This chapter adds two ideas to forces: **friction**, which resists sliding, and **moments**, the turning effect of a force. Together they let you work out whether a ladder slips or a beam tilts.

## The ideas in plain words
### 27.1 Friction
Friction acts along a surface, opposing motion (or the tendency to move). It can be anything up to a maximum: $F \le \mu R$. When the object is sliding, or on the point of sliding ("limiting equilibrium"), $F = \mu R$.

### 27.2 Friction on slopes
On a slope at angle $\alpha$, the reaction is $R = mg\cos\alpha$ (if no other forces push into the slope) and the weight component down the slope is $mg\sin\alpha$. Friction points **up** the slope if the object tends to slide down, and down the slope if it is being pushed up.

### 27.3 Moments
Moment $=$ force × perpendicular distance from the pivot. Choose a direction (clockwise or anticlockwise) as positive. If the force is at an angle, use only its component perpendicular to the rod.

### 27.4 Rigid bodies in equilibrium
For a body not moving or turning: the resultant force is zero **and** the total moment about **any** point is zero. Taking moments about the point where an unknown force acts removes that force from the equation.

### 27.5 Tilting and ladders
When a beam on two supports is about to tilt about one support, the reaction at the other is $0$. For a ladder against a wall, resolve horizontally and vertically, then take moments about the foot.

## Worked example
> [!example] A $5$ kg block is on the point of sliding on a rough plane inclined at $30°$. Find $\mu$.
> $R = 5g\cos30°$, friction $= 5g\sin30°$. Limiting: $\mu = \frac{\sin30°}{\cos30°} = \tan30° = 0.577$.

> [!example] A uniform $4$ m beam of weight $200$ N rests on supports at its ends. A $300$ N load is $1$ m from end $A$. Find the reactions.
> Moments about $A$: $R_B \times 4 = 200 \times 2 + 300 \times 1 = 700$, so $R_B = 175$ N and $R_A = 500 - 175 = 325$ N.

## How exams test it
- Block on a rough slope, pulled by a force at an angle (the reaction changes!).
- Ladder problems giving the least value of $\mu$ to prevent slipping.
- "On the point of tilting" beams.
- Modelling words: uniform, rigid, rough, smooth, light.

## Quick summary

### Friction (27.1–27.2)
- $F \le \mu R$; [[27 Definitions#Limiting equilibrium|limiting]] when $F = \mu R$.
- On a slope: find $R$ first.

### Moments (27.3–27.5)
- [[27 Definitions#Moment|Moment]] $= F \times$ perpendicular distance.
- Equilibrium: forces balance and moments balance.
- About to tilt: the other reaction is zero.

### Common mistakes
- Assuming $F = \mu R$ when the body is not on the point of moving.
- Using the distance along the rod for a slanted force.

### Links to related chapters
- [[25 Simple Notes|25 · Forces and Newton's laws]]: resolving.
- [[31 Simple Notes|31 · Further vectors]]: moments as vector products.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 27})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
