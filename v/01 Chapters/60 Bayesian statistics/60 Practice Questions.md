---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 60
page: "questions"
tags: ["oc/ch60", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] [[60 Simple Notes|Simple]] [[60 Derivations|Proofs]] [[60 Flashcards|Flashcards]] **Questions** [[60 Exam Paper|Paper]] [[60 Definitions|Defs]] [[60 Equations|Eqns]] [[59 Practice Questions|◀ 59]] [[61 Practice Questions|61 ▶]]

# 60 · Practice Questions

> [!lede]
> 21 questions for chapter 60

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 60})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 60-1
> A Normal($\mu$, 4) sample of size 4 has $\bar x = 10$. With prior $\mu \sim N(6, 1)$, find the posterior distribution of $\mu$. [4]
>
> > [!mine]- Mark scheme
> > - prior precision 1, data precision $\frac{4}{4} = 1$ ✓
> > - posterior precision 2, variance $\frac12$ ✓
> > - mean $\frac{1\cdot6 + 1\cdot10}{2} = 8$ ✓
> > - $\mu\mid x \sim N(8, \frac12)$ ✓
>
>
> ### Question 60-2
> Why is the posterior mean a compromise between prior mean and MLE? [2]
>
> > [!mine]- Model answer
> > In conjugate models it is a weighted average, with weight on the data growing as $n$ grows, e.g. $\frac{a + x}{a + b + n}$ blends $\frac{a}{a + b}$ and $\frac xn$.
>
>
> ### Question 60-3
> Why doesn't Metropolis–Hastings need the marginal likelihood? [2]
>
> > [!mine]- Model answer
> > It uses only the ratio of posterior densities, in which the normalising constant cancels.
>
>
> ### Question 60-4
> True or false? A 95% credible interval contains $\theta$ with posterior probability 0.95. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** That is its definition.
>
>
> ### Question 60-5
> True or false? With lots of data, the prior usually matters less. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The likelihood dominates.
>
>
> ### Question 60-6
> True or false? The posterior must be in the same family as the prior. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only for conjugate priors.
>
>
> ### Question 60-7
> True or false? An improper prior always gives an improper posterior. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Often the posterior is proper.
>
>
> ### Question 60-8
> Prior $p \sim \mathrm{Beta}(5, 4)$, data $3$ successes in $14$ trials. Find the posterior predictive probability that the next trial is a success. [3]
>
> > [!mine]- Worked answer
> > Posterior $\mathrm{Beta}(8, 15)$
> > $P(\text{success}) = E[p \mid \text{data}] = \frac{8}{23}$
> > **Answer: $\frac{8}{23}$**
>
>
> ### Question 60-9
> Prior $\mu \sim N(15, 9)$; data: $n = 25$ observations from $N(\mu, 1)$ with $\bar x = 12$. Find the posterior variance of $\mu$. [2]
>
> > [!mine]- Worked answer
> > Posterior precision $= \frac{1}{9} + \frac{25}{1} = \frac{226}{9}$
> > Variance $= \frac{9}{226}$
> > **Answer: $\frac{9}{226}$**
>
>
> ### Question 60-10
> Prior $\lambda \sim \mathrm{Gamma}(5, 4)$ (shape, rate). Poisson data: $n = 8$, $\sum x_i = 15$. Find the posterior mean of $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Posterior $\mathrm{Gamma}(5 + 15, 4 + 8) = \mathrm{Gamma}(20, 12)$
> > Mean $= 20/12 = \frac{5}{3}$
> > **Answer: $\frac{5}{3}$**
>
>
> ### Question 60-11
> Data: $2$ successes in $7$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{1}{3}$ against $H_0: p = \frac{3}{4}$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel)
> > $= \frac{(\frac{1}{3})^{2}(\frac{2}{3})^{5}}{(\frac{3}{4})^{2}(\frac{1}{4})^{5}}$
> > $= 26.6$
> > **Answer: $26.6$**
>
>
> ### Question 60-12
> A condition has prevalence $\frac{1}{10}$. A test has sensitivity $\frac{99}{100}$ and specificity $\frac{49}{50}$. Find $P(\text{condition} \mid +)$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $P(+) = P(+\mid D)P(D) + P(+\mid D^c)P(D^c)$
> > $P(D\mid +) = \frac{P(+\mid D)P(D)}{P(+)}$
> > $= 0.846$
> > **Answer: $0.846$**
>
>
> ### Question 60-13
> Prior $p \sim \mathrm{Beta}(5, 1)$, data $3$ successes in $18$ trials. Find the posterior mode (MAP estimate) of $p$. [3]
>
> > [!mine]- Worked answer
> > Posterior $\mathrm{Beta}(8, 16)$
> > Mode $= \frac{\alpha - 1}{\alpha + \beta - 2} = \frac{7}{22}$
> > **Answer: $\frac{7}{22}$**
>
>
> ### Question 60-14
> Prior $\mu \sim N(5, 4)$; data: $n = 10$ observations from $N(\mu, 9)$ with $\bar x = 0$. Find the posterior mean of $\mu$. [3]
>
> > [!mine]- Worked answer
> > Posterior precision $= \frac{1}{4} + \frac{10}{9} = \frac{49}{36}$
> > Posterior mean = precision-weighted average of prior mean and $\bar x$
> > $= \frac{45}{49}$
> > **Answer: $\frac{45}{49}$**
>
>
> ### Question 60-15
> Prior $\lambda \sim \mathrm{Gamma}(6, 4)$ (shape, rate). Poisson data: $n = 5$, $\sum x_i = 23$. Find the posterior mean of $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Posterior $\mathrm{Gamma}(6 + 23, 4 + 5) = \mathrm{Gamma}(29, 9)$
> > Mean $= 29/9 = \frac{29}{9}$
> > **Answer: $\frac{29}{9}$**
>
>
> ### Question 60-16
> Data: $5$ successes in $11$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{3}{4}$ against $H_0: p = \frac{1}{2}$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel)
> > $= \frac{(\frac{3}{4})^{5}(\frac{1}{4})^{6}}{(\frac{1}{2})^{5}(\frac{1}{2})^{6}}$
> > $= 0.119$
> > **Answer: $0.119$**
>
>
> ### Question 60-17
> A condition has prevalence $\frac{1}{1000}$. A test has sensitivity $\frac{19}{20}$ and specificity $\frac{9}{10}$. Find $P(\text{condition} \mid +)$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $P(+) = P(+\mid D)P(D) + P(+\mid D^c)P(D^c)$
> > $P(D\mid +) = \frac{P(+\mid D)P(D)}{P(+)}$
> > $= 0.00942$
> > **Answer: $0.00942$**
>
>
> ### Question 60-18
> Prior $p \sim \mathrm{Beta}(3, 1)$, data $2$ successes in $12$ trials. Find the posterior mode (MAP estimate) of $p$. [3]
>
> > [!mine]- Worked answer
> > Posterior $\mathrm{Beta}(5, 11)$
> > Mode $= \frac{\alpha - 1}{\alpha + \beta - 2} = \frac{2}{7}$
> > **Answer: $\frac{2}{7}$**
>
>
> ### Question 60-19
> Prior $\mu \sim N(3, 4)$; data: $n = 1$ observations from $N(\mu, 4)$ with $\bar x = 5$. Find the posterior variance of $\mu$. [2]
>
> > [!mine]- Worked answer
> > Posterior precision $= \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$
> > Variance $= 2$
> > **Answer: $2$**
>
>
> ### Question 60-20
> Prior $\lambda \sim \mathrm{Gamma}(2, 2)$ (shape, rate). Poisson data: $n = 9$, $\sum x_i = 32$. Find the posterior mean of $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Posterior $\mathrm{Gamma}(2 + 32, 2 + 9) = \mathrm{Gamma}(34, 11)$
> > Mean $= 34/11 = \frac{34}{11}$
> > **Answer: $\frac{34}{11}$**
>
>
> ### Question 60-21
> Data: $6$ successes in $6$ Bernoulli trials. Find the Bayes factor $B_{10}$ for $H_1: p = \frac{2}{3}$ against $H_0: p = \frac{1}{3}$ (3 s.f.). [3]
>
> > [!mine]- Worked answer
> > $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel)
> > $= \frac{(\frac{2}{3})^{6}(\frac{1}{3})^{0}}{(\frac{1}{3})^{6}(\frac{2}{3})^{0}}$
> > $= 64$
> > **Answer: $64$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
