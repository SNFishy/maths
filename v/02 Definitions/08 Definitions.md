---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 8
page: "defs"
tags: ["oc/ch08", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] **Defs** [[08 Equations|Eqns]] [[07 Definitions|◀ 7]] [[09 Definitions|9 ▶]]

# 8 · Definitions

> [!hero] Chapter 8: The binomial expansion

> [!lede]
> Chapter 8: The binomial expansion

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Factorial
$n! = n \times (n-1) \times \cdots \times 1$, with $0! = 1$.

### Binomial coefficient
$\binom nr = \frac{n!}{r!(n-r)!}$, the number of ways to choose $r$ from $n$ and the coefficient in $(a+b)^n$.

### Pascal's triangle
A triangle of numbers where each entry is the sum of the two above; row $n$ gives the coefficients of $(a + b)^n$.

### General term
The term $\binom nr a^{n-r}b^r$ of the expansion of $(a + b)^n$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
