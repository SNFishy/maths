---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 62
page: "defs"
tags: ["oc/ch62", "oc/definitions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> [[62 Source Notes|Source]] [[62 Simple Notes|Simple]] [[62 Derivations|Proofs]] [[62 Flashcards|Flashcards]] [[62 Practice Questions|Questions]] [[62 Exam Paper|Paper]] **Defs** [[62 Equations|Eqns]] [[61 Definitions|◀ 61]]

# 62 · Definitions

> [!hero] Chapter 62: Markov chains and stochastic processes

> [!lede]
> Chapter 62: Markov chains and stochastic processes

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Markov property
The future is independent of the past given the present.

### Transition matrix
The matrix $P$ with $p_{ij} = P(X_{n+1} = j\mid X_n = i)$.

### Communicating class
A maximal set of states each accessible from the others.

### Irreducible chain
A chain with a single communicating class.

### Recurrent state
A state the chain returns to with probability 1.

### Transient state
A state with return probability less than 1.

### Period
$\gcd\{n \ge 1 : p_{ii}^{(n)} > 0\}$.

### Stationary distribution
A distribution $\boldsymbol\pi$ with $\boldsymbol\pi P = \boldsymbol\pi$.

### Poisson process
A counting process with independent Poisson increments and exponential gaps.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
