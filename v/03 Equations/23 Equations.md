---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 23
page: "eqns"
tags: ["oc/ch23", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] **Eqns** [[22 Equations|◀ 22]] [[24 Equations|24 ▶]]

# 23 · Equations

> [!hero] Chapter 23: The normal distribution

> [!lede]
> Chapter 23: The normal distribution

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Standardising
$$ Z = \frac{X - \mu}{\sigma} $$
where $X \sim N(\mu, \sigma^2)$.
Use to convert to the standard normal.

### Normal approximation to the binomial
$$ B(n, p) \approx N\big(np, np(1 - p)\big) $$
where $n$ is large and $p$ is not extreme.
Use with a continuity correction.

### Test statistic for a mean
$$ z = \frac{\bar x - \mu_0}{\sigma/\sqrt n} $$
where $\sigma$ is known.
Use to test a population mean.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
