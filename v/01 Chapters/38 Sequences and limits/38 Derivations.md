---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "derivations"
tags: ["oc/ch38", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] **Proofs** [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Derivations|◀ 37]] [[39 Derivations|39 ▶]]

# 38 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 38, step by step. Practise putting the steps in order in [[Build the Proof]].

## Limits are unique

> [!given] Start
> Suppose $a_n \to L$ and $a_n \to M$ with $L \ne M$; let $\varepsilon = \frac{|L - M|}{2}$.

1. Eventually $|a_n - L| < \varepsilon$ and $|a_n - M| < \varepsilon$.
2. Then $|L - M| \le |L - a_n| + |a_n - M| < 2\varepsilon = |L - M|$.
3. This is a contradiction.

> [!result] Result
> $L = M$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
