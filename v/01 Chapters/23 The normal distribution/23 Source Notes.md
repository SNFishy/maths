---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "source"
tags: ["oc/ch23", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> **Source** [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Source Notes|◀ 22]] [[24 Source Notes|24 ▶]]

# 23 · The normal distribution

> [!lede]
> The full notes for chapter 23, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 23 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), Core Statistics and Hogg's Probability and Statistical Inference, with worked examples and exam links.
>
> **Read alongside:** Hogg, McKean and Craig, chapter 3.4 (the normal distribution); Wasserman, *All of Statistics*, chapter 2.4 and chapter 5 (the central limit theorem).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 23})
```

## Contents
[[#23.1 The normal curve|23.1]] · [[#23.2 Standardising|23.2]] · [[#23.3 Normal approximation to the binomial|23.3]] · [[#23.4 Sample means|23.4]] · [[#23.5 Choosing a model|23.5]]

## 23.1 The normal curve

> [!sec]- Read 23.1
> $X \sim N(\mu, \sigma^2)$ is continuous, symmetric about $\mu$, bell-shaped, with points of inflection at $\mu \pm \sigma$. About 68% lies within $\mu \pm \sigma$, 95% within $\mu \pm 2\sigma$, 99.7% within $\mu \pm 3\sigma$. For a continuous variable $P(X = a) = 0$, so $<$ and $\le$ give the same probability.
>
> The normal p.d.f. is $f(x) = \frac{1}{\sigma\sqrt{2\pi}}e^{-(x - \mu)^2/(2\sigma^2)}$. As a continuous distribution, $P(X = a) = 0$, so $<$ and $\le$ give the same probabilities. Areas under the curve are probabilities and the total area is $1$.


## 23.2 Standardising

> [!sec]- Read 23.2
> $Z = \frac{X - \mu}{\sigma} \sim N(0, 1)$, with distribution function $\Phi(z) = P(Z \le z)$. Symmetry: $\Phi(-z) = 1 - \Phi(z)$. To find unknown $\mu$ or $\sigma$, use the inverse normal to get $z$ and solve $\frac{x - \mu}{\sigma} = z$.
>
> > [!example] $X \sim N(50, 16)$
> > $P(X > 56) = P(Z > 1.5) = 1 - 0.9332 = 0.0668$.
>
> > [!example] Finding $\mu$ and $\sigma$ from two facts
> > $P(X < 30) = 0.2$ and $P(X > 52) = 0.1$. Inverse normal: $\frac{30 - \mu}{\sigma} = -0.8416$ and $\frac{52 - \mu}{\sigma} = 1.2816$. Subtract: $\frac{22}{\sigma} = 2.1232$, so $\sigma = 10.36$ and $\mu = 30 + 0.8416\sigma = 38.7$.
>
> > [!example] Symmetric intervals
> > $X \sim N(100, 15^2)$. Find $a$ with $P(100 - a < X < 100 + a) = 0.9$: each tail is $0.05$, $z = 1.6449$, $a = 24.7$.


## 23.3 Normal approximation to the binomial

> [!sec]- Read 23.3
> If $n$ is large and $p$ not too close to 0 or 1 (roughly $np > 5$ and $n(1-p) > 5$), $B(n, p) \approx N(np, np(1 - p))$. Apply a **continuity correction**: $P(X \le 10) \approx P(Y < 10.5)$, $P(X \ge 10) \approx P(Y > 9.5)$.
>
> **Why the continuity correction**: the binomial puts probability on whole numbers, which the normal spreads over intervals; the value $10$ corresponds to the interval $9.5$ to $10.5$.
>
> > [!example] $X \sim B(100, 0.4)$, approximate $P(35 \le X \le 45)$
> > $Y \sim N(40, 24)$. $P(34.5 < Y < 45.5) = P(-1.1227 < Z < 1.1227) = 0.7384$. (Exact binomial: $0.7386$.)


## 23.4 Sample means

> [!sec]- Read 23.4
> If $X \sim N(\mu, \sigma^2)$ then the sample mean $\bar X \sim N\left(\mu, \frac{\sigma^2}{n}\right)$. To test $H_0: \mu = \mu_0$ with known $\sigma$, use $z = \frac{\bar x - \mu_0}{\sigma/\sqrt n}$. Two-tailed 5% critical values are $\pm1.96$; one-tailed 5% is $1.645$.
>
> The sample mean is less variable than single observations: its standard deviation $\frac{\sigma}{\sqrt n}$ (the **standard error**) halves when $n$ quadruples. By the central limit theorem this is approximately true even when $X$ is not normal, provided $n$ is large.
>
> > [!example] Test for a mean
> > Bags are filled with mass $N(\mu, 4^2)$ g, nominal $\mu = 500$. A sample of 25 has $\bar x = 498.1$. Test at 5% whether the mean is below 500. $z = \frac{498.1 - 500}{4/5} = -2.375 < -1.645$: reject $H_0$; evidence that bags are underfilled.


## 23.5 Choosing a model

> [!sec]- Read 23.5
> Normal fits measurements clustered symmetrically. Check with a histogram (bell shape) or the mean ≈ median and about 95% within 2 SD. It is a poor model for skewed data or data with hard bounds near the mean.
>
> Comment on a model with evidence: "The data are roughly symmetric with mean 41.2 and median 41.0, and 96% of values lie within two standard deviations of the mean, so a normal model is reasonable." Times, masses and lengths are often normal; counts of rare events (Poisson) or waiting times (exponential) usually are not.

## Key Terms

[[23 Definitions#Normal distribution|normal distribution]], [[23 Definitions#Standard normal distribution|standard normal distribution]], [[23 Definitions#Standardising|standardising]], [[23 Definitions#Continuity correction|continuity correction]], [[23 Definitions#Sampling distribution of the mean|sampling distribution of the mean]], [[23 Definitions#Point of inflection of the normal curve|point of inflection of the normal curve]]

## Summary

$N(\mu, \sigma^2)$ is the bell curve; standardise with $Z = \frac{X - \mu}{\sigma}$, approximate binomials, and test means.

---
Worked problems are in [[23 Practice Questions]] and the chapter paper is [[23 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 23})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
