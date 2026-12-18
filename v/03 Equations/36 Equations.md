---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 36
page: "eqns"
tags: ["oc/ch36", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] [[36 Practice Questions|Questions]] [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] **Eqns** [[35 Equations|◀ 35]] [[37 Equations|37 ▶]]

# 36 · Equations

> [!hero] Chapter 36: Differential equations

> [!lede]
> Chapter 36: Differential equations

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Integrating factor
$$ \frac{dy}{dx} + Py = Q \Rightarrow \frac{d}{dx}\left(ye^{\int P\,dx}\right) = Qe^{\int P\,dx} $$
where $P$, $Q$ are functions of $x$.
Use for first-order linear equations.

### Complex roots solution
$$ m = p \pm qi \Rightarrow y = e^{pt}(A\cos qt + B\sin qt) $$
where $p$, $q$ are real.
Use for oscillatory solutions.

### Simple harmonic motion
$$ \ddot x = -\omega^2x \Rightarrow x = A\cos\omega t + B\sin\omega t, \quad T = \frac{2\pi}{\omega} $$
where $\omega > 0$.
Use for undamped oscillations.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
