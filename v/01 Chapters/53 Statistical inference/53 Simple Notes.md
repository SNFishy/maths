---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 53
page: "simple"
tags: ["oc/ch53", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> [[53 Source Notes|Source]] **Simple** [[53 Derivations|Proofs]] [[53 Flashcards|Flashcards]] [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] [[53 Equations|Eqns]] [[52 Simple Notes|◀ 52]] [[54 Simple Notes|54 ▶]]

# 53 · Statistical inference (simple)

> [!lede]
> Chapter 53 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 53})
```

> [!oneline] In one sentence
> Judge estimators by bias and variance, use $z$ when $\sigma$ is known and $t$ when it isn't, and remember that tests and confidence intervals are two views of the same thing.

## What this chapter is about
Statistical inference uses a sample to say something about the whole population: estimating parameters, giving a range of plausible values, and testing claims, while being honest about uncertainty.

## The ideas in plain words
### 53.1 Estimators
An estimator is a formula that turns data into a guess for a parameter. **Unbiased** means $E[\hat\theta] = \theta$; good estimators also have small variance. Mean squared error $=$ variance $+$ bias².

### 53.2 Sampling distributions
The estimate varies from sample to sample. For normal data: $\bar X \sim N\left(\mu, \frac{\sigma^2}{n}\right)$, $\frac{(n - 1)S^2}{\sigma^2} \sim \chi^2_{n-1}$, and $\frac{\bar X - \mu}{S/\sqrt n} \sim t_{n-1}$.

### 53.3 Confidence intervals
A $95\%$ confidence interval comes from a method that captures the true value in $95\%$ of repeated samples. For a mean with unknown $\sigma$: $\bar x \pm t_{n-1}\frac{s}{\sqrt n}$.

### 53.4 Hypothesis tests
State $H_0$ and $H_1$, choose a test statistic and its distribution under $H_0$, and reject when it falls in the critical region. A **Type I** error rejects a true $H_0$; a **Type II** error keeps a false one. **Power** $= 1 - P(\text{Type II})$.

### 53.5 p-values and duality
The p-value is the probability, under $H_0$, of a result at least as extreme as the one observed. It is **not** the probability that $H_0$ is true. A two-sided test at level $\alpha$ rejects exactly when the $(1 - \alpha)$ confidence interval misses the null value.

## Worked example
> [!example] $n = 16$, $\bar x = 52$, $s = 6$. Find a $95\%$ confidence interval for $\mu$.
> $t_{15} = 2.131$. $52 \pm 2.131 \times \frac64 = 52 \pm 3.20$, i.e. $(48.8, 55.2)$.

> [!example] Test $H_0: \mu = 50$ against $\mu \ne 50$ with the same data
> $50$ is inside the $95\%$ interval, so do not reject $H_0$ at $5\%$.

## How exams test it
- Show an estimator is unbiased and find its variance.
- Construct and interpret a confidence interval in context.
- Carry out a test, then discuss errors and power.

## Quick summary

### Estimation (53.1–53.3)
- [[53 Definitions#Unbiased estimator|Unbiased]]; MSE = variance + bias².
- [[53 Definitions#Confidence interval|CI]] $\bar x \pm t\frac{s}{\sqrt n}$.

### Testing (53.4–53.5)
- [[53 Definitions#Type I error|Type I]] = false alarm, [[53 Definitions#Type II error|Type II]] = miss; [[53 Definitions#Power|power]] $1 - \beta$.
- $\chi^2$ df: categories minus 1 minus estimated parameters.

### Common mistakes
- "95% probability $\mu$ is in this interval" (after observing data, it either is or isn't).
- Using $z$ with small samples and unknown $\sigma$.

### Links to related chapters
- [[59 Simple Notes|59 · Likelihood theory]]: maximum likelihood estimation.
- [[60 Simple Notes|60 · Bayesian statistics]]: a different view of inference.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 53})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
