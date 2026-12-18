---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 12
page: "eqns"
tags: ["oc/ch12", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] **Eqns** [[11 Equations|◀ 11]] [[13 Equations|13 ▶]]

# 12 · Equations

> [!hero] Chapter 12: Integration

> [!lede]
> Chapter 12: Integration

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Integral of a power
$$ \int x^n\,dx = \frac{x^{n+1}}{n+1} + c $$
where $n \ne -1$.
Use it on every power term.

### Definite integral
$$ \int_a^b f(x)\,dx = F(b) - F(a) $$
where $F' = f$.
Use it to evaluate integrals with limits.

### Area between curves
$$ A = \int_a^b \big(g(x) - f(x)\big)\,dx $$
where $g \ge f$ on $[a, b]$.
Use it for the region between two curves.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
