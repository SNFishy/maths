---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 55
page: "derivations"
tags: ["oc/ch55", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] [[55 Simple Notes|Simple]] **Proofs** [[55 Flashcards|Flashcards]] [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Derivations|◀ 54]] [[56 Derivations|56 ▶]]

# 55 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 55, step by step. Practise putting the steps in order in [[Build the Proof]].

## Newton's method converges quadratically

> [!given] Start
> Let $e_n = x_n - \alpha$ and expand $f(x_n) = f'(\alpha)e_n + \frac12f''(\alpha)e_n^2 + \cdots$.

1. Also $f'(x_n) = f'(\alpha) + f''(\alpha)e_n + \cdots$.
2. Then $e_{n+1} = e_n - \frac{f(x_n)}{f'(x_n)} = e_n - e_n\frac{1 + \frac{f''}{2f'}e_n}{1 + \frac{f''}{f'}e_n} + \cdots$.
3. Expanding, the first-order terms cancel and $e_{n+1} \approx \frac{f''(\alpha)}{2f'(\alpha)}e_n^2$.

> [!result] Result
> Newton's method has order 2 at a simple root.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
