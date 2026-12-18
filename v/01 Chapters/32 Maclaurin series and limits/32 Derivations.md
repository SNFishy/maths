---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "derivations"
tags: ["oc/ch32", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] **Proofs** [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Derivations|◀ 31]] [[33 Derivations|33 ▶]]

# 32 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 32, step by step. Practise putting the steps in order in [[Build the Proof]].

## Maclaurin series for $\cos x$

> [!given] Start
> $f(x) = \cos x$.

1. $f(0) = 1$, $f'(0) = -\sin0 = 0$, $f''(0) = -\cos0 = -1$.
2. $f'''(0) = \sin0 = 0$, $f^{(4)}(0) = \cos0 = 1$, and the pattern repeats.
3. Substitute into $\sum\frac{f^{(r)}(0)}{r!}x^r$.

> [!result] Result
> $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
