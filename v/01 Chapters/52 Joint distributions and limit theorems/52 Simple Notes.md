---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 52
page: "simple"
tags: ["oc/ch52", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] **Simple** [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] [[52 Practice Questions|Questions]] [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Simple Notes|◀ 51]] [[53 Simple Notes|53 ▶]]

# 52 · Joint distributions and limit theorems (simple)

> [!lede]
> Chapter 52 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 52})
```

> [!oneline] In one sentence
> Integrate the joint density for marginals and probabilities, measure dependence with covariance, and use the CLT to treat averages as normal.

## What this chapter is about
Real problems involve several random quantities at once. This chapter handles joint distributions, how variables move together, conditioning on information, sums of variables, and the two great limit theorems: the law of large numbers and the central limit theorem.

## The ideas in plain words
### 52.1 Joint distributions
A joint pmf or density describes $(X, Y)$ together. The **marginal** of $X$ comes from summing or integrating out $Y$. $X$ and $Y$ are independent exactly when the joint factorises: $f(x, y) = f_X(x)f_Y(y)$.

### 52.2 Covariance and correlation
$\text{Cov}(X, Y) = E[XY] - E[X]E[Y]$, and correlation $\rho = \frac{\text{Cov}}{\sigma_X\sigma_Y}$ lies in $[-1, 1]$. Independent implies zero covariance, but not the other way round.

### 52.3 Conditional expectation
$E[X \mid Y]$ is the best guess of $X$ once $Y$ is known. The **tower law** $E[X] = E[E[X \mid Y]]$ and the law of total variance split hard calculations into stages.

### 52.4 Sums and transformations
$\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. For independent variables the MGF of a sum is the product of MGFs. For a change of variables in 2D, multiply by the absolute value of the **Jacobian**.

### 52.5 Limit theorems
**Law of large numbers**: the sample mean converges to $\mu$. **Central limit theorem**: for large $n$, $\bar X$ is approximately $N\left(\mu, \frac{\sigma^2}{n}\right)$, whatever the original distribution.

## Worked example
> [!example] $X$ and $Y$ independent, $\text{Var}(X) = 4$, $\text{Var}(Y) = 9$. Find $\text{Var}(2X - Y)$.
> $4 \times 4 + 9 = 25$ (variances add, even for a difference).

> [!example] $100$ dice are rolled. Approximate $P(\text{total} > 370)$.
> One die: $\mu = 3.5$, $\sigma^2 = \frac{35}{12}$. Total $\approx N(350, 291.7)$, $\sigma \approx 17.08$. $P(T > 370.5) = P(Z > 1.20) \approx 0.115$.

## How exams test it
- Find marginals, check independence and compute covariance from a joint density.
- Tower law problems (random number of random variables).
- Central limit theorem approximations.

## Quick summary

### Joint (52.1–52.3)
- [[52 Definitions#Marginal distribution|Marginal]]: integrate out. Independent: density factorises.
- [[52 Definitions#Covariance|Covariance]]; tower property.

### Sums (52.4)
- Convolution or MGFs; Jacobian for transformations.

### Limits (52.5)
- [[52 Definitions#Law of large numbers|LLN]]: averages settle. [[52 Definitions#Central limit theorem|CLT]]: averages are normal.

### Common mistakes
- Assuming zero correlation means independence.
- Forgetting the $\sqrt n$ in the CLT.

### Links to related chapters
- [[45 Simple Notes|45 · Probability and random variables]]: single variables.
- [[53 Simple Notes|53 · Statistical inference]]: using the CLT for confidence intervals.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 52})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 52, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
