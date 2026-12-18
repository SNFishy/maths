---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 11
page: "derivations"
tags: ["oc/ch11", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] **Proofs** [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Derivations|◀ 10]] [[12 Derivations|12 ▶]]

# 11 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 11, step by step. Practise putting the steps in order in [[Build the Proof]].

## Derivative of $x^3$ from first principles

> [!given] Start
> $f(x) = x^3$.

1. $f(x + h) = x^3 + 3x^2h + 3xh^2 + h^3$.
2. $\frac{f(x + h) - f(x)}{h} = 3x^2 + 3xh + h^2$.
3. As $h \to 0$ this tends to $3x^2$.

> [!result] Result
> $f'(x) = 3x^2$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
