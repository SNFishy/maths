---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 59
page: "simple"
tags: ["oc/ch59", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 59"]]})
```

> [!tabs]
> [[59 Source Notes|Source]] **Simple** [[59 Derivations|Proofs]] [[59 Flashcards|Flashcards]] [[59 Practice Questions|Questions]] [[59 Exam Paper|Paper]] [[59 Definitions|Defs]] [[59 Equations|Eqns]] [[58 Simple Notes|◀ 58]] [[60 Simple Notes|60 ▶]]

# 59 · Likelihood theory (simple)

> [!lede]
> Short notes for chapter 59: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 59, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 59})
```

> [!oneline] In one sentence
> Maximise the log-likelihood; its curvature (Fisher information) gives the standard error, the Cramér–Rao bound, and with Wilks' theorem the likelihood ratio test.

## Estimation (59.1–59.3)
- [[59 Definitions#Score function|Score]] $= 0$ gives the [[59 Definitions#Maximum likelihood estimator|MLE]].
- [[59 Definitions#Fisher information|Fisher information]] $= -E[\ell'']$; CRLB $\frac1{I_n}$.

## Asymptotics and tests (59.4–59.5)
- MLE $\approx N(\theta, I_n^{-1})$; Wald intervals.
- [[59 Definitions#Likelihood ratio test|LRT]]: $2\Delta\ell \approx \chi^2_r$.

## Common mistakes
- Maximising $L$ by differentiating the product (use logs).
- Using the wrong degrees of freedom in Wilks' theorem.

## Links to related chapters
- [[53 Simple Notes|53 · Statistical inference]]: estimators and tests.
- [[60 Simple Notes|60 · Bayesian statistics]]: the likelihood meets a prior.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 59})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 59, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
