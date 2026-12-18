---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 59
page: "questions"
tags: ["oc/ch59", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] [[59 Simple Notes|Simple]] [[59 Derivations|Proofs]] [[59 Flashcards|Flashcards]] **Questions** [[59 Exam Paper|Paper]] [[59 Definitions|Defs]] [[59 Equations|Eqns]] [[58 Practice Questions|◀ 58]] [[60 Practice Questions|60 ▶]]

# 59 · Practice Questions

> [!lede]
> 21 questions for chapter 59

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 59})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 59-1
> $X_1, \ldots, X_n$ are i.i.d. Geometric with $P(X = k) = (1 - p)^{k-1}p$. Find the MLE of $p$. [4]
>
> > [!mine]- Mark scheme
> > - $\ell = n\ln p + (\sum x_i - n)\ln(1 - p)$ ✓
> > - $U = \frac np - \frac{\sum x_i - n}{1 - p}$ ✓
> > - set to 0 ✓
> > - $\hat p = \frac{1}{\bar x}$ ✓
>
>
> ### Question 59-2
> Why do we maximise the log-likelihood instead of the likelihood? [2]
>
> > [!mine]- Model answer
> > Log is increasing, so the maximiser is the same, and it turns a product of densities into a sum that is easy to differentiate.
>
>
> ### Question 59-3
> Why does Fisher information give the standard error? [2]
>
> > [!mine]- Model answer
> > High information means the log-likelihood is sharply curved, so the data pin down $\theta$ tightly; asymptotically $\mathrm{Var}(\hat\theta) = 1/I_n$.
>
>
> ### Question 59-4
> True or false? The MLE is always unbiased. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** E.g. the normal variance MLE divides by $n$.
>
>
> ### Question 59-5
> True or false? The MLE of $g(\theta)$ is $g(\hat\theta)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Invariance.
>
>
> ### Question 59-6
> True or false? An estimator attaining the Cramér–Rao bound is efficient. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It has the smallest possible variance among unbiased estimators.
>
>
> ### Question 59-7
> True or false? The score has mean $I(\theta)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Its mean is 0 and variance $I(\theta)$.
>
>
> ### Question 59-8
> Bernoulli($p$) data: 1, 0, 0, 1, 1, 0, 0, 0, 1, 0, 0, 0, 0. Find the MLE $\hat p$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $\ell(p) = k\ln p + (n - k)\ln(1 - p)$
> > $\hat p = k/n = 4/13$
> > $= 0.308$
> > **Answer: $0.308$**
>
>
> ### Question 59-9
> Find the Fisher information $I_n$ in a sample of $n = 50$ from Poisson($\lambda$) at $\lambda = 2$. [2]
>
> > [!mine]- Worked answer
> > $I_1 = 1/\lambda = \frac{1}{2}$
> > $I_n = n I_1 = 25$
> > **Answer: $25$**
>
>
> ### Question 59-10
> Find the Cramér–Rao lower bound for the variance of an unbiased estimator of $\lambda$ from $n = 100$ Poisson observations with $\lambda = 3$. [2]
>
> > [!mine]- Worked answer
> > $I_1(\lambda) = 1/\lambda$
> > CRLB $= \lambda/n = \frac{3}{100}$
> > **Answer: $\frac{3}{100}$**
>
>
> ### Question 59-11
> $n = 10$ Poisson observations have $\bar x = 5.5$. Find the likelihood ratio statistic $-2\ln\Lambda$ for $H_0: \lambda = 5$ (3 s.f.). [4]
>
> > [!mine]- Worked answer
> > $-2\ln\Lambda = 2[\ell(\hat\lambda) - \ell(\lambda_0)]$, $\hat\lambda = \bar x$
> > $= 2\left[n\bar x\ln\frac{\bar x}{\lambda_0} - n(\bar x - \lambda_0)\right]$
> > $= 0.484$
> > **Answer: $0.484$**
>
>
> ### Question 59-12
> In $n = 50$ trials there are $31$ successes. Find an approximate $95\%$ Wald interval for $p$ (3 s.f.). Type lower, upper. [3]
>
> > [!mine]- Worked answer
> > $\hat p = 0.62$, $\mathrm{SE} = \sqrt{\hat p(1-\hat p)/n} = 0.0686$
> > $\hat p \pm 1.96\,\mathrm{SE}$
> > $(0.485, 0.755)$
> > **Answer: $(0.485, 0.755)$**
>
>
> ### Question 59-13
> $n = 5$ Poisson observations have $\sum x_i = 21$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 2$. [2]
>
> > [!mine]- Worked answer
> > $\ell(\lambda) = \sum x_i \ln\lambda - n\lambda + \text{const}$
> > $U(\lambda) = \frac{\sum x_i}{\lambda} - n$
> > $U(2) = \frac{11}{2}$
> > **Answer: $\frac{11}{2}$**
>
>
> ### Question 59-14
> Bernoulli($p$) data: 1, 1, 0, 1, 1, 1, 1, 0, 0, 0, 1, 0, 1. Find the MLE $\hat p$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $\ell(p) = k\ln p + (n - k)\ln(1 - p)$
> > $\hat p = k/n = 8/13$
> > $= 0.615$
> > **Answer: $0.615$**
>
>
> ### Question 59-15
> Find the Fisher information $I_n$ in a sample of $n = 1$ from $N(\mu, 4)$ (for $\mu$, variance known). [2]
>
> > [!mine]- Worked answer
> > $I_1 = 1/\sigma^2 = \frac{1}{4}$
> > $I_n = n I_1 = \frac{1}{4}$
> > **Answer: $\frac{1}{4}$**
>
>
> ### Question 59-16
> Find the Cramér–Rao lower bound for unbiased estimators of $p$ from $n = 10$ Bernoulli trials with $p = \frac{3}{10}$. [2]
>
> > [!mine]- Worked answer
> > $I_1(p) = \frac{1}{p(1-p)}$
> > CRLB $= \frac{p(1-p)}{n} = \frac{21}{1000}$
> > **Answer: $\frac{21}{1000}$**
>
>
> ### Question 59-17
> $n = 30$ Poisson observations have $\bar x = 1.4$. Find the likelihood ratio statistic $-2\ln\Lambda$ for $H_0: \lambda = 2$ (3 s.f.). [4]
>
> > [!mine]- Worked answer
> > $-2\ln\Lambda = 2[\ell(\hat\lambda) - \ell(\lambda_0)]$, $\hat\lambda = \bar x$
> > $= 2\left[n\bar x\ln\frac{\bar x}{\lambda_0} - n(\bar x - \lambda_0)\right]$
> > $= 6.04$
> > **Answer: $6.04$**
>
>
> ### Question 59-18
> In $n = 50$ trials there are $26$ successes. Find an approximate $95\%$ Wald interval for $p$ (3 s.f.). Type lower, upper. [3]
>
> > [!mine]- Worked answer
> > $\hat p = 0.52$, $\mathrm{SE} = \sqrt{\hat p(1-\hat p)/n} = 0.0707$
> > $\hat p \pm 1.96\,\mathrm{SE}$
> > $(0.382, 0.658)$
> > **Answer: $(0.382, 0.658)$**
>
>
> ### Question 59-19
> $n = 20$ Poisson observations have $\sum x_i = 56$. Evaluate the score $U(\lambda) = \ell'(\lambda)$ at $\lambda = 5$. [2]
>
> > [!mine]- Worked answer
> > $\ell(\lambda) = \sum x_i \ln\lambda - n\lambda + \text{const}$
> > $U(\lambda) = \frac{\sum x_i}{\lambda} - n$
> > $U(5) = - \frac{44}{5}$
> > **Answer: $- \frac{44}{5}$**
>
>
> ### Question 59-20
> Data from an exponential distribution with rate $\lambda$: 2.8, 1.5, 2.9, 3.1, 3.7, 2.0. Find the MLE $\hat\lambda$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $\ell(\lambda) = n\ln\lambda - \lambda\sum x_i$
> > $\hat\lambda = n/\sum x_i = 6/16.0$
> > $= 0.375$
> > **Answer: $0.375$**
>
>
> ### Question 59-21
> Find the Fisher information $I_n$ in a sample of $n = 10$ from $N(\mu, 1)$ (for $\mu$, variance known). [2]
>
> > [!mine]- Worked answer
> > $I_1 = 1/\sigma^2 = 1$
> > $I_n = n I_1 = 10$
> > **Answer: $10$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
