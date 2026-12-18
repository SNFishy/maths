---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 59
page: "source"
tags: ["oc/ch59", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> **Source** [[59 Simple Notes|Simple]] [[59 Derivations|Proofs]] [[59 Flashcards|Flashcards]] [[59 Practice Questions|Questions]] [[59 Exam Paper|Paper]] [[59 Definitions|Defs]] [[59 Equations|Eqns]] [[58 Source Notes|◀ 58]] [[60 Source Notes|60 ▶]]

# 59 · Likelihood theory

> [!lede]
> The full notes for chapter 59, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 59 · Source Notes
> Written for this site from Core Statistics, Wasserman's All of Statistics and Hogg's Probability and Statistical Inference, with worked examples and exam links.
>
> **Read alongside:** Wood, *Core Statistics*, chapters 3 and 4 (likelihood and the theory of maximum likelihood); Hogg, McKean and Craig, chapter 6 (maximum likelihood methods) and chapter 7 (sufficiency); Wasserman, *All of Statistics*, chapter 9.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 59, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 59})
```

## Contents
[[#59.1 The likelihood|59.1]] · [[#59.2 Fisher information|59.2]] · [[#59.3 Cramér–Rao and sufficiency|59.3]] · [[#59.4 Asymptotics|59.4]] · [[#59.5 Likelihood ratio tests|59.5]]

## 59.1 The likelihood

> [!sec]- Read 59.1
> For data $x_1, \ldots, x_n$ i.i.d. with density $f(x; \theta)$, the **likelihood** is $L(\theta) = \prod f(x_i; \theta)$ and the **log-likelihood** $\ell(\theta) = \sum\log f(x_i; \theta)$. The **maximum likelihood estimator** (MLE) $\hat\theta$ maximises $\ell$, usually by solving the **score equation** $U(\theta) = \ell'(\theta) = 0$.
>
> > [!example] Exponential($\lambda$)
> > $\ell = n\ln\lambda - \lambda\sum x_i$; $U = \frac n\lambda - \sum x_i = 0$ gives $\hat\lambda = \frac{1}{\bar x}$.
>
> $L(\theta) = \prod f(x_i; \theta)$ treats the data as fixed and $\theta$ as variable. Maximise $\ell = \ln L$ (sums are easier than products). Check it is a maximum and respects the parameter space; sometimes the maximum is on the boundary and calculus does not find it.
>
> > [!example] Exponential data
> > $f(x; \lambda) = \lambda e^{-\lambda x}$. $\ell = n\ln\lambda - \lambda\sum x_i$, $\ell' = \frac n\lambda - \sum x_i = 0$, $\hat\lambda = \frac{1}{\bar x}$.
>
> > [!example] Uniform$(0, \theta)$: the boundary case
> > $L = \theta^{-n}$ for $\theta \ge \max x_i$ and $0$ otherwise. $L$ decreases in $\theta$, so $\hat\theta = \max x_i$: no derivative is zero.
>
> **Invariance**: the MLE of $g(\theta)$ is $g(\hat\theta)$, so the MLE of the mean $\frac1\lambda$ is $\bar x$.


## 59.2 Fisher information

> [!sec]- Read 59.2
> $E[U(\theta)] = 0$ and the **Fisher information** is $I(\theta) = \mathrm{Var}(U) = -E[\ell''(\theta)]$. For $n$ i.i.d. observations $I_n = nI_1$. The **observed information** is $J = -\ell''(\hat\theta)$.
>
> The **score** $U = \ell'(\theta)$ has mean $0$; the **Fisher information** $I(\theta) = \operatorname{Var}(U) = -E[\ell''(\theta)]$ measures how sharply the likelihood peaks. For $n$ iid observations it is $n$ times the single-observation information.
>
> > [!example] Bernoulli$(p)$
> > $\ell = \sum x_i\ln p + (n - \sum x_i)\ln(1 - p)$, $-\ell'' = \frac{\sum x_i}{p^2} + \frac{n - \sum x_i}{(1 - p)^2}$, so $I(p) = \frac{n}{p} + \frac{n}{1 - p} = \frac{n}{p(1 - p)}$.


## 59.3 Cramér–Rao and sufficiency

> [!sec]- Read 59.3
> **Cramér–Rao lower bound**: any unbiased estimator has $\mathrm{Var}(\tilde\theta) \ge \frac{1}{I_n(\theta)}$. A statistic $T$ is **sufficient** if the conditional distribution of the data given $T$ doesn't depend on $\theta$; **factorisation theorem**: $L(\theta) = g(T, \theta)h(x)$. **Invariance**: the MLE of $g(\theta)$ is $g(\hat\theta)$.
>
> **Cramér–Rao**: an unbiased estimator has $\operatorname{Var}(\hat\theta) \ge \frac{1}{I(\theta)}$. For the Bernoulli case, $\hat p = \bar X$ has variance $\frac{p(1 - p)}{n}$, exactly the bound: it is efficient. A statistic $T$ is **sufficient** if the data's conditional distribution given $T$ does not depend on $\theta$; the **factorisation theorem** says this holds iff $L(\theta) = g(T, \theta)h(x)$. Rao–Blackwell: conditioning an unbiased estimator on a sufficient statistic never increases its variance.
>
> > [!example] Poisson
> > $L = \frac{e^{-n\lambda}\lambda^{\sum x_i}}{\prod x_i!}$, so $T = \sum x_i$ is sufficient: the total count carries all the information about $\lambda$.


## 59.4 Asymptotics

> [!sec]- Read 59.4
> Under regularity conditions the MLE is consistent and $\hat\theta \approx N\left(\theta, \frac{1}{I_n(\theta)}\right)$. **Wald** interval: $\hat\theta \pm z_{\alpha/2}/\sqrt{I_n(\hat\theta)}$. The **delta method**: $g(\hat\theta) \approx N(g(\theta), g'(\theta)^2/I_n)$.
>
> Under regularity conditions $\hat\theta \approx N\left(\theta, \frac{1}{I(\theta)}\right)$ for large $n$. Estimate the standard error by $\frac{1}{\sqrt{I(\hat\theta)}}$, or by the **observed information** $-\ell''(\hat\theta)$, giving the Wald interval $\hat\theta \pm 1.96\,\text{se}$.
>
> > [!example] Exponential, continued
> > $I(\lambda) = \frac{n}{\lambda^2}$. With $n = 50$ and $\bar x = 2.5$: $\hat\lambda = 0.4$, se $= \frac{0.4}{\sqrt{50}} = 0.0566$, approximate 95% CI $(0.289, 0.511)$.


## 59.5 Likelihood ratio tests

> [!sec]- Read 59.5
> To test $H_0: \theta \in \Theta_0$, use $\Lambda = 2[\ell(\hat\theta) - \ell(\hat\theta_0)]$. **Wilks' theorem**: under $H_0$, $\Lambda \approx \chi^2_r$ where $r$ is the number of restrictions. **Neyman–Pearson**: for simple hypotheses the likelihood ratio test is most powerful. Model comparison by **AIC** $= -2\ell + 2k$.
>
> **Likelihood ratio test**: $\Lambda = 2[\ell(\hat\theta) - \ell(\hat\theta_0)]$, where $\hat\theta_0$ maximises under $H_0$. **Wilks' theorem**: under $H_0$, $\Lambda \approx \chi^2_r$, with $r$ the number of restrictions. Likelihood-based intervals $\{\theta : 2[\ell(\hat\theta) - \ell(\theta)] \le 3.84\}$ are often better than Wald intervals for small samples.
>
> > [!example] Testing a Poisson mean
> > $n = 20$ counts with total $56$. $H_0: \lambda = 2$. $\hat\lambda = 2.8$. $\Lambda = 2[56\ln\frac{2.8}{2} - 20(2.8 - 2)] = 2[18.84 - 16] = 5.68 > 3.84$: reject at 5%.

## Key Terms

[[59 Definitions#Likelihood|likelihood]], [[59 Definitions#Log-likelihood|log-likelihood]], [[59 Definitions#Maximum likelihood estimator|maximum likelihood estimator]], [[59 Definitions#Score function|score function]], [[59 Definitions#Fisher information|fisher information]], [[59 Definitions#Cramér–Rao lower bound|cramér–rao lower bound]], [[59 Definitions#Sufficient statistic|sufficient statistic]], [[59 Definitions#Likelihood ratio test|likelihood ratio test]], [[59 Definitions#Wilks' theorem|wilks' theorem]]

## Summary

Maximum likelihood estimation, the score and Fisher information, the Cramér–Rao bound, asymptotic normality of the MLE, and likelihood ratio tests.

---
Worked problems are in [[59 Practice Questions]] and the chapter paper is [[59 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 59})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 59, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
