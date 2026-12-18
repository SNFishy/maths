---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 19
page: "eqns"
tags: ["oc/ch19", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] [[19 Practice Questions|Questions]] [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] **Eqns** [[18 Equations|◀ 18]] [[20 Equations|20 ▶]]

# 19 · Equations

> [!hero] Chapter 19: Parametric equations and numerical methods

> [!lede]
> Chapter 19: Parametric equations and numerical methods

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Parametric derivative
$$ \frac{dy}{dx} = \frac{dy/dt}{dx/dt} $$
where $\frac{dx}{dt} \ne 0$.
Use to find gradients of parametric curves.

### Newton–Raphson
$$ x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)} $$
where $f'(x_n) \ne 0$.
Use to approximate a root quickly.

### Trapezium rule
$$ \int_a^b y\,dx \approx \frac h2\Big[y_0 + 2(y_1 + \cdots + y_{n-1}) + y_n\Big] $$
where $h = \frac{b - a}{n}$.
Use to estimate integrals.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
