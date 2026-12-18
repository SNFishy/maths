---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 59
page: "eqns"
tags: ["oc/ch59", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] [[59 Simple Notes|Simple]] [[59 Derivations|Proofs]] [[59 Flashcards|Flashcards]] [[59 Practice Questions|Questions]] [[59 Exam Paper|Paper]] [[59 Definitions|Defs]] **Eqns** [[58 Equations|◀ 58]] [[60 Equations|60 ▶]]

# 59 · Equations

> [!hero] Chapter 59: Likelihood theory

> [!lede]
> Chapter 59: Likelihood theory

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Score and information
$$ U(\theta) = \ell'(\theta), \qquad I(\theta) = -E\big[\ell''(\theta)\big] $$
where $\ell$ is the log-likelihood.
Use to find MLEs and their variances.

### Cramér–Rao bound
$$ \mathrm{Var}(\tilde\theta) \ge \frac{1}{nI_1(\theta)} $$
where $\tilde\theta$ is unbiased.
Use to judge efficiency.

### Asymptotic normality of the MLE
$$ \hat\theta \approx N\left(\theta, \frac{1}{I_n(\theta)}\right) $$
where $n$ is large and regularity holds.
Use for Wald intervals and tests.

### Wilks' theorem
$$ 2\big[\ell(\hat\theta) - \ell(\hat\theta_0)\big] \xrightarrow{d} \chi^2_r $$
where $r$ is the number of constraints under $H_0$.
Use for likelihood ratio tests.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
