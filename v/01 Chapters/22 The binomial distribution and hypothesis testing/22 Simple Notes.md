---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "simple"
tags: ["oc/ch22", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] **Simple** [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Simple Notes|◀ 21]] [[23 Simple Notes|23 ▶]]

# 22 · The binomial distribution and hypothesis testing (simple)

> [!lede]
> Chapter 22 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

> [!oneline] In one sentence
> $B(n, p)$ needs fixed $n$, independence and constant $p$; a test rejects $H_0$ when the p-value is below the significance level.

## What this chapter is about
The binomial distribution models counting successes in a fixed number of independent trials. Hypothesis testing then uses it to decide whether evidence is strong enough to reject a claim, such as "this coin is fair".

## The ideas in plain words
### 22.1 Discrete random variables
A random variable $X$ takes values with given probabilities that add up to $1$. Show the distribution in a table; $P(X \le x)$ is the cumulative probability.

### 22.2 The binomial distribution
$X \sim B(n, p)$ when there are $n$ trials, each a success or failure, with the same probability $p$, independently. $P(X = r) = \binom nr p^r(1 - p)^{n-r}$. Use the calculator's binomial functions for cumulative probabilities. Always state the **conditions** in context when choosing this model.

### 22.3 Hypothesis tests
$H_0$ is the "nothing has changed" claim, e.g. $p = 0.3$. $H_1$ is what you suspect: $p > 0.3$, $p < 0.3$ (one-tailed) or $p \ne 0.3$ (two-tailed). Assume $H_0$, find how likely the observed result (or more extreme) is, and compare with the **significance level**.

### 22.4 Critical regions
The critical region is the set of values that would make you reject $H_0$. Find it with cumulative probabilities so the tail probability is as close as possible to, without exceeding, the significance level. For a two-tailed test, split the significance level between the tails.

### 22.5 Conclusions
Write the conclusion in two parts: a statistical one ("reject $H_0$" or "do not reject $H_0$") and a contextual one ("there is evidence at the $5\%$ level that the coin is biased towards heads"). Never say $H_0$ is "proved" or "accepted".

## Worked example
> [!example] A coin is thrown $20$ times and shows $15$ heads. Test at $5\%$ whether it is biased towards heads.
> $H_0: p = 0.5$, $H_1: p > 0.5$. $X \sim B(20, 0.5)$. $P(X \ge 15) = 1 - P(X \le 14) = 0.0207$.
> $0.0207 < 0.05$, so reject $H_0$: there is evidence the coin is biased towards heads.

## How exams test it
- State the conditions for a binomial model in context.
- Find the critical region and the actual significance level.
- Full hypothesis test with a two-part conclusion that uses "evidence".

## Quick summary

### The binomial (22.1–22.2)
- [[22 Definitions#Binomial distribution|$B(n, p)$]]: $\binom nr p^r q^{n-r}$, mean $np$.
- $P(X \ge r) = 1 - P(X \le r - 1)$.

### Testing (22.3–22.5)
- [[22 Definitions#Null hypothesis|$H_0$]] has "="; $H_1$ has $<$, $>$ or $\ne$.
- [[22 Definitions#p-value|p-value]] $< \alpha$ ⇒ reject.
- Two tails: halve $\alpha$.
- Conclude in context, without certainty.

### Common mistakes
- $P(X > 5) = 1 - P(X \le 4)$ (should be $\le 5$).
- Writing hypotheses with $\hat p$ or numbers of successes.

### Links to related chapters
- [[23 Simple Notes|23 · The normal distribution]]: continuous tests and approximations.
- [[53 Simple Notes|53 · Statistical inference]]: the general theory.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
