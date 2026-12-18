---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 49
page: "eqns"
tags: ["oc/ch49", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> [[49 Source Notes|Source]] [[49 Simple Notes|Simple]] [[49 Derivations|Proofs]] [[49 Flashcards|Flashcards]] [[49 Practice Questions|Questions]] [[49 Exam Paper|Paper]] [[49 Definitions|Defs]] **Eqns** [[48 Equations|◀ 48]] [[50 Equations|50 ▶]]

# 49 · Equations

> [!hero] Chapter 49: Complex analysis

> [!lede]
> Chapter 49: Complex analysis

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Cauchy–Riemann equations
$$ \frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x} $$
where $f = u + iv$.
Use to test holomorphy.

### Cauchy's integral formula
$$ f^{(n)}(a) = \frac{n!}{2\pi i}\oint_\gamma\frac{f(z)}{(z - a)^{n+1}}dz $$
where $f$ is holomorphic inside and on $\gamma$, $a$ inside.
Use to evaluate integrals and prove smoothness.

### Residue at a pole of order $m$
$$ \operatorname{Res}_{z=a}f = \frac{1}{(m - 1)!}\lim_{z\to a}\frac{d^{m-1}}{dz^{m-1}}\big[(z - a)^mf(z)\big] $$
where $a$ is a pole of order $m$.
Use to compute residues.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
