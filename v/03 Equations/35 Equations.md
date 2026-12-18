---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 35
page: "eqns"
tags: ["oc/ch35", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] [[35 Practice Questions|Questions]] [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] **Eqns** [[34 Equations|◀ 34]] [[36 Equations|36 ▶]]

# 35 · Equations

> [!hero] Chapter 35: Further calculus

> [!lede]
> Chapter 35: Further calculus

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Inverse trig integrals
$$ \int\frac{dx}{a^2 + x^2} = \frac1a\arctan\frac xa + c, \quad \int\frac{dx}{\sqrt{a^2 - x^2}} = \arcsin\frac xa + c $$
where $a > 0$.
Use after completing the square.

### Mean value
$$ \bar f = \frac{1}{b - a}\int_a^b f(x)\,dx $$
where $a < b$.
Use for average values.

### Arc length
$$ s = \int_a^b\sqrt{1 + \left(\frac{dy}{dx}\right)^2}\,dx $$
where $y = f(x)$.
Use to find lengths of curves.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
