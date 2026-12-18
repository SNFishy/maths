---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 45
page: "simple"
tags: ["oc/ch45", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] **Simple** [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] [[45 Practice Questions|Questions]] [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Simple Notes|◀ 44]] [[46 Simple Notes|46 ▶]]

# 45 · Probability and random variables (simple)

> [!lede]
> Short notes for chapter 45: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 45})
```

> [!oneline] In one sentence
> Random variables are functions with distributions; compute $E$ and Var by sums or integrals, know the standard families, and use MGFs for sums.

## Foundations (45.1–45.2)
- Three axioms; [[45 Definitions#Cumulative distribution function|CDF]], pmf, [[45 Definitions#Probability density function|pdf]].

## Moments (45.3, 45.5)
- $\mathrm{Var} = E[X^2] - E[X]^2$; [[45 Definitions#Moment generating function|MGF]] derivatives give moments.

## Families (45.4, 45.6)
- [[45 Definitions#Poisson distribution|Poisson]] mean = variance; exponential is memoryless.
- Markov and Chebyshev bounds.

## Common mistakes
- Treating $f(x)$ as a probability (it can exceed 1).
- $\mathrm{Var}(aX) = a\mathrm{Var}(X)$.

## Links to related chapters
- [[52 Simple Notes|52 · Joint distributions and limit theorems]]: several variables.
- [[22 Simple Notes|22 · The binomial distribution and hypothesis testing]]: A-level discrete models.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 45})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 45, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
