---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 62
page: "simple"
tags: ["oc/ch62", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> [[62 Source Notes|Source]] **Simple** [[62 Derivations|Proofs]] [[62 Flashcards|Flashcards]] [[62 Practice Questions|Questions]] [[62 Exam Paper|Paper]] [[62 Definitions|Defs]] [[62 Equations|Eqns]] [[61 Simple Notes|◀ 61]]

# 62 · Markov chains and stochastic processes (simple)

> [!lede]
> Short notes for chapter 62: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 62, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 62})
```

> [!oneline] In one sentence
> The future depends only on the present: multiply by $P$ to step forward, solve $\boldsymbol\pi P = \boldsymbol\pi$ for the long run, and set up linear equations for hitting probabilities.

## Basics (62.1–62.2)
- [[62 Definitions#Transition matrix|Transition matrix]] rows sum to 1; $n$ steps = $P^n$.
- [[62 Definitions#Irreducible chain|Irreducible]], [[62 Definitions#Recurrent state|recurrent]], periodic.

## Long run (62.3–62.4)
- Hitting equations; gambler's ruin.
- [[62 Definitions#Stationary distribution|Stationary]] $\boldsymbol\pi P = \boldsymbol\pi$; $\pi_i = 1/m_i$.

## Continuous time (62.5)
- [[62 Definitions#Poisson process|Poisson process]]; generator $Q$; queues.

## Common mistakes
- Using columns instead of rows of $P$.
- Assuming convergence for periodic chains.

## Links to related chapters
- [[43 Simple Notes|43 · Eigenvalues and diagonalisation]]: $\boldsymbol\pi$ is a left eigenvector with eigenvalue 1.
- [[60 Simple Notes|60 · Bayesian statistics]]: MCMC uses Markov chains.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 62})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 62, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
