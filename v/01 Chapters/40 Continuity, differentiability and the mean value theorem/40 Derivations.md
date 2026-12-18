---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "derivations"
tags: ["oc/ch40", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] **Proofs** [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Derivations|◀ 39]] [[41 Derivations|41 ▶]]

# 40 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 40, step by step. Practise putting the steps in order in [[Build the Proof]].

## The MVT from Rolle's theorem

> [!given] Start
> Let $m = \frac{f(b) - f(a)}{b - a}$ and $g(x) = f(x) - m(x - a)$.

1. $g$ is continuous on $[a, b]$ and differentiable on $(a, b)$.
2. $g(a) = f(a)$ and $g(b) = f(b) - (f(b) - f(a)) = f(a)$.
3. By Rolle, $g'(c) = 0$ for some $c$, i.e. $f'(c) - m = 0$.

> [!result] Result
> $f'(c) = \frac{f(b) - f(a)}{b - a}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
