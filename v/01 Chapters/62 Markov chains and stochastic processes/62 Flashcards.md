---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 62
page: "flashcards"
tags: ["oc/ch62", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> [[62 Source Notes|Source]] [[62 Simple Notes|Simple]] [[62 Derivations|Proofs]] **Flashcards** [[62 Practice Questions|Questions]] [[62 Exam Paper|Paper]] [[62 Definitions|Defs]] [[62 Equations|Eqns]] [[61 Flashcards|◀ 61]]

# 62 · Flashcards

> [!lede]
> 63 flashcards for chapter 62. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch62/definitions
Define: Markov property::The future is independent of the past given the present.
Define: Transition matrix::The matrix $P$ with $p_{ij} = P(X_{n+1} = j\mid X_n = i)$.
Define: Communicating class::A maximal set of states each accessible from the others.
Define: Irreducible chain::A chain with a single communicating class.
Define: Recurrent state::A state the chain returns to with probability 1.
Define: Transient state::A state with return probability less than 1.
Define: Period::$\gcd\{n \ge 1 : p_{ii}^{(n)} > 0\}$.
Define: Stationary distribution::A distribution $\boldsymbol\pi$ with $\boldsymbol\pi P = \boldsymbol\pi$.
Define: Poisson process::A counting process with independent Poisson increments and exponential gaps.

## Name the term
#flashcards/oc/ch62/terms
Which term means: The future is independent of the past given the present.::Markov property
Which term means: The matrix $P$ with $p_{ij} = P(X_{n+1} = j\mid X_n = i)$.::Transition matrix
Which term means: A maximal set of states each accessible from the others.::Communicating class
Which term means: A chain with a single communicating class.::Irreducible chain
Which term means: A state the chain returns to with probability 1.::Recurrent state
Which term means: A state with return probability less than 1.::Transient state
Which term means: $\gcd\{n \ge 1 : p_{ii}^{(n)} > 0\}$.::Period
Which term means: A distribution $\boldsymbol\pi$ with $\boldsymbol\pi P = \boldsymbol\pi$.::Stationary distribution
Which term means: A counting process with independent Poisson increments and exponential gaps.::Poisson process

## Equations
#flashcards/oc/ch62/equations
Write the equation for: Chapman–Kolmogorov::$p_{ij}^{(m+n)} = \sum_kp_{ik}^{(m)}p_{kj}^{(n)}, \qquad P^{(n)} = P^n$
In $p_{ij}^{(m+n)} = \sum_kp_{ik}^{(m)}p_{kj}^{(n)}, \qquad P^{(n)} = P^n$, what does each symbol mean?::the chain is time-homogeneous.
When do you use: Chapman–Kolmogorov?::Use for multi-step probabilities.
Write the equation for: Stationary distribution::$\boldsymbol\pi P = \boldsymbol\pi, \qquad \sum_i\pi_i = 1$
In $\boldsymbol\pi P = \boldsymbol\pi, \qquad \sum_i\pi_i = 1$, what does each symbol mean?::$\boldsymbol\pi$ is a row vector.
When do you use: Stationary distribution?::Use for long-run behaviour.
Write the equation for: Gambler's ruin::$P(\text{reach }N\text{ from }i) = \frac{1 - (q/p)^i}{1 - (q/p)^N}$
In $P(\text{reach }N\text{ from }i) = \frac{1 - (q/p)^i}{1 - (q/p)^N}$, what does each symbol mean?::$p \ne q$ are the up and down probabilities.
When do you use: Gambler's ruin?::Use for absorption problems.
Write the equation for: Mean return time::$m_i = \frac{1}{\pi_i}$
In $m_i = \frac{1}{\pi_i}$, what does each symbol mean?::the chain is irreducible and positive recurrent.
When do you use: Mean return time?::Use to link return times and stationary probabilities.

## Key facts
#flashcards/oc/ch62/facts
Rows of $P$ sum to?::1.
Rows of a generator $Q$ sum to?::0.
Stationary distribution of a symmetric random walk on a 4-cycle?::Uniform, $\frac14$ each.
Gambler's ruin fair game, from $i$ to $N$?::$\frac iN$.
Inter-arrival times of a Poisson process?::Exponential($\lambda$).
Simple random walk on $\mathbb Z$ period?::2.

## Theorems
#flashcards/oc/ch62/theorems
State the theorem: Chapman–Kolmogorov equations::For a Markov chain, $P^{(m+n)} = P^{(m)}P^{(n)}$, so the $n$-step transition matrix is $P^n$.
Proof idea: Chapman–Kolmogorov equations::Condition on the state at time $m$ and use the Markov property: $p^{(m+n)}_{ij} = \sum_k p^{(m)}_{ik}p^{(n)}_{kj}$.
State the theorem: Convergence to equilibrium::An irreducible, aperiodic, positive recurrent chain has a unique stationary distribution $\boldsymbol\pi$, and $P(X_n = j) \to \pi_j$ from any start.
Proof idea: Convergence to equilibrium::Coupling: run an independent copy started from $\boldsymbol\pi$; aperiodicity and irreducibility make them meet in finite time, after which they have the same distribution.
State the theorem: Mean return time::For an irreducible positive recurrent chain, $\pi_i = 1/m_i$, where $m_i$ is the mean return time to $i$.
Proof idea: Mean return time::By the ergodic theorem the long-run fraction of time spent in $i$ is $\pi_i$, and returns happen on average every $m_i$ steps.
State the theorem: Recurrence criterion::A state $i$ is recurrent if and only if $\sum_n p^{(n)}_{ii} = \infty$.
Proof idea: Recurrence criterion::The expected number of returns is $\sum_n p^{(n)}_{ii}$; if the return probability is $f < 1$ the number of returns is geometric with finite mean $f/(1 - f)$.
State the theorem: Gambler's ruin::With win probability $p \ne \tfrac12$ per round and $q = 1 - p$, starting at $k$ and stopping at $0$ or $N$, the probability of reaching $N$ is $\dfrac{1 - (q/p)^k}{1 - (q/p)^N}$.
Proof idea: Gambler's ruin::First-step analysis gives $h_k = ph_{k+1} + qh_{k-1}$ with $h_0 = 0$, $h_N = 1$; the general solution is $A + B(q/p)^k$.
State the theorem: Poisson process interarrival times::In a Poisson process of rate $\lambda$, the times between events are independent $\text{Exp}(\lambda)$.
Proof idea: Poisson process interarrival times::$P(T_1 > t) = P(N(t) = 0) = e^{-\lambda t}$, and independent increments make later gaps independent copies.

## Explain why
#flashcards/oc/ch62/why
Why is the stationary distribution a left eigenvector of $P$?::$\boldsymbol\pi P = \boldsymbol\pi$ says $\boldsymbol\pi$ is a left eigenvector with eigenvalue 1, which exists because rows sum to 1.
Why does detailed balance imply stationarity?::Summing $\pi_ip_{ij} = \pi_jp_{ji}$ over $i$ gives $\sum_i\pi_ip_{ij} = \pi_j\sum_ip_{ji} = \pi_j$.

## True or false
#flashcards/oc/ch62/truefalse
True or false: A finite irreducible chain has a unique stationary distribution.::True. Finite irreducible chains are positive recurrent.
True or false: Every Markov chain converges to its stationary distribution.::False. Periodic chains oscillate.
True or false: The simple symmetric random walk on $\mathbb Z$ is recurrent.::True. But null recurrent.
True or false: In a transient state the chain visits infinitely often.::False. Only finitely many visits almost surely.

## Quick questions
#flashcards/oc/ch62/mcq
$P = \begin{pmatrix}0.5 & 0.5\\0.2 & 0.8\end{pmatrix}$. The stationary distribution is::$\left(\frac27, \frac57\right)$ ($\frac{b}{a + b} = \frac{0.2}{0.7}$.)
In a Poisson process of rate 3 per hour, $P(\text{no arrivals in 20 minutes}) =$::$e^{-1}$ ($\lambda t = 3\times\frac13$.)

## Cause and effect
#flashcards/oc/ch62/cause
What does this lead to: Chain is irreducible, aperiodic and positive recurrent?::$P^n$ converges to rows equal to $\boldsymbol\pi$
What does this lead to: Detailed balance holds?::$\boldsymbol\pi$ is stationary and the chain is reversible
What does this lead to: Two independent Poisson processes merged?::A Poisson process with the summed rate
What does this lead to: Traffic intensity $\rho \ge 1$ in an M/M/1 queue?::No stationary distribution; the queue grows

## Common mistakes
#flashcards/oc/ch62/mistakes
What is wrong with: "$\boldsymbol\mu_{n+1} = P\boldsymbol\mu_n$ with $\boldsymbol\mu$ a column."::With row-stochastic $P$, use $\boldsymbol\mu_{n+1} = \boldsymbol\mu_nP$ (row vector).
What is wrong with: "A periodic chain has no stationary distribution."::It can have one; it just doesn't converge to it.

## Sequences
#flashcards/oc/ch62/order
Put in order: Finding absorption probabilities::Identify the absorbing states → Let $h_i$ be the probability of absorption in the target from state $i$ → Set $h = 1$ at the target and $0$ at other absorbing states → Write $h_i = \sum_jp_{ij}h_j$ for the other states → Solve the linear equations

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
