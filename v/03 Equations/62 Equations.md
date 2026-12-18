---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 62
page: "eqns"
tags: ["oc/ch62", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> [[62 Source Notes|Source]] [[62 Simple Notes|Simple]] [[62 Derivations|Proofs]] [[62 Flashcards|Flashcards]] [[62 Practice Questions|Questions]] [[62 Exam Paper|Paper]] [[62 Definitions|Defs]] **Eqns** [[61 Equations|◀ 61]]

# 62 · Equations

> [!hero] Chapter 62: Markov chains and stochastic processes

> [!lede]
> Chapter 62: Markov chains and stochastic processes

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Chapman–Kolmogorov
$$ p_{ij}^{(m+n)} = \sum_kp_{ik}^{(m)}p_{kj}^{(n)}, \qquad P^{(n)} = P^n $$
where the chain is time-homogeneous.
Use for multi-step probabilities.

### Stationary distribution
$$ \boldsymbol\pi P = \boldsymbol\pi, \qquad \sum_i\pi_i = 1 $$
where $\boldsymbol\pi$ is a row vector.
Use for long-run behaviour.

### Gambler's ruin
$$ P(\text{reach }N\text{ from }i) = \frac{1 - (q/p)^i}{1 - (q/p)^N} $$
where $p \ne q$ are the up and down probabilities.
Use for absorption problems.

### Mean return time
$$ m_i = \frac{1}{\pi_i} $$
where the chain is irreducible and positive recurrent.
Use to link return times and stationary probabilities.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
