---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 17
page: "eqns"
tags: ["oc/ch17", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] **Eqns** [[16 Equations|◀ 16]] [[18 Equations|18 ▶]]

# 17 · Equations

> [!hero] Chapter 17: Further differentiation

> [!lede]
> Chapter 17: Further differentiation

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Chain rule
$$ \frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx} $$
where $y$ is a function of $u$ and $u$ of $x$.
Use for composite functions.

### Product rule
$$ \frac{d}{dx}(uv) = \frac{du}{dx}v + u\frac{dv}{dx} $$
where $u$, $v$ are functions of $x$.
Use for products.

### Quotient rule
$$ \frac{d}{dx}\left(\frac uv\right) = \frac{v\frac{du}{dx} - u\frac{dv}{dx}}{v^2} $$
where $v \ne 0$.
Use for fractions.

### Standard derivatives
$$ \frac{d}{dx}e^{kx} = ke^{kx}, \quad \frac{d}{dx}\ln x = \frac1x, \quad \frac{d}{dx}\sin kx = k\cos kx, \quad \frac{d}{dx}\tan x = \sec^2 x $$
where $x$ is in radians for trig.
Use as building blocks.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
