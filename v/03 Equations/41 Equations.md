---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 41
page: "eqns"
tags: ["oc/ch41", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] **Eqns** [[40 Equations|◀ 40]] [[42 Equations|42 ▶]]

# 41 · Equations

> [!hero] Chapter 41: Integration techniques and applications

> [!lede]
> Chapter 41: Integration techniques and applications

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Fundamental theorem of calculus
$$ \frac{d}{dx}\int_a^xf(t)\,dt = f(x) $$
where $f$ is continuous.
Use to differentiate integrals with variable limits.

### Simpson's rule
$$ \int_a^bf\,dx \approx \frac h3\Big[y_0 + 4(y_1 + y_3 + \cdots) + 2(y_2 + y_4 + \cdots) + y_n\Big] $$
where $n$ is even and $h = \frac{b - a}{n}$.
Use for accurate numerical integrals.

### $p$-integrals
$$ \int_1^\infty\frac{dx}{x^p} = \frac{1}{p - 1}\ (p > 1), \qquad \int_0^1\frac{dx}{x^p} = \frac{1}{1 - p}\ (p < 1) $$
where otherwise the integrals diverge.
Use as comparison benchmarks.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
