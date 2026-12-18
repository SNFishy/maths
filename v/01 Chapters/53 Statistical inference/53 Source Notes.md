---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 53
page: "source"
tags: ["oc/ch53", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> **Source** [[53 Simple Notes|Simple]] [[53 Derivations|Proofs]] [[53 Flashcards|Flashcards]] [[53 Practice Questions|Questions]] [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] [[53 Equations|Eqns]] [[52 Source Notes|◀ 52]] [[54 Source Notes|54 ▶]]

# 53 · Statistical inference

> [!lede]
> The full notes for chapter 53, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 53 · Source Notes
> Written for this site from Wasserman's All of Statistics, Hogg's Probability and Statistical Inference and Core Statistics, with worked examples and exam links.
>
> **Read alongside:** Hogg, McKean and Craig, chapter 4 (elementary statistical inferences) and chapter 8 (optimal tests); Wasserman, *All of Statistics*, chapters 6, 9 and 10; Wood, *Core Statistics*, chapter 2.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 53})
```

## Contents
[[#53.1 Estimators|53.1]] · [[#53.2 Sampling distributions|53.2]] · [[#53.3 Confidence intervals|53.3]] · [[#53.4 Hypothesis tests|53.4]] · [[#53.5 p-values and duality|53.5]]

## 53.1 Estimators

> [!sec]- Read 53.1
> An **estimator** $\hat\theta$ is a statistic used to estimate $\theta$. **Bias** $= E[\hat\theta] - \theta$; **mean squared error** $\mathrm{MSE} = \mathrm{Var}(\hat\theta) + \mathrm{bias}^2$. $\hat\theta$ is **consistent** if it converges in probability to $\theta$. $\bar X$ is unbiased for $\mu$, and $S^2 = \frac{1}{n - 1}\sum(X_i - \bar X)^2$ is unbiased for $\sigma^2$. **Method of moments**: equate sample and population moments.
>
> An **estimator** is a statistic used to guess a parameter. Its quality: **bias** $E\hat\theta - \theta$, **variance**, and **mean squared error** $\text{MSE} = \operatorname{Var} + \text{bias}^2$. A **consistent** estimator converges to $\theta$ as $n \to \infty$.
>
> > [!example] Why $s^2$ divides by $n - 1$
> > $E\sum(X_i - \bar X)^2 = (n - 1)\sigma^2$, because deviations from $\bar X$ are on average smaller than deviations from $\mu$. So $s^2 = \frac{1}{n - 1}\sum(X_i - \bar X)^2$ is unbiased. Yet $\frac1n\sum$ has smaller MSE for normal data: unbiased is not automatically best.
>
> > [!example] Estimating the maximum of a uniform
> > $X_i \sim U(0, \theta)$. $\hat\theta = \max X_i$ is biased ($E = \frac{n}{n + 1}\theta$); $\frac{n + 1}{n}\max X_i$ is unbiased with variance $\frac{\theta^2}{n(n + 2)}$, far smaller than the $\frac{\theta^2}{3n}$ of the method-of-moments estimator $2\bar X$.


## 53.2 Sampling distributions

> [!sec]- Read 53.2
> For normal samples: $\bar X \sim N(\mu, \frac{\sigma^2}{n})$, $\frac{(n - 1)S^2}{\sigma^2} \sim \chi^2_{n-1}$, independent of $\bar X$, and $T = \frac{\bar X - \mu}{S/\sqrt n} \sim t_{n-1}$. The ratio of two independent scaled $\chi^2$s is $F$.
>
> For normal samples: $\bar X \sim N(\mu, \frac{\sigma^2}n)$; $\frac{(n - 1)S^2}{\sigma^2} \sim \chi^2_{n-1}$; $\bar X$ and $S^2$ are independent; so $\frac{\bar X - \mu}{S/\sqrt n} \sim t_{n-1}$. The $t$ distribution has heavier tails than the normal, reflecting the extra uncertainty from estimating $\sigma$.


## 53.3 Confidence intervals

> [!sec]- Read 53.3
> A $100(1 - \alpha)\%$ **confidence interval** is a random interval containing $\theta$ with probability $1 - \alpha$. Mean, $\sigma$ known: $\bar x \pm z_{\alpha/2}\frac{\sigma}{\sqrt n}$. Unknown: $\bar x \pm t_{n-1,\alpha/2}\frac{s}{\sqrt n}$. Proportion (large $n$): $\hat p \pm z\sqrt{\frac{\hat p(1 - \hat p)}{n}}$.
>
> > [!example] $n = 16$, $\bar x = 50$, $s = 8$
> > 95% CI: $50 \pm 2.131\cdot2 = (45.74, 54.26)$.
>
> A 95% confidence interval is produced by a method that captures the true parameter in 95% of repeated samples; any one interval either contains it or not.
>
> > [!example] $t$-interval
> > $n = 10$, $\bar x = 12.3$, $s = 1.8$. $t_{9, 0.975} = 2.262$. Interval $12.3 \pm 2.262 \times \frac{1.8}{\sqrt{10}} = (11.01, 13.59)$.
>
> > [!example] Proportion
> > $240$ of $600$ voters support a policy. $\hat p = 0.4$, standard error $\sqrt{\frac{0.4\times0.6}{600}} = 0.02$. Approximate 95% CI $0.4 \pm 1.96(0.02) = (0.361, 0.439)$. To halve the width you need four times the sample.


## 53.4 Hypothesis tests

> [!sec]- Read 53.4
> **Type I error**: rejecting a true $H_0$ (probability $\alpha$). **Type II error**: not rejecting a false $H_0$ (probability $\beta$). **Power** $= 1 - \beta$. Tests: one- and two-sample $t$ tests, paired $t$ test, $\chi^2$ goodness of fit $\sum\frac{(O - E)^2}{E}$ with $k - 1 - (\text{parameters estimated})$ degrees of freedom, $\chi^2$ test of independence with $(r - 1)(c - 1)$ df (expected counts at least 5), $F$ test for equal variances.
>
> > [!example] Paired $t$-test
> > Eight patients' blood pressure before and after a drug: differences have $\bar d = 4.5$, $s_d = 5.2$. $H_0: \mu_d = 0$ vs $H_1: \mu_d > 0$. $t = \frac{4.5}{5.2/\sqrt8} = 2.45 > t_{7, 0.95} = 1.895$: reject $H_0$ at 5%. Pairing removes the between-patient variation, which is why it is more powerful than a two-sample test here.
>
> > [!example] $\chi^2$ test of independence
> > In a $2\times2$ table, expected counts are $\frac{\text{row total}\times\text{column total}}{n}$, and $X^2 = \sum\frac{(O - E)^2}{E}$ is compared with $\chi^2_1$. Require expected counts of at least about $5$.
>
> **Power** is $P(\text{reject } H_0 \mid H_1\text{ true})$. The **Neyman–Pearson lemma**: for simple hypotheses the most powerful test rejects when the likelihood ratio $\frac{L(\theta_1)}{L(\theta_0)}$ is large.


## 53.5 p-values and duality

> [!sec]- Read 53.5
> A test at level $\alpha$ rejects $H_0: \theta = \theta_0$ exactly when $\theta_0$ is outside the $100(1 - \alpha)\%$ CI. The **p-value** is uniform under $H_0$ for continuous tests. Multiple testing inflates false positives; the **Bonferroni** correction tests each at $\frac\alpha m$.
>
> The **p-value** is the probability, assuming $H_0$, of a result at least as extreme as the one observed. It is not the probability that $H_0$ is true. **Duality**: a two-sided test at level $\alpha$ rejects $\mu = \mu_0$ exactly when $\mu_0$ lies outside the $(1 - \alpha)$ confidence interval, so the interval in 53.3 tells you at once that $\mu = 14$ would be rejected and $\mu = 13$ would not.

## Key Terms

[[53 Definitions#Estimator|estimator]], [[53 Definitions#Unbiased estimator|unbiased estimator]], [[53 Definitions#Mean squared error|mean squared error]], [[53 Definitions#Consistent estimator|consistent estimator]], [[53 Definitions#Confidence interval|confidence interval]], [[53 Definitions#Type I error|type i error]], [[53 Definitions#Type II error|type ii error]], [[53 Definitions#Power|power]], [[53 Definitions#t-distribution|t-distribution]]

## Summary

Estimate parameters with good estimators, build confidence intervals, and test hypotheses with $z$, $t$, $\chi^2$ and $F$ tests, understanding errors and power.

---
Worked problems are in [[53 Practice Questions]] and the chapter paper is [[53 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 53})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 53, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
