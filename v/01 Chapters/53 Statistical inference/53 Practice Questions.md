---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 53
page: "questions"
tags: ["oc/ch53", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 53"]]})
```

> [!tabs]
> [[53 Source Notes|Source]] [[53 Simple Notes|Simple]] [[53 Derivations|Proofs]] [[53 Flashcards|Flashcards]] **Questions** [[53 Exam Paper|Paper]] [[53 Definitions|Defs]] [[53 Equations|Eqns]] [[52 Practice Questions|◀ 52]] [[54 Practice Questions|54 ▶]]

# 53 · Practice Questions

> [!lede]
> 21 questions for chapter 53

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 53})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 53-1
> A sample of 25 has $\bar x = 102$ and $s = 10$. Test $H_0: \mu = 100$ against $H_1: \mu > 100$ at 5%. [4]
>
> > [!mine]- Mark scheme
> > - $t = \frac{102 - 100}{10/5} = 1$ ✓
> > - critical $t_{24} = 1.711$ ✓
> > - $1 < 1.711$, do not reject $H_0$ ✓
> > - insufficient evidence that $\mu > 100$ ✓
>
>
> ### Question 53-2
> Why does $S^2$ divide by $n - 1$? [2]
>
> > [!mine]- Model answer
> > Deviations are measured from $\bar X$, which is fitted to the data, so they are slightly too small; $E[\sum(X_i - \bar X)^2] = (n - 1)\sigma^2$.
>
>
> ### Question 53-3
> Why use the $t$ distribution instead of $z$ when $\sigma$ is unknown? [2]
>
> > [!mine]- Model answer
> > Estimating $\sigma$ by $s$ adds extra variability, giving heavier tails than the normal, especially for small $n$.
>
>
> ### Question 53-4
> True or false? Decreasing $\alpha$ always increases power. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It usually decreases power.
>
>
> ### Question 53-5
> True or false? A 95% CI computed from data contains $\mu$ with probability 0.95. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The procedure has 95% coverage; a given interval either contains $\mu$ or not.
>
>
> ### Question 53-6
> True or false? $\bar X$ is an unbiased estimator of $\mu$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $E[\bar X] = \mu$.
>
>
> ### Question 53-7
> True or false? A biased estimator can have smaller MSE than an unbiased one. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** If its variance is much smaller.
>
>
> ### Question 53-8
> A sample of $16$ from $N(\mu, 3^2)$ has mean $88.4$. Find a $95\%$ confidence interval for $\mu$ (3 s.f.). Type lower, upper. [3]
>
> > [!mine]- Worked answer
> > $z = 1.960$
> > $\bar x \pm z\dfrac{\sigma}{\sqrt n} = 88.4 \pm 1.470$
> > $(86.9, 89.9)$
> > **Answer: $(86.9, 89.9)$**
>
>
> ### Question 53-9
> A sample of $8$ has $\bar x = 6.63$ and $s = 7.69$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $t_{7}(0.975) = 2.365$
> > $t\dfrac{s}{\sqrt n} = 6.43$
> > **Answer: $6.43$**
>
>
> ### Question 53-10
> Find the maximum likelihood estimate of the exponential rate $\lambda$ from the data 2.3, 0.7, 4.4, 1.4, 2.1, 2.4, 1.2. (3 s.f.) [3]
>
> > [!mine]- Worked answer
> > Write the log-likelihood, differentiate and set to zero.
> > $\hat{} = 1/\bar x = 0.483$
> > **Answer: $0.483$**
>
>
> ### Question 53-11
> How large a sample is needed so that a $99\%$ confidence interval for $\mu$ has half-width at most $1$, when $\sigma = 9$? [3]
>
> > [!mine]- Worked answer
> > $z\dfrac{\sigma}{\sqrt n} \le 1$
> > $n \ge \left(\dfrac{2.576\times9}{1}\right)^2 = 537.43$
> > $n = 538$
> > **Answer: $538$**
>
>
> ### Question 53-12
> A die-like experiment with $5$ equally likely outcomes gives observed counts 6, 4, 6, 7, 32. Find the $\chi^2$ test statistic (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > Expected count $11$ each
> > $\chi^2 = \sum\dfrac{(O - E)^2}{E}$
> > $= 50.5$
> > **Answer: $50.5$**
>
>
> ### Question 53-13
> An estimator has bias $1$ and variance $1$. Find its mean squared error. [1]
>
> > [!mine]- Worked answer
> > MSE $=$ Var $+$ bias$^2$
> > $= 2$
> > **Answer: $2$**
>
>
> ### Question 53-14
> A sample of $25$ from $N(\mu, 8^2)$ has mean $18.7$. Find a $95\%$ confidence interval for $\mu$ (3 s.f.). Type lower, upper. [3]
>
> > [!mine]- Worked answer
> > $z = 1.960$
> > $\bar x \pm z\dfrac{\sigma}{\sqrt n} = 18.7 \pm 3.136$
> > $(15.6, 21.8)$
> > **Answer: $(15.6, 21.8)$**
>
>
> ### Question 53-15
> A sample of $20$ has $\bar x = 48.45$ and $s = 4.19$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $t_{19}(0.975) = 2.093$
> > $t\dfrac{s}{\sqrt n} = 1.96$
> > **Answer: $1.96$**
>
>
> ### Question 53-16
> Find the maximum likelihood estimate of the Poisson rate $\lambda$ from the data 5, 5, 1, 2, 2. (3 s.f.) [3]
>
> > [!mine]- Worked answer
> > Write the log-likelihood, differentiate and set to zero.
> > $\hat{} = \bar x = 3$
> > **Answer: $3$**
>
>
> ### Question 53-17
> How large a sample is needed so that a $99\%$ confidence interval for $\mu$ has half-width at most $1$, when $\sigma = 17$? [3]
>
> > [!mine]- Worked answer
> > $z\dfrac{\sigma}{\sqrt n} \le 1$
> > $n \ge \left(\dfrac{2.576\times17}{1}\right)^2 = 1917.49$
> > $n = 1918$
> > **Answer: $1918$**
>
>
> ### Question 53-18
> A die-like experiment with $4$ equally likely outcomes gives observed counts 7, 6, 13, 26. Find the $\chi^2$ test statistic (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > Expected count $13$ each
> > $\chi^2 = \sum\dfrac{(O - E)^2}{E}$
> > $= 19.5$
> > **Answer: $19.5$**
>
>
> ### Question 53-19
> An estimator has bias $0.2$ and variance $3$. Find its mean squared error. [1]
>
> > [!mine]- Worked answer
> > MSE $=$ Var $+$ bias$^2$
> > $= 3.04$
> > **Answer: $3.04$**
>
>
> ### Question 53-20
> A sample of $16$ from $N(\mu, 10^2)$ has mean $97.6$. Find a $95\%$ confidence interval for $\mu$ (3 s.f.). Type lower, upper. [3]
>
> > [!mine]- Worked answer
> > $z = 1.960$
> > $\bar x \pm z\dfrac{\sigma}{\sqrt n} = 97.6 \pm 4.900$
> > $(92.7, 102)$
> > **Answer: $(92.7, 102)$**
>
>
> ### Question 53-21
> A sample of $20$ has $\bar x = 45.88$ and $s = 4.2$. Find the half-width of the $95\%$ $t$-interval for $\mu$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $t_{19}(0.975) = 2.093$
> > $t\dfrac{s}{\sqrt n} = 1.97$
> > **Answer: $1.97$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
