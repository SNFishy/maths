---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 62
page: "source"
tags: ["oc/ch62", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> **Source** [[62 Simple Notes|Simple]] [[62 Derivations|Proofs]] [[62 Flashcards|Flashcards]] [[62 Practice Questions|Questions]] [[62 Exam Paper|Paper]] [[62 Definitions|Defs]] [[62 Equations|Eqns]] [[61 Source Notes|◀ 61]]

# 62 · Markov chains and stochastic processes

> [!lede]
> The full notes for chapter 62, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 62 · Source Notes
> Written for this site from standard third-year probability courses and Wasserman's All of Statistics, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 62, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 62})
```

## Contents
[[#62.1 Markov chains|62.1]] · [[#62.2 Classification|62.2]] · [[#62.3 Hitting probabilities and times|62.3]] · [[#62.4 Stationary distributions and limits|62.4]] · [[#62.5 Continuous time|62.5]]

## 62.1 Markov chains

> [!sec]- Read 62.1
> A **Markov chain** $(X_n)$ on states $S$ has $P(X_{n+1} = j \mid X_n = i, \text{past}) = p_{ij}$: the future depends only on the present. The **transition matrix** $P$ has rows summing to 1. $n$-step probabilities are $P^n$ (**Chapman–Kolmogorov**), and a distribution row vector evolves as $\boldsymbol\mu_{n+1} = \boldsymbol\mu_nP$.
>
> A Markov chain has $P(X_{n+1} = j \mid X_n = i, \text{past}) = p_{ij}$: the future depends only on the present. The $n$-step probabilities are the entries of $P^n$ (**Chapman–Kolmogorov**), and a distribution row vector evolves as $\boldsymbol\pi_{n+1} = \boldsymbol\pi_nP$.
>
> > [!example] Weather
> > States Sunny, Rainy with $P = \begin{pmatrix}0.8 & 0.2\\0.4 & 0.6\end{pmatrix}$. If sunny today, $P(\text{sunny in 2 days}) = 0.8^2 + 0.2\times0.4 = 0.72$.


## 62.2 Classification

> [!sec]- Read 62.2
> $j$ is **accessible** from $i$ if $p_{ij}^{(n)} > 0$ for some $n$; states **communicate** if each is accessible from the other. Communicating classes partition $S$; the chain is **irreducible** if there is one class. State $i$ is **recurrent** if the chain returns with probability 1, **transient** otherwise; recurrent states are **positive** recurrent if the mean return time is finite. The **period** is $\gcd\{n : p_{ii}^{(n)} > 0\}$; **aperiodic** if 1.
>
> States **communicate** if each can reach the other; communicating classes partition the state space. A class is **recurrent** (return is certain) or **transient**; in a finite chain the closed classes are recurrent. The **period** of a state is the gcd of possible return times; a chain is **aperiodic** if all periods are $1$.
>
> > [!example] Simple random walk on $\mathbb Z$
> > With $p = \frac12$ it is recurrent (you return to $0$ with probability $1$), though the expected return time is infinite (null recurrent). With $p \ne \frac12$ it is transient. Every state has period $2$.


## 62.3 Hitting probabilities and times

> [!sec]- Read 62.3
> Let $h_i$ be the probability of ever hitting a set $A$ from $i$: $h_i = 1$ for $i \in A$, $h_i = \sum_jp_{ij}h_j$ otherwise (minimal non-negative solution). Mean hitting times: $k_i = 1 + \sum_jp_{ij}k_j$. **Gambler's ruin** with $p \ne q$: $P(\text{reach }N\text{ from }i) = \frac{1 - (q/p)^i}{1 - (q/p)^N}$; with $p = q$ it is $\frac iN$.
>
> **First-step analysis**: condition on the first move. For hitting probabilities $h_i = \sum_jp_{ij}h_j$ with $h = 1$ on the target; for expected hitting times $k_i = 1 + \sum_jp_{ij}k_j$ with $k = 0$ on the target.
>
> > [!example] Gambler's ruin
> > Start with $£i$, win or lose $£1$ with probability $\frac12$ each, stop at $£0$ or $£N$. $h_i = \frac12(h_{i-1} + h_{i+1})$ with $h_0 = 0$, $h_N = 1$ gives $h_i = \frac iN$. The expected duration satisfies $k_i = 1 + \frac12(k_{i-1} + k_{i+1})$, giving $k_i = i(N - i)$. Starting with $£10$ against a target of $£20$: probability $\frac12$, expected $100$ bets.


## 62.4 Stationary distributions and limits

> [!sec]- Read 62.4
> $\boldsymbol\pi$ is **stationary** if $\boldsymbol\pi P = \boldsymbol\pi$, $\sum\pi_i = 1$. An irreducible chain has a unique stationary distribution iff positive recurrent, and then $\pi_i = \frac{1}{m_i}$ (mean return time). If also aperiodic, $p_{ij}^{(n)} \to \pi_j$ (**convergence theorem**), and the **ergodic theorem** says long-run time fractions equal $\pi$. **Detailed balance** $\pi_ip_{ij} = \pi_jp_{ji}$ implies stationarity (reversible chains; the basis of MCMC).
>
> > [!example] Two-state chain
> > $P = \begin{pmatrix}1 - a & a\\b & 1 - b\end{pmatrix}$: $\boldsymbol\pi = \left(\frac{b}{a + b}, \frac{a}{a + b}\right)$.
>
> A **stationary distribution** solves $\boldsymbol\pi P = \boldsymbol\pi$, $\sum\pi_i = 1$. For an irreducible aperiodic finite chain, $P^n$ converges to a matrix with every row $\boldsymbol\pi$, whatever the start, and $\pi_i = \frac{1}{\text{mean return time to } i}$. **Detailed balance** $\pi_ip_{ij} = \pi_jp_{ji}$ is a quick sufficient condition (and is what MCMC is built on).
>
> > [!example] Weather, long run
> > $\pi_S = 0.8\pi_S + 0.4\pi_R$ gives $\pi_S = 2\pi_R$, so $\boldsymbol\pi = (\frac23, \frac13)$: two-thirds of days are sunny in the long run, and the mean time between rainy days is $3$ days.


## 62.5 Continuous time

> [!sec]- Read 62.5
> A **Poisson process** of rate $\lambda$ has independent increments with $N(t) \sim$ Poisson($\lambda t$) and exponential($\lambda$) inter-arrival times; superposition adds rates, thinning with probability $p$ gives rate $p\lambda$. A continuous-time Markov chain has a **generator** $Q$ (rows sum to 0), holding times exponential with rate $-q_{ii}$, and stationary distribution solving $\boldsymbol\pi Q = \mathbf 0$. Birth–death chains and M/M/1 queues ($\rho = \frac\lambda\mu < 1$, $\pi_n = (1 - \rho)\rho^n$) are key examples.
>
> In continuous time, a chain jumps at exponential times with **generator** $Q$ (off-diagonal rates $q_{ij}$, rows summing to $0$); $P(t) = e^{tQ}$ and stationary distributions solve $\boldsymbol\pi Q = \mathbf 0$. The **Poisson process** of rate $\lambda$ has independent increments with $N(t) \sim \text{Po}(\lambda t)$ and exponential gaps. **Birth–death** chains and queues are the standard examples.
>
> > [!example] M/M/1 queue
> > Customers arrive at rate $\lambda$ and are served at rate $\mu > \lambda$. Detailed balance gives $\pi_n = (1 - \rho)\rho^n$ with $\rho = \frac\lambda\mu$, so the mean number in the system is $\frac{\rho}{1 - \rho}$. With $\lambda = 4$, $\mu = 5$ per hour: $\rho = 0.8$ and on average $4$ customers are present.

## Key Terms

[[62 Definitions#Markov property|markov property]], [[62 Definitions#Transition matrix|transition matrix]], [[62 Definitions#Communicating class|communicating class]], [[62 Definitions#Irreducible chain|irreducible chain]], [[62 Definitions#Recurrent state|recurrent state]], [[62 Definitions#Transient state|transient state]], [[62 Definitions#Period|period]], [[62 Definitions#Stationary distribution|stationary distribution]], [[62 Definitions#Poisson process|poisson process]]

## Summary

Markov chains move by a transition matrix; classify states, find stationary distributions, hitting probabilities and limits, then meet Poisson processes and continuous-time chains.

---
Worked problems are in [[62 Practice Questions]] and the chapter paper is [[62 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 62})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 62, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
