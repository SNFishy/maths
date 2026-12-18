---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 9
page: "simple"
tags: ["oc/ch09", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] **Simple** [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] [[09 Practice Questions|Questions]] [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Simple Notes|◀ 8]] [[10 Simple Notes|10 ▶]]

# 9 · Trigonometry (simple)

> [!lede]
> Chapter 9 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 9})
```

> [!oneline] In one sentence
> Sine rule for side–angle pairs, cosine rule for SAS or SSS, and trig equations solved with a principal value plus the symmetry of the graph.

## What this chapter is about
Trigonometry links angles to lengths. At A-level it grows from right-angled triangles to **any** triangle, then to graphs of $\sin$, $\cos$ and $\tan$ and to solving equations with more than one answer.

## The ideas in plain words
### 9.1 Sine rule, cosine rule and area
For any triangle, the **sine rule** $\frac{a}{\sin A} = \frac{b}{\sin B}$ is used when you know a side and its opposite angle. The **cosine rule** $a^2 = b^2 + c^2 - 2bc\cos A$ is used with two sides and the angle between them, or all three sides. Area $= \frac12 ab\sin C$. Watch for the **ambiguous case**: the sine rule can give an angle $\theta$ or $180° - \theta$.

### 9.2 Graphs and exact values
$\sin x$ and $\cos x$ are waves between $-1$ and $1$ repeating every $360°$; $\tan x$ repeats every $180°$ with asymptotes at $90°, 270°, \dots$ Learn the exact values for $30°, 45°, 60°$ from the two special triangles.

### 9.3 Identities
Two identities are true for every angle: $\tan x = \frac{\sin x}{\cos x}$ and $\sin^2 x + \cos^2 x = 1$. Use them to turn an equation into one trig function only.

### 9.4 Solving trig equations
Your calculator gives **one** answer. Use the graph (or symmetry) to find all the others in the range: for $\sin$, the second is $180° - \alpha$; for $\cos$, $360° - \alpha$; for $\tan$, add $180°$. If the angle is $2x$, double the range first, solve, then halve.

## Worked example
> [!example] Solve $\sin 2x = 0.5$ for $0° \le x < 360°$
> Let $u = 2x$, with $0° \le u < 720°$. $\sin u = 0.5$ gives $u = 30°, 150°, 390°, 510°$.
> So $x = 15°, 75°, 195°, 255°$.

> [!example] Solve $2\cos^2 x = 1 + \sin x$ for $0° \le x < 360°$
> Replace $\cos^2 x$ with $1 - \sin^2 x$: $2 - 2\sin^2 x = 1 + \sin x$, so $2\sin^2 x + \sin x - 1 = 0$, i.e. $(2\sin x - 1)(\sin x + 1) = 0$.
> $\sin x = \frac12$: $x = 30°, 150°$. $\sin x = -1$: $x = 270°$.

## How exams test it
- A triangle problem with bearings, using both rules and the area formula.
- "Show that the equation can be written as…" followed by "hence solve".
- Losing solutions: always check you have found every answer in the range.

## Quick summary

### Triangles (9.1)
- [[09 Definitions#Sine rule|Sine rule]], [[09 Definitions#Cosine rule|cosine rule]], area $\frac12ab\sin C$.
- Watch the [[09 Definitions#Ambiguous case|ambiguous case]].

### Equations (9.2–9.4)
- $\sin^2 + \cos^2 = 1$, $\tan = \sin/\cos$.
- [[09 Definitions#Principal value|Principal value]] then use symmetry; widen the range for $\sin 2x$.

### Common mistakes
- Dividing by $\sin x$ and losing $\sin x = 0$ solutions.
- Calculator in radians when the question is in degrees.

### Links to related chapters
- [[16 Simple Notes|16 · Radians and trigonometric identities]]: compound angles, $R\sin(x + \alpha)$.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 9})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 9, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
