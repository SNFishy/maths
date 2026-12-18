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
> Chapter 23 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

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

## What this chapter is about
The normal distribution is the bell-shaped curve that fits heights, measurement errors and many other quantities. You need to find probabilities from it, work backwards from probabilities to values, and use it to approximate the binomial and test sample means.

## The ideas in plain words
### 23.1 The normal curve
$X \sim N(\mu, \sigma^2)$ is symmetric about the mean $\mu$, with points of inflection at $\mu \pm \sigma$. About $68\%$ of values lie within $1\sigma$ of the mean, $95\%$ within $2\sigma$ and $99.7\%$ within $3\sigma$. Probabilities are areas under the curve.

### 23.2 Standardising
$Z = \frac{X - \mu}{\sigma}$ turns any normal into the standard normal $N(0, 1)$. Use this when $\mu$ or $\sigma$ is unknown: find $z$ from the inverse normal, then solve $\frac{x - \mu}{\sigma} = z$.

### 23.3 Normal approximation to the binomial
When $n$ is large and $p$ is near $0.5$, $B(n, p) \approx N(np, np(1 - p))$. Use a **continuity correction**: $P(X \le 10)$ becomes $P(Y < 10.5)$.

### 23.4 Sample means
The mean of a sample of size $n$ is less variable than one value: $\bar X \sim N\left(\mu, \frac{\sigma^2}{n}\right)$. That is what you use to test a claim about the population mean.

### 23.5 Choosing a model
Check the data is roughly symmetric and bell-shaped, and that about $95\%$ is within $2\sigma$. Comment on whether the model is sensible (e.g. negative values are impossible for heights).

## Worked example
> [!example] $X \sim N(50, 4^2)$. Find $P(X > 56)$.
> $z = \frac{56 - 50}{4} = 1.5$, so $P(X > 56) = P(Z > 1.5) = 0.0668$.

> [!example] $10\%$ of values exceed $80$ and the mean is $70$. Find $\sigma$.
> $P(Z > z) = 0.1$ gives $z = 1.2816$, so $\frac{80 - 70}{\sigma} = 1.2816$ and $\sigma = 7.80$.

## How exams test it
- Find $\mu$ and $\sigma$ from two given probabilities (two simultaneous equations).
- Hypothesis test for a mean using $\bar X$.
- Approximate a binomial, with a continuity correction, and say why it is valid.

## Quick summary

### The curve (23.1–23.2)
- 68–95–99.7 rule; [[23 Definitions#Standard normal distribution|$Z$]] $= \frac{X - \mu}{\sigma}$.

### Approximation (23.3)
- $N(np, npq)$ with a [[23 Definitions#Continuity correction|continuity correction]].

### Means (23.4)
- [[23 Definitions#Sampling distribution of the mean|$\bar X$]] $\sim N(\mu, \frac{\sigma^2}{n})$; $z = \frac{\bar x - \mu}{\sigma/\sqrt n}$.

### Common mistakes
- Using $\sigma^2$ instead of $\sigma$ when standardising.
- Forgetting $\sqrt n$ for sample means.

### Links to related chapters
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
