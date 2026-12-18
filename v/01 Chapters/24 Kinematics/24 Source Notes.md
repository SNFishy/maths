---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 24
page: "source"
tags: ["oc/ch24", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 24"]]})
```

> [!tabs]
> **Source** [[24 Simple Notes|Simple]] [[24 Derivations|Proofs]] [[24 Flashcards|Flashcards]] [[24 Practice Questions|Questions]] [[24 Exam Paper|Paper]] [[24 Definitions|Defs]] [[24 Equations|Eqns]] [[23 Source Notes|◀ 23]] [[25 Source Notes|25 ▶]]

# 24 · Kinematics

> [!lede]
> The full notes for chapter 24, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 24 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Mechanics text, with worked examples and exam links.
>
> **Read alongside:** Cambridge Mechanics (Goldie), chapters 1, 2 and 7 (motion in a line, the constant acceleration formulae, general motion).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 24})
```

## Contents
[[#24.1 Quantities and units|24.1]] · [[#24.2 Graphs|24.2]] · [[#24.3 Constant acceleration (suvat)|24.3]] · [[#24.4 Vertical motion under gravity|24.4]] · [[#24.5 Variable acceleration|24.5]]

## 24.1 Quantities and units

> [!sec]- Read 24.1
> **Displacement** $s$ (m) is position relative to an origin; **velocity** $v$ (m s$^{-1}$) is the rate of change of displacement; **acceleration** $a$ (m s$^{-2}$) is the rate of change of velocity. Distance and speed are their magnitudes.
>
> Distance is how far you travel; displacement is where you end up relative to the start, with a sign. Speed is the magnitude of velocity. Average velocity is total displacement over total time; average speed is total distance over total time.
>
> > [!example] There and back
> > A cyclist rides $6$ km east in $20$ minutes then $2$ km west in $10$ minutes. Distance $8$ km, displacement $4$ km east. Average speed $16$ km h⁻¹; average velocity $8$ km h⁻¹ east.


## 24.2 Graphs

> [!sec]- Read 24.2
> On a displacement–time graph the gradient is velocity. On a velocity–time graph the gradient is acceleration and the **area** under the graph is displacement (area below the axis counts as negative displacement).
>
> > [!example] A train journey
> > A train accelerates uniformly from rest to $20$ m s⁻¹ in $40$ s, travels at that speed for $T$ s, then decelerates uniformly to rest in $50$ s. The total distance is $5$ km. The $v$–$t$ graph is a trapezium: $\frac12(T + 90 + T)\times20 = 5000$, so $2T + 90 = 500$ and $T = 205$ s. Acceleration $0.5$ m s⁻², deceleration $0.4$ m s⁻².


## 24.3 Constant acceleration (suvat)

> [!sec]- Read 24.3
> $v = u + at$, $s = ut + \frac12at^2$, $s = \frac12(u + v)t$, $v^2 = u^2 + 2as$, $s = vt - \frac12at^2$. Pick the equation that omits the variable you neither know nor want. Choose a positive direction and stick to it.
>
> > [!example] Ball thrown up at 14 m s$^{-1}$
> > With $g = 9.8$, at the top $v = 0$: $0 = 14^2 - 2(9.8)s \Rightarrow s = 10$ m. Time to top $t = \frac{14}{9.8} = 1.43$ s.
>
> **Where the suvat equations come from**: constant $a$ means the $v$–$t$ graph is a straight line. Its gradient gives $v = u + at$; the area under it (a trapezium) gives $s = \frac12(u + v)t$; eliminating $v$ or $t$ gives the others.
>
> > [!example] Two particles
> > $P$ starts from rest at $O$ with acceleration $2$ m s⁻². Three seconds later $Q$ passes $O$ moving at $15$ m s⁻¹ in the same direction with constant velocity. At time $t$ after $P$ starts: $s_P = t^2$, $s_Q = 15(t - 3)$. They meet when $t^2 = 15t - 45$, i.e. $t^2 - 15t + 45 = 0$, $t = 4.15$ s or $10.85$ s: $Q$ overtakes $P$, then $P$ catches up again.


## 24.4 Vertical motion under gravity

> [!sec]- Read 24.4
> Free fall has $a = g = 9.8$ m s$^{-2}$ downwards (ignoring air resistance). Taking up as positive, $a = -9.8$.
>
> > [!example] A stone thrown downwards from a cliff
> > Thrown down at $4$ m s⁻¹ from $45$ m above the sea. Taking down as positive: $45 = 4t + 4.9t^2 \Rightarrow 4.9t^2 + 4t - 45 = 0$, $t = 2.65$ s. Speed on impact: $v^2 = 16 + 2(9.8)(45) = 898$, $v = 30.0$ m s⁻¹.
>
> Modelling assumptions: the object is a particle, air resistance is negligible, $g$ is constant. Real answers would differ for light or fast objects.


## 24.5 Variable acceleration

> [!sec]- Read 24.5
> $v = \frac{ds}{dt}$, $a = \frac{dv}{dt} = \frac{d^2s}{dt^2}$; reverse with $s = \int v\,dt$ and $v = \int a\,dt$, using initial conditions for constants. **suvat does not apply** when acceleration varies. In 2D, use vectors: $\mathbf r$, $\mathbf v = \dot{\mathbf r}$, $\mathbf a = \dot{\mathbf v}$.
>
> > [!example] Variable acceleration
> > $v = 3t^2 - 12t + 9$ m s⁻¹. At rest when $3(t - 1)(t - 3) = 0$: $t = 1, 3$. Acceleration $a = 6t - 12$. Displacement from $t = 0$ to $3$: $\int_0^3 v\,dt = [t^3 - 6t^2 + 9t]_0^3 = 0$. But the **distance** is $\int_0^1v\,dt + \left|\int_1^3v\,dt\right| = 4 + 4 = 8$ m, because the particle reverses at $t = 1$. Always check for a change of direction before finding distance.

## Key Terms

[[24 Definitions#Displacement|displacement]], [[24 Definitions#Velocity|velocity]], [[24 Definitions#Acceleration|acceleration]], [[24 Definitions#Speed|speed]], [[24 Definitions#suvat equations|suvat equations]], [[24 Definitions#Particle|particle]]

## Summary

Describe motion with displacement, velocity and acceleration; use suvat for constant acceleration and calculus otherwise.

---
Worked problems are in [[24 Practice Questions]] and the chapter paper is [[24 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 24})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 24, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
