---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 22
page: "eqns"
tags: ["oc/ch22", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] **Eqns** [[21 Equations|◀ 21]] [[23 Equations|23 ▶]]

# 22 · Equations

> [!hero] Chapter 22: The binomial distribution and hypothesis testing

> [!lede]
> Chapter 22: The binomial distribution and hypothesis testing

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Binomial probability
$$ P(X = r) = \binom nr p^r(1 - p)^{n-r} $$
where $X \sim B(n, p)$, $r = 0, 1, \ldots, n$.
Use for exact binomial probabilities.

### Binomial mean and variance
$$ E(X) = np, \qquad \mathrm{Var}(X) = np(1 - p) $$
where $X \sim B(n, p)$.
Use to summarise a binomial.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
