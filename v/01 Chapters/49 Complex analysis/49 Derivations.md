---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 49
page: "derivations"
tags: ["oc/ch49", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> [[49 Source Notes|Source]] [[49 Simple Notes|Simple]] **Proofs** [[49 Flashcards|Flashcards]] [[49 Practice Questions|Questions]] [[49 Exam Paper|Paper]] [[49 Definitions|Defs]] [[49 Equations|Eqns]] [[48 Derivations|◀ 48]] [[50 Derivations|50 ▶]]

# 49 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 49, step by step. Practise putting the steps in order in [[Build the Proof]].

## $\oint_{\lvert z\rvert=r}\frac{dz}{z} = 2\pi i$

> [!given] Start
> Parametrise $z = re^{it}$, $0 \le t \le 2\pi$.

1. Then $dz = ire^{it}dt$.
2. The integrand becomes $\frac{ire^{it}}{re^{it}} = i$.
3. Integrate: $\int_0^{2\pi}i\,dt$.

> [!result] Result
> $\oint\frac{dz}{z} = 2\pi i$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
