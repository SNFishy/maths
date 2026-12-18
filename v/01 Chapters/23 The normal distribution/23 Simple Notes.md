---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "simple"
tags: ["oc/ch23", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] **Simple** [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Simple Notes|◀ 22]] [[24 Simple Notes|24 ▶]]

# 23 · The normal distribution (simple)

> [!lede]
> Short notes for chapter 23: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 23})
```

> [!oneline] In one sentence
> Standardise to $Z$, use symmetry, apply a continuity correction when approximating a binomial, and use $\frac{\sigma}{\sqrt n}$ for sample means.

## The curve (23.1–23.2)
- 68–95–99.7 rule; [[23 Definitions#Standard normal distribution|$Z$]] $= \frac{X - \mu}{\sigma}$.

## Approximation (23.3)
- $N(np, npq)$ with a [[23 Definitions#Continuity correction|continuity correction]].

## Means (23.4)
- [[23 Definitions#Sampling distribution of the mean|$\bar X$]] $\sim N(\mu, \frac{\sigma^2}{n})$; $z = \frac{\bar x - \mu}{\sigma/\sqrt n}$.

## Common mistakes
- Using $\sigma^2$ instead of $\sigma$ when standardising.
- Forgetting $\sqrt n$ for sample means.

## Links to related chapters
- [[22 Simple Notes|22 · The binomial distribution and hypothesis testing]]: discrete tests.
- [[52 Simple Notes|52 · Joint distributions and limit theorems]]: the central limit theorem.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 23})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
