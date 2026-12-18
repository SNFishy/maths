---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "source"
tags: ["oc/ch22", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> **Source** [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Source Notes|◀ 21]] [[23 Source Notes|23 ▶]]

# 22 · The binomial distribution and hypothesis testing

> [!lede]
> The full notes for chapter 22, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 22 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), Core Statistics and Hogg's Probability and Statistical Inference, with worked examples and exam links.
>
> **Read alongside:** Hogg, McKean and Craig, chapter 3.1 (the binomial distribution) and chapter 4.5 (introduction to hypothesis testing); Wasserman, *All of Statistics*, chapter 2 and chapter 10.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

## Contents
[[#22.1 Discrete random variables|22.1]] · [[#22.2 The binomial distribution|22.2]] · [[#22.3 Hypothesis tests|22.3]] · [[#22.4 Critical regions|22.4]] · [[#22.5 Conclusions|22.5]]

## 22.1 Discrete random variables

> [!sec]- Read 22.1
> A **discrete random variable** $X$ takes values $x_i$ with probabilities $P(X = x_i)$ summing to 1. A **discrete uniform** distribution gives equal probability to each of $n$ values.
>
> $E(X) = \sum xP(X = x)$ is the long-run average; $\operatorname{Var}(X) = E(X^2) - [E(X)]^2$. For a discrete uniform distribution on $1, \dots, n$, $E(X) = \frac{n + 1}2$ and $\operatorname{Var}(X) = \frac{n^2 - 1}{12}$.
>
> > [!example] A probability distribution with an unknown
> > $P(X = x) = kx$ for $x = 1, 2, 3, 4$. $k(1 + 2 + 3 + 4) = 1$, so $k = \frac1{10}$. $E(X) = \frac{1 + 4 + 9 + 16}{10} = 3$; $E(X^2) = \frac{1 + 8 + 27 + 64}{10} = 10$; $\operatorname{Var}(X) = 1$.


## 22.2 The binomial distribution

> [!sec]- Read 22.2
> $X \sim B(n, p)$ if there are $n$ **independent** trials, each a success with the **same probability** $p$, and $X$ counts successes. Then $P(X = r) = \binom nr p^r(1 - p)^{n-r}$, with $E(X) = np$ and $\mathrm{Var}(X) = np(1 - p)$. Use cumulative tables or a calculator for $P(X \le r)$; remember $P(X \ge r) = 1 - P(X \le r - 1)$.
>
> > [!example] $X \sim B(10, 0.3)$
> > $P(X = 2) = \binom{10}{2}(0.3)^2(0.7)^8 \approx 0.2335$.
>
> Check the conditions in context: a fixed number of trials, two outcomes, constant $p$, independence. Drawing without replacement from a small population breaks the constant-$p$ condition.
>
> > [!example] Cumulative probabilities
> > $X \sim B(20, 0.35)$. $P(X \le 5) = 0.2454$ (tables or calculator). $P(4 < X < 9) = P(X \le 8) - P(X \le 4) = 0.7624 - 0.1182 = 0.6442$. Translate inequalities carefully: $P(X \ge 6) = 1 - P(X \le 5)$.
>
> > [!example] Find the smallest $n$ such that $P(\text{at least one six}) > 0.95$
> > $1 - (\frac56)^n > 0.95 \Rightarrow n > \frac{\ln0.05}{\ln(5/6)} = 16.4$, so $n = 17$ rolls.


## 22.3 Hypothesis tests

> [!sec]- Read 22.3
> The **null hypothesis** $H_0$ states the parameter value ($p = p_0$); the **alternative** $H_1$ is $p > p_0$, $p < p_0$ (one-tailed) or $p \ne p_0$ (two-tailed). Assume $H_0$ and find the **p-value**, the probability of a result at least as extreme as observed. If it is less than the **significance level** $\alpha$, reject $H_0$. For two-tailed tests, compare each tail with $\frac\alpha2$.
>
> The logic is proof by contradiction with uncertainty: assume $H_0$, and if the data would be very unlikely under $H_0$ (p-value below the significance level), we have evidence against it. Hypotheses are always about the **population parameter** $p$, not the sample.
>
> > [!example] One-tailed test
> > A manufacturer claims 20% of seeds fail. In a sample of 25, 9 fail. Test at 5% whether the failure rate is higher. $H_0: p = 0.2$, $H_1: p > 0.2$, $X \sim B(25, 0.2)$. $P(X \ge 9) = 1 - 0.9532 = 0.0468 < 0.05$: reject $H_0$; there is evidence at the 5% level that more than 20% fail.


## 22.4 Critical regions

> [!sec]- Read 22.4
> The **critical region** is the set of values that lead to rejecting $H_0$. Its boundary is the **critical value**. The **actual significance level** is the probability of landing in the critical region when $H_0$ is true; for discrete distributions it is at most $\alpha$.
>
> > [!example] Testing a coin
> > $H_0: p = 0.5$, $H_1: p > 0.5$, $n = 20$, 5%. $P(X \ge 15) = 0.0207$, $P(X \ge 14) = 0.0577$. Critical region $X \ge 15$.
>
> For a two-tailed test at 5%, put (at most) 2.5% in **each** tail. The actual significance level is usually less than the nominal one because the binomial is discrete.
>
> > [!example] Two-tailed critical region
> > $X \sim B(30, 0.4)$, 5% two-tailed. Lower tail: $P(X \le 6) = 0.0172$, $P(X \le 7) = 0.0435$, so $X \le 6$. Upper tail: $P(X \ge 18) = 0.0212$, $P(X \ge 17) = 0.0481$, so $X \ge 18$. Critical region $X \le 6$ or $X \ge 18$; actual significance level $0.0172 + 0.0212 = 0.0384$.


## 22.5 Conclusions

> [!sec]- Read 22.5
> Conclude in context and non-assertively: "there is sufficient evidence at the 5% level to suggest the coin is biased towards heads". Never "prove" $H_0$.
>
> Two kinds of error: **Type I** — rejecting a true $H_0$ (its probability is the actual significance level); **Type II** — failing to reject a false $H_0$. Lowering the significance level makes Type I errors rarer and Type II errors more common.

## Key Terms

[[22 Definitions#Discrete random variable|discrete random variable]], [[22 Definitions#Binomial distribution|binomial distribution]], [[22 Definitions#Null hypothesis|null hypothesis]], [[22 Definitions#Alternative hypothesis|alternative hypothesis]], [[22 Definitions#Significance level|significance level]], [[22 Definitions#p-value|p-value]], [[22 Definitions#Critical region|critical region]], [[22 Definitions#Actual significance level|actual significance level]]

## Summary

$B(n, p)$ counts successes in $n$ independent trials; hypothesis tests decide whether data are surprising under $H_0$.

---
Worked problems are in [[22 Practice Questions]] and the chapter paper is [[22 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
