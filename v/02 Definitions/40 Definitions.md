---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 40
page: "defs"
tags: ["oc/ch40", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] **Defs** [[40 Equations|Eqns]] [[39 Definitions|◀ 39]] [[41 Definitions|41 ▶]]

# 40 · Definitions

> [!hero] Chapter 40: Continuity, differentiability and the mean value theorem

> [!lede]
> Chapter 40: Continuity, differentiability and the mean value theorem

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Continuous function
$f$ is continuous at $a$ if $\lim_{x\to a}f(x) = f(a)$.

### Intermediate value theorem
A continuous function on $[a, b]$ takes every value between $f(a)$ and $f(b)$.

### Extreme value theorem
A continuous function on a closed bounded interval attains a maximum and minimum.

### Differentiable
$f$ is differentiable at $a$ if $\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ exists.

### Rolle's theorem
If $f(a) = f(b)$ (with continuity and differentiability) then $f'(c) = 0$ for some $c \in (a, b)$.

### Mean value theorem
There is $c \in (a, b)$ with $f'(c) = \frac{f(b) - f(a)}{b - a}$.

### L'Hôpital's rule
For $\frac00$ or $\frac\infty\infty$ forms, $\lim\frac fg = \lim\frac{f'}{g'}$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
