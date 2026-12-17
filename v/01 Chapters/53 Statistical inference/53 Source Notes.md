---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 53
page: "source"
tags: ["oc/ch53", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> **Source** [[53 Simple Notes|Simple]] [[53 Derivations|Proofs]] [[53 Flashcards|Flashcards]] [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] [[53 Equations|Eqns]] [[52 Source Notes|◀ 52]] [[54 Source Notes|54 ▶]]

# 53 · Statistical inference

> [!lede]
> The full notes for chapter 53, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 53 · Source Notes
> Written for this site from Wasserman's All of Statistics, Hogg's Probability and Statistical Inference and Core Statistics, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 53})
```

## Contents
[[#53.1 Estimators|53.1]] · [[#53.2 Sampling distributions|53.2]] · [[#53.3 Confidence intervals|53.3]] · [[#53.4 Hypothesis tests|53.4]] · [[#53.5 p-values and duality|53.5]]

## 53.1 Estimators

> [!sec]- Read 53.1
> An **estimator** $\hat\theta$ is a statistic used to estimate $\theta$. **Bias** $= E[\hat\theta] - \theta$; **mean squared error** $\mathrm{MSE} = \mathrm{Var}(\hat\theta) + \mathrm{bias}^2$. $\hat\theta$ is **consistent** if it converges in probability to $\theta$. $\bar X$ is unbiased for $\mu$, and $S^2 = \frac{1}{n - 1}\sum(X_i - \bar X)^2$ is unbiased for $\sigma^2$. **Method of moments**: equate sample and population moments.


## 53.2 Sampling distributions

> [!sec]- Read 53.2
> For normal samples: $\bar X \sim N(\mu, \frac{\sigma^2}{n})$, $\frac{(n - 1)S^2}{\sigma^2} \sim \chi^2_{n-1}$, independent of $\bar X$, and $T = \frac{\bar X - \mu}{S/\sqrt n} \sim t_{n-1}$. The ratio of two independent scaled $\chi^2$s is $F$.


## 53.3 Confidence intervals

> [!sec]- Read 53.3
> A $100(1 - \alpha)\%$ **confidence interval** is a random interval containing $\theta$ with probability $1 - \alpha$. Mean, $\sigma$ known: $\bar x \pm z_{\alpha/2}\frac{\sigma}{\sqrt n}$. Unknown: $\bar x \pm t_{n-1,\alpha/2}\frac{s}{\sqrt n}$. Proportion (large $n$): $\hat p \pm z\sqrt{\frac{\hat p(1 - \hat p)}{n}}$.
>
> > [!example] $n = 16$, $\bar x = 50$, $s = 8$
> > 95% CI: $50 \pm 2.131\cdot2 = (45.74, 54.26)$.


## 53.4 Hypothesis tests

> [!sec]- Read 53.4
> **Type I error**: rejecting a true $H_0$ (probability $\alpha$). **Type II error**: not rejecting a false $H_0$ (probability $\beta$). **Power** $= 1 - \beta$. Tests: one- and two-sample $t$ tests, paired $t$ test, $\chi^2$ goodness of fit $\sum\frac{(O - E)^2}{E}$ with $k - 1 - (\text{parameters estimated})$ degrees of freedom, $\chi^2$ test of independence with $(r - 1)(c - 1)$ df (expected counts at least 5), $F$ test for equal variances.


## 53.5 p-values and duality

> [!sec]- Read 53.5
> A test at level $\alpha$ rejects $H_0: \theta = \theta_0$ exactly when $\theta_0$ is outside the $100(1 - \alpha)\%$ CI. The **p-value** is uniform under $H_0$ for continuous tests. Multiple testing inflates false positives; the **Bonferroni** correction tests each at $\frac\alpha m$.

## Key Terms

[[53 Definitions#Estimator|estimator]], [[53 Definitions#Unbiased estimator|unbiased estimator]], [[53 Definitions#Mean squared error|mean squared error]], [[53 Definitions#Consistent estimator|consistent estimator]], [[53 Definitions#Confidence interval|confidence interval]], [[53 Definitions#Type I error|type i error]], [[53 Definitions#Type II error|type ii error]], [[53 Definitions#Power|power]], [[53 Definitions#t-distribution|t-distribution]]

## Summary

Estimate parameters with good estimators, build confidence intervals, and test hypotheses with $z$, $t$, $\chi^2$ and $F$ tests, understanding errors and power.

---
Worked problems are in [[53 Practice Questions]] and the chapter paper is [[53 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 53})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
