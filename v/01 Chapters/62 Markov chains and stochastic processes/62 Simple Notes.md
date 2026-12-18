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
> Chapter 62 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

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

## What this chapter is about
A Markov chain is a random process where the future depends only on the present, not on the past. Chains model board games, queues, weather, web page rankings and genetics, and their long-run behaviour can be found with linear algebra.

## The ideas in plain words
### 62.1 Markov chains
The chain is described by a **transition matrix** $P$, where $p_{ij}$ is the probability of moving from state $i$ to state $j$. Each row adds up to $1$. The $n$-step transition probabilities are the entries of $P^n$.

### 62.2 Classification
States **communicate** if each can reach the other. A chain is **irreducible** if all states communicate. A state is **recurrent** if you are certain to return to it, **transient** otherwise. The **period** is the gcd of the possible return times.

### 62.3 Hitting probabilities and times
To find the probability of reaching state $A$ (or the expected time to get there), condition on the first step. This gives a system of linear equations, one per state.

### 62.4 Stationary distributions and limits
A stationary distribution satisfies $\boldsymbol\pi P = \boldsymbol\pi$ with entries summing to $1$. For an irreducible, aperiodic chain on finitely many states, $P^n$ converges and every row tends to $\boldsymbol\pi$: the long-run fraction of time in each state.

### 62.5 Continuous time
In continuous time the chain waits an exponential time in each state before jumping. It is described by a **generator** matrix $Q$, and the stationary distribution solves $\boldsymbol\pi Q = 0$. The Poisson process is the simplest example.

## Worked example
> [!example] Weather: $P = \begin{pmatrix}0.8 & 0.2\\ 0.4 & 0.6\end{pmatrix}$ (sunny, rainy). Long-run proportion of sunny days?
> $\pi_S = 0.8\pi_S + 0.4\pi_R$ gives $0.2\pi_S = 0.4\pi_R$, so $\pi_S = 2\pi_R$. With $\pi_S + \pi_R = 1$: $\pi_S = \frac23$.

> [!example] Gambler's ruin: start with £$1$, win or lose £$1$ with probability $\frac12$, stop at £$0$ or £$3$
> $h_1 = \frac12h_2$ and $h_2 = \frac12 + \frac12h_1$ (probability of reaching £$3$). Solving: $h_1 = \frac13$.

## How exams test it
- Classify states and find periods.
- Hitting probabilities and expected hitting times by first-step analysis.
- Stationary distributions and the limit of $P^n$.

## Quick summary

### Basics (62.1–62.2)
- [[62 Definitions#Transition matrix|Transition matrix]] rows sum to 1; $n$ steps = $P^n$.
- [[62 Definitions#Irreducible chain|Irreducible]], [[62 Definitions#Recurrent state|recurrent]], periodic.

### Long run (62.3–62.4)
- Hitting equations; gambler's ruin.
- [[62 Definitions#Stationary distribution|Stationary]] $\boldsymbol\pi P = \boldsymbol\pi$; $\pi_i = 1/m_i$.

### Continuous time (62.5)
- [[62 Definitions#Poisson process|Poisson process]]; generator $Q$; queues.

### Common mistakes
- Using columns instead of rows of $P$.
- Assuming convergence for periodic chains.

### Links to related chapters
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
