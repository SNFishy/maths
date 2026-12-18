---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 25
page: "source"
tags: ["oc/ch25", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 25"]]})
```

> [!tabs]
> **Source** [[25 Simple Notes|Simple]] [[25 Derivations|Proofs]] [[25 Flashcards|Flashcards]] [[25 Practice Questions|Questions]] [[25 Exam Paper|Paper]] [[25 Definitions|Defs]] [[25 Equations|Eqns]] [[24 Source Notes|◀ 24]] [[26 Source Notes|26 ▶]]

# 25 · Forces and Newton's laws

> [!lede]
> The full notes for chapter 25, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 25 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Mechanics text, with worked examples and exam links.
>
> **Read alongside:** Cambridge Mechanics (Goldie), chapters 3, 4 and 6 (forces and Newton's laws, applying the second law along a line, forces in equilibrium).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 25})
```

## Contents
[[#25.1 Forces|25.1]] · [[#25.2 Newton's laws|25.2]] · [[#25.3 Resolving|25.3]] · [[#25.4 Connected particles|25.4]] · [[#25.5 Lifts and towing|25.5]]

## 25.1 Forces

> [!sec]- Read 25.1
> Common forces: **weight** $W = mg$ (down), **normal reaction** $R$ (perpendicular to a surface), **tension** $T$ (along a string, pulling), **thrust** (in a rod, pushing), **friction** (along a surface, opposing motion) and resistances. Model assumptions: particle, light inextensible string, smooth pulley, smooth or rough surface.
>
> Modelling words carry physics: a **light** string has no mass (so the tension is the same all along it); **inextensible** means connected particles share the same speed and acceleration; a **smooth** surface or pulley has no friction; a **particle** has mass but no size (no rotation, all forces act at one point). Always draw a force diagram with every force labelled, and a separate arrow for the acceleration.


## 25.2 Newton's laws

> [!sec]- Read 25.2
> 1. A body stays at rest or moves with constant velocity unless a resultant force acts.
> 2. $\mathbf F = m\mathbf a$: resultant force equals mass times acceleration.
> 3. If $A$ exerts a force on $B$, $B$ exerts an equal and opposite force on $A$.
>
> **Equilibrium** means resultant force zero.
>
> Newton's second law in vector form, $\mathbf F = m\mathbf a$, means each component balances separately.
>
> > [!example] Find the acceleration
> > Forces $(4\mathbf i - 2\mathbf j)$ N and $(2\mathbf i + 10\mathbf j)$ N act on a $2$ kg particle. Resultant $(6\mathbf i + 8\mathbf j)$ N, so $\mathbf a = (3\mathbf i + 4\mathbf j)$ m s⁻², magnitude $5$ m s⁻². From rest, after $4$ s its velocity is $(12\mathbf i + 16\mathbf j)$ m s⁻¹.


## 25.3 Resolving

> [!sec]- Read 25.3
> Split each force into components along convenient perpendicular directions: a force $F$ at angle $\theta$ to a direction has component $F\cos\theta$ along it and $F\sin\theta$ perpendicular. On a slope of angle $\alpha$, weight has $mg\sin\alpha$ down the slope and $mg\cos\alpha$ into it.
>
> Choose axes to minimise work: along and perpendicular to a slope, or horizontal and vertical. On a slope of angle $\alpha$, weight resolves into $mg\sin\alpha$ down the slope and $mg\cos\alpha$ into it.
>
> > [!example] A particle held on a smooth slope
> > A $5$ kg particle rests on a smooth $30°$ slope, held by a horizontal force $P$. Along the slope: $P\cos30° = 5g\sin30°$, so $P = 5g\tan30° = 28.3$ N. Perpendicular: $R = 5g\cos30° + P\sin30° = 42.4 + 14.1 = 56.6$ N.
>
> > [!example] Three forces in equilibrium
> > A $4$ kg mass hangs from two strings at $30°$ and $60°$ to the horizontal. Horizontally $T_1\cos30° = T_2\cos60°$; vertically $T_1\sin30° + T_2\sin60° = 4g$. So $T_2 = \sqrt3T_1$ and $\frac12T_1 + \frac32T_1 = 4g$: $T_1 = 2g = 19.6$ N, $T_2 = 33.9$ N. (A triangle of forces with Lami's theorem gives the same.)


## 25.4 Connected particles

> [!sec]- Read 25.4
> For particles joined by a light inextensible string, tension is the same throughout and the accelerations are equal in magnitude. Write $F = ma$ for each particle separately, or for the whole system (internal tension cancels).
>
> > [!example] Masses 3 kg and 2 kg over a smooth pulley
> > $3g - T = 3a$, $T - 2g = 2a$. Add: $g = 5a$, $a = 1.96$ m s$^{-2}$, $T = 23.52$ N.
>
> > [!example] Pulley over a table edge
> > $A$ ($3$ kg) is on a smooth table, joined by a string over a smooth pulley at the edge to $B$ ($2$ kg) hanging freely. For $B$: $2g - T = 2a$. For $A$: $T = 3a$. Adding: $2g = 5a$, $a = 3.92$ m s⁻², $T = 11.8$ N. The force on the pulley is the resultant of two tensions at right angles: $T\sqrt2 = 16.6$ N at $45°$.
>
> When the string breaks or the hanging particle hits the ground, the tension disappears: start a new stage with the speed at that moment.


## 25.5 Lifts and towing

> [!sec]- Read 25.5
> A person in a lift accelerating upwards: $R - mg = ma$ so $R > mg$. A car towing a trailer: the tow bar tension accelerates the trailer.
>
> > [!example] Car and trailer
> > A $1200$ kg car tows a $400$ kg trailer. Resistances are $300$ N on the car and $100$ N on the trailer; the driving force is $2000$ N. Whole system: $2000 - 400 = 1600a$, $a = 1$ m s⁻². Trailer alone: $T - 100 = 400$, $T = 500$ N. When braking, the tow bar may be in **thrust** (pushing): a negative $T$ in your working means that.
>
> > [!example] Lift
> > A $70$ kg person stands in a lift decelerating at $1.2$ m s⁻² while moving upwards. Taking up as positive, $a = -1.2$: $R - 70g = 70(-1.2)$, $R = 602$ N, less than their weight; they feel lighter.

## Key Terms

[[25 Definitions#Weight|weight]], [[25 Definitions#Normal reaction|normal reaction]], [[25 Definitions#Tension|tension]], [[25 Definitions#Resultant force|resultant force]], [[25 Definitions#Equilibrium|equilibrium]], [[25 Definitions#Newton's second law|newton's second law]], [[25 Definitions#Newton's third law|newton's third law]], [[25 Definitions#Light inextensible string|light inextensible string]]

## Summary

Draw a force diagram, resolve, and apply $F = ma$ to particles, connected particles and pulleys.

---
Worked problems are in [[25 Practice Questions]] and the chapter paper is [[25 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 25})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 25, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
