---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 27
page: "source"
tags: ["oc/ch27", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 27"]]})
```

> [!tabs]
> **Source** [[27 Simple Notes|Simple]] [[27 Derivations|Proofs]] [[27 Flashcards|Flashcards]] [[27 Practice Questions|Questions]] [[27 Exam Paper|Paper]] [[27 Definitions|Defs]] [[27 Equations|Eqns]] [[26 Source Notes|◀ 26]] [[28 Source Notes|28 ▶]]

# 27 · Moments and friction

> [!lede]
> The full notes for chapter 27, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 27 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Mechanics text, with worked examples and exam links.
>
> **Read alongside:** Cambridge Mechanics (Goldie), chapters 8, 11 and 12 (friction, moments of forces, centre of mass).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 27})
```

## Contents
[[#27.1 Friction|27.1]] · [[#27.2 Friction on slopes|27.2]] · [[#27.3 Moments|27.3]] · [[#27.4 Rigid bodies in equilibrium|27.4]] · [[#27.5 Tilting and ladders|27.5]]

## 27.1 Friction

> [!sec]- Read 27.1
> Friction acts along a surface opposing (possible) motion. It takes whatever value is needed up to a maximum: $F \le \mu R$, where $\mu$ is the **coefficient of friction**. **Limiting equilibrium** means $F = \mu R$ and motion is about to happen. When sliding, $F = \mu R$.
>
> Friction is a *reactive* force: it is only as large as it needs to be. Ask first: would the body move if there were no friction? If the required friction is at most $\mu R$, it stays at rest (and friction equals the required value); if more, it slides and friction is exactly $\mu R$, acting against the motion.
>
> > [!example] Does it move?
> > A $10$ kg box on rough horizontal ground ($\mu = 0.4$) is pulled by $50$ N at $30°$ above the horizontal. $R = 10g - 50\sin30° = 73$ N, so $F_{\max} = 29.2$ N. The horizontal pull is $43.3$ N $> 29.2$ N, so it slides: $43.3 - 29.2 = 10a$, $a = 1.41$ m s⁻². Note the upward component of the pull reduces $R$ and hence the friction.


## 27.2 Friction on slopes

> [!sec]- Read 27.2
> A particle on a rough slope of angle $\alpha$ with no other forces is on the point of slipping when $\mu = \tan\alpha$. With a pulling force, find $R$ first (perpendicular), then $F = \mu R$, then $F = ma$ along the slope.
>
> > [!example] Sliding down a rough slope
> > $m = 2$, $\alpha = 30°$, $\mu = 0.2$: $R = 2g\cos30° = 16.97$, $F = 3.39$. $2g\sin30° - 3.39 = 2a$, $a = 3.20$ m s$^{-2}$.
>
> > [!example] Least force to stop sliding down
> > A $4$ kg block rests on a rough $35°$ slope with $\mu = 0.3$. Without help it slides because $\tan35° = 0.70 > 0.3$. A force $P$ up the slope that just prevents sliding has friction acting **up** the slope too: $P + 0.3R = 4g\sin35°$ with $R = 4g\cos35° = 32.1$ N, so $P = 22.5 - 9.6 = 12.9$ N. To just start it moving up, friction acts **down**: $P = 22.5 + 9.6 = 32.1$ N. Any $P$ between these keeps it at rest.


## 27.3 Moments

> [!sec]- Read 27.3
> The **moment** of a force about a point is force × perpendicular distance from the point to the line of action: $M = Fd$ (N m), clockwise or anticlockwise. For a force at angle $\theta$ to a rod at distance $d$, the moment is $Fd\sin\theta$.
>
> The moment depends on the **perpendicular** distance to the line of action, so a force at an angle has moment $F d\sin\theta$ where $d$ is the distance to its point of application. A force through the pivot has zero moment.
>
> > [!example] Centre of mass of a non-uniform rod
> > A rod $AB$ of length $3$ m rests horizontally on supports at $A$ and $B$. The reactions are $40$ N at $A$ and $80$ N at $B$. Its weight is $120$ N, acting at distance $x$ from $A$. Moments about $A$: $120x = 80 \times 3$, so $x = 2$ m.


## 27.4 Rigid bodies in equilibrium

> [!sec]- Read 27.4
> For equilibrium: resultant force zero **and** total moment about any point zero. Take moments about a point where unknown forces act to eliminate them. A uniform rod's weight acts at its midpoint (centre of mass).
>
> > [!example] Beam with a load
> > A uniform $6$ m beam of mass $20$ kg rests on supports at $C$ ($1$ m from end $A$) and $D$ ($2$ m from end $B$). A $30$ kg child stands at $B$. Moments about $C$: $R_D \times 3 = 20g \times 2 + 30g \times 5$, so $R_D = \frac{190g}{3} = 621$ N. Vertically: $R_C = 50g - R_D = -131$ N. A negative reaction is impossible, so the beam **tilts** about $D$ before the child reaches $B$. The largest distance from $D$ the child can stand: when $R_C = 0$, moments about $D$: $20g \times 1 = 30g \times d$, $d = \frac23$ m beyond $D$.


## 27.5 Tilting and ladders

> [!sec]- Read 27.5
> A beam on two supports is about to tilt about one support when the reaction at the other becomes zero. For a ladder against a smooth wall on rough ground, resolve vertically and horizontally and take moments about the foot.
>
> > [!example] Ladder
> > A uniform ladder of length $2a$ and weight $W$ rests against a smooth wall at angle $\theta$ to the horizontal ground ($\mu$ at the ground). Forces: $R$ up and $F$ towards the wall at the foot; $S$ horizontally from the wall. Vertically $R = W$; horizontally $F = S$. Moments about the foot: $S\cdot2a\sin\theta = W\cdot a\cos\theta$, so $S = \frac W2\cot\theta$. Limiting friction $F = \mu W$ gives $\tan\theta = \frac{1}{2\mu}$: the least angle before slipping. With $\mu = 0.4$, $\theta \ge 51.3°$.

## Key Terms

[[27 Definitions#Friction|friction]], [[27 Definitions#Coefficient of friction|coefficient of friction]], [[27 Definitions#Limiting equilibrium|limiting equilibrium]], [[27 Definitions#Moment|moment]], [[27 Definitions#Rigid body|rigid body]], [[27 Definitions#Centre of mass|centre of mass]], [[27 Definitions#Uniform rod|uniform rod]]

## Summary

Friction opposes motion up to $\mu R$; moments measure turning, and a rigid body in equilibrium has zero resultant force and zero total moment.

---
Worked problems are in [[27 Practice Questions]] and the chapter paper is [[27 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 27})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 27, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
