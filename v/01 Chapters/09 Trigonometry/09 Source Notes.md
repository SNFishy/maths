---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 9
page: "source"
tags: ["oc/ch09", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> **Source** [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Source Notes|◀ 8]] [[10 Source Notes|10 ▶]]

# 9 · Trigonometry

> [!lede]
> The full notes for chapter 9, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 9 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapters 9 and 10; Cambridge Pure Mathematics 1, chapter 7 (trigonometry).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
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
>
> **Which rule?** If you know a side and its opposite angle, the sine rule links them to any other pair. If you know two sides and the angle *between* them (SAS), or all three sides (SSS), use the cosine rule. Rearranged for an angle, $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$; a negative value simply means $A$ is obtuse, and the cosine rule never gives an ambiguous answer.
>
> > [!example] The ambiguous case in action
> > In triangle $ABC$, $a = 7$, $b = 9$, $A = 40°$. Sine rule: $\sin B = \frac{9\sin 40°}{7} = 0.8264$, so $B = 55.7°$ or $124.3°$. Both work, because $40° + 124.3° < 180°$. There are **two** triangles: $C = 84.3°$ or $15.7°$, giving $c = 10.8$ or $2.95$.
>
> > [!example] Bearings
> > A ship sails $12$ km on a bearing of $050°$, then $8$ km on $160°$. The angle between the legs at the turning point is $180° - 160° + 50° = 70°$, so the distance back to the start is $\sqrt{144 + 64 - 192\cos70°} = \sqrt{142.33} = 11.9$ km. Always draw north lines at every point.


## 9.2 Graphs and exact values

> [!sec]- Read 9.2
> $\sin x$ and $\cos x$ have period $360°$ and range $[-1, 1]$; $\tan x$ has period $180°$ and asymptotes at $x = 90° + 180°k$. Learn the **exact values**: $\sin 30° = \frac12$, $\sin 45° = \frac{\sqrt2}2$, $\sin 60° = \frac{\sqrt3}2$, $\cos$ the other way round, $\tan 30° = \frac1{\sqrt3}$, $\tan 45° = 1$, $\tan 60° = \sqrt3$.
>
> Exact values come from two triangles: half an equilateral triangle of side $2$ (angles $30°, 60°$; sides $1, \sqrt3, 2$) and a right-angled isosceles triangle (sides $1, 1, \sqrt2$). The **unit circle** extends trig to any angle: the point at angle $\theta$ from the positive $x$-axis is $(\cos\theta, \sin\theta)$, and $\tan\theta$ is the gradient of the radius. That gives the symmetries $\sin(180° - \theta) = \sin\theta$, $\cos(-\theta) = \cos\theta$, $\cos(180° - \theta) = -\cos\theta$, $\tan(\theta + 180°) = \tan\theta$.
>
> > [!example] Find $\cos 300°$ and $\tan 135°$ exactly
> > $300°$ is in quadrant 4 where cos is positive, reference angle $60°$: $\cos300° = \frac12$. $135°$ is in quadrant 2 where tan is negative, reference $45°$: $\tan135° = -1$.


## 9.3 Identities

> [!sec]- Read 9.3
> For all $\theta$: $\tan\theta = \frac{\sin\theta}{\cos\theta}$ and $\sin^2\theta + \cos^2\theta = 1$. Use them to turn an equation into one trig function.
>
> Both identities come straight from the unit circle: $\sin^2\theta + \cos^2\theta = 1$ is Pythagoras, and $\tan\theta = \frac{\sin\theta}{\cos\theta}$ is "rise over run". Use them to prove identities by working on one side only.
>
> > [!example] Prove that $\dfrac{1 - \cos^2\theta}{\cos\theta\tan\theta} \equiv \sin\theta$
> > LHS $= \dfrac{\sin^2\theta}{\cos\theta\cdot\frac{\sin\theta}{\cos\theta}} = \dfrac{\sin^2\theta}{\sin\theta} = \sin\theta$ = RHS. ∎
>
> > [!example] Given $\sin\theta = \frac{5}{13}$ and $\theta$ obtuse, find $\cos\theta$ and $\tan\theta$
> > $\cos^2\theta = 1 - \frac{25}{169} = \frac{144}{169}$; obtuse means cos is negative: $\cos\theta = -\frac{12}{13}$, $\tan\theta = -\frac{5}{12}$.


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
>
> **Never divide by a trig function to cancel it**: from $\sin x\cos x = \sin x$, dividing by $\sin x$ loses all the solutions of $\sin x = 0$. Factorise instead: $\sin x(\cos x - 1) = 0$.
>
> > [!example] Solve $\tan(2x - 30°) = \sqrt3$ for $0° \le x < 360°$
> > Let $u = 2x - 30°$, with $-30° \le u < 690°$. $\tan u = \sqrt3$: $u = 60°, 240°, 420°, 600°$. So $x = 45°, 135°, 225°, 315°$. Changing the interval for $u$ first is what stops solutions going missing.
>
> > [!example] Solve $3\sin x = 2\cos x$ for $0° \le x < 360°$
> > Divide by $\cos x$ (safe: $\cos x = 0$ would force $\sin x = 0$ too, impossible): $\tan x = \frac23$, $x = 33.7°$ or $213.7°$.

## Key Terms

[[09 Definitions#Sine rule|sine rule]], [[09 Definitions#Cosine rule|cosine rule]], [[09 Definitions#Ambiguous case|ambiguous case]], [[09 Definitions#Principal value|principal value]], [[09 Definitions#Period|period]], [[09 Definitions#Exact value|exact value]]

## Summary

Use the sine and cosine rules and $\frac12ab\sin C$ in any triangle, know the graphs and exact values of sin, cos and tan, and solve trig equations in a range.

---
Worked problems are in [[09 Practice Questions]] and the chapter paper is [[09 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 9})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
