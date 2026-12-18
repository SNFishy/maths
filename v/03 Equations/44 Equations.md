---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 44
page: "eqns"
tags: ["oc/ch44", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] **Eqns** [[43 Equations|◀ 43]] [[45 Equations|45 ▶]]

# 44 · Equations

> [!hero] Chapter 44: Ordinary differential equations

> [!lede]
> Chapter 44: Ordinary differential equations

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Exactness test
$$ \frac{\partial M}{\partial y} = \frac{\partial N}{\partial x} $$
where the equation is $M\,dx + N\,dy = 0$.
Use to decide if a potential function exists.

### Variation of parameters
$$ y_p = -y_1\int\frac{y_2g}{W}dx + y_2\int\frac{y_1g}{W}dx $$
where $W = y_1y_2' - y_1'y_2$.
Use for any forcing $g(x)$.

### Linear system solution
$$ \mathbf x(t) = \sum_i c_ie^{\lambda_it}\mathbf v_i $$
where $A\mathbf v_i = \lambda_i\mathbf v_i$ are independent.
Use for $\dot{\mathbf x} = A\mathbf x$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
