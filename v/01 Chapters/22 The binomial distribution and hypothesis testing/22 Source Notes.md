---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "source"
tags: ["oc/ch22", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> **Source** [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Source Notes|◀ 21]] [[23 Source Notes|23 ▶]]

# 22 · The binomial distribution and hypothesis testing

> [!lede]
> The full notes for chapter 22, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 22 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), Core Statistics and Hogg's Probability and Statistical Inference, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

## Contents
[[#22.1 Discrete random variables|22.1]] · [[#22.2 The binomial distribution|22.2]] · [[#22.3 Hypothesis tests|22.3]] · [[#22.4 Critical regions|22.4]] · [[#22.5 Conclusions|22.5]]

## 22.1 Discrete random variables

> [!sec]- Read 22.1
> A **discrete random variable** $X$ takes values $x_i$ with probabilities $P(X = x_i)$ summing to 1. A **discrete uniform** distribution gives equal probability to each of $n$ values.


## 22.2 The binomial distribution

> [!sec]- Read 22.2
> $X \sim B(n, p)$ if there are $n$ **independent** trials, each a success with the **same probability** $p$, and $X$ counts successes. Then $P(X = r) = \binom nr p^r(1 - p)^{n-r}$, with $E(X) = np$ and $\mathrm{Var}(X) = np(1 - p)$. Use cumulative tables or a calculator for $P(X \le r)$; remember $P(X \ge r) = 1 - P(X \le r - 1)$.
>
> > [!example] $X \sim B(10, 0.3)$
> > $P(X = 2) = \binom{10}{2}(0.3)^2(0.7)^8 \approx 0.2335$.


## 22.3 Hypothesis tests

> [!sec]- Read 22.3
> The **null hypothesis** $H_0$ states the parameter value ($p = p_0$); the **alternative** $H_1$ is $p > p_0$, $p < p_0$ (one-tailed) or $p \ne p_0$ (two-tailed). Assume $H_0$ and find the **p-value**, the probability of a result at least as extreme as observed. If it is less than the **significance level** $\alpha$, reject $H_0$. For two-tailed tests, compare each tail with $\frac\alpha2$.


## 22.4 Critical regions

> [!sec]- Read 22.4
> The **critical region** is the set of values that lead to rejecting $H_0$. Its boundary is the **critical value**. The **actual significance level** is the probability of landing in the critical region when $H_0$ is true; for discrete distributions it is at most $\alpha$.
>
> > [!example] Testing a coin
> > $H_0: p = 0.5$, $H_1: p > 0.5$, $n = 20$, 5%. $P(X \ge 15) = 0.0207$, $P(X \ge 14) = 0.0577$. Critical region $X \ge 15$.


## 22.5 Conclusions

> [!sec]- Read 22.5
> Conclude in context and non-assertively: "there is sufficient evidence at the 5% level to suggest the coin is biased towards heads". Never "prove" $H_0$.

## Key Terms

[[22 Definitions#Discrete random variable|discrete random variable]], [[22 Definitions#Binomial distribution|binomial distribution]], [[22 Definitions#Null hypothesis|null hypothesis]], [[22 Definitions#Alternative hypothesis|alternative hypothesis]], [[22 Definitions#Significance level|significance level]], [[22 Definitions#p-value|p-value]], [[22 Definitions#Critical region|critical region]], [[22 Definitions#Actual significance level|actual significance level]]

## Summary

$B(n, p)$ counts successes in $n$ independent trials; hypothesis tests decide whether data are surprising under $H_0$.

---
Worked problems are in [[22 Practice Questions]] and the chapter paper is [[22 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
