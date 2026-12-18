---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 57
page: "defs"
tags: ["oc/ch57", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> [[57 Source Notes|Source]] [[57 Simple Notes|Simple]] [[57 Derivations|Proofs]] [[57 Flashcards|Flashcards]] [[57 Practice Questions|Questions]] [[57 Exam Paper|Paper]] **Defs** [[57 Equations|Eqns]] [[56 Definitions|◀ 56]] [[58 Definitions|58 ▶]]

# 57 · Definitions

> [!hero] Chapter 57: Measure and integration

> [!lede]
> Chapter 57: Measure and integration

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Sigma-algebra
A collection of subsets containing the whole set and closed under complements and countable unions.

### Measure
A countably additive function from a σ-algebra to $[0, \infty]$ with $\mu(\emptyset) = 0$.

### Lebesgue measure
The measure on $\mathbb R$ extending interval length.

### Null set
A set of measure zero.

### Almost everywhere
Except on a null set.

### Measurable function
A function with $\{f > c\}$ measurable for every $c$.

### Simple function
A finite linear combination of indicator functions of measurable sets.

### Monotone convergence theorem
If $0 \le f_n \uparrow f$ then $\int f_n \to \int f$.

### Dominated convergence theorem
If $f_n \to f$ a.e. and $|f_n| \le g$ integrable then $\int f_n \to \int f$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
