---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 62
page: "questions"
tags: ["oc/ch62", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 62"]]})
```

> [!tabs]
> [[62 Source Notes|Source]] [[62 Simple Notes|Simple]] [[62 Derivations|Proofs]] [[62 Flashcards|Flashcards]] **Questions** [[62 Exam Paper|Paper]] [[62 Definitions|Defs]] [[62 Equations|Eqns]] [[61 Practice Questions|◀ 61]]

# 62 · Practice Questions

> [!lede]
> 21 questions for chapter 62

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 62})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 62-1
> A gambler with £3 bets £1 at a time with win probability 0.4 and stops at £0 or £5. Find the probability of reaching £5. [3]
>
> > [!mine]- Mark scheme
> > - $\frac qp = 1.5$ ✓
> > - $\frac{1 - 1.5^3}{1 - 1.5^5}$ ✓
> > - $= \frac{-2.375}{-6.59375} \approx 0.360$ ✓
>
>
> ### Question 62-2
> Why is the stationary distribution a left eigenvector of $P$? [2]
>
> > [!mine]- Model answer
> > $\boldsymbol\pi P = \boldsymbol\pi$ says $\boldsymbol\pi$ is a left eigenvector with eigenvalue 1, which exists because rows sum to 1.
>
>
> ### Question 62-3
> Why does detailed balance imply stationarity? [2]
>
> > [!mine]- Model answer
> > Summing $\pi_ip_{ij} = \pi_jp_{ji}$ over $i$ gives $\sum_i\pi_ip_{ij} = \pi_j\sum_ip_{ji} = \pi_j$.
>
>
> ### Question 62-4
> True or false? A finite irreducible chain has a unique stationary distribution. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Finite irreducible chains are positive recurrent.
>
>
> ### Question 62-5
> True or false? Every Markov chain converges to its stationary distribution. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Periodic chains oscillate.
>
>
> ### Question 62-6
> True or false? The simple symmetric random walk on $\mathbb Z$ is recurrent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** But null recurrent.
>
>
> ### Question 62-7
> True or false? In a transient state the chain visits infinitely often. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only finitely many visits almost surely.
>
>
> ### Question 62-8
> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{4}{5} & \frac{1}{5}\\\frac{1}{10} & \frac{9}{10}\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Balance: $\frac{1}{5}\pi_1 = \frac{1}{10}\pi_2$
> > $\pi_1 + \pi_2 = 1$
> > $\pi = \left(\frac{1}{3}, \frac{2}{3}\right)$
> > **Answer: $\left(\frac{1}{3}, \frac{2}{3}\right)$**
>
>
> ### Question 62-9
> For $P = \left(\begin{matrix}\frac{1}{5} & \frac{4}{5}\\\frac{1}{2} & \frac{1}{2}\end{matrix}\right)$, find $P(X_{2} = 2 \mid X_0 = 2)$. [3]
>
> > [!mine]- Worked answer
> > Compute $P^{2}$
> > Entry $(2, 2)$: $\frac{13}{20}$
> > **Answer: $\frac{13}{20}$**
>
>
> ### Question 62-10
> A gambler starts with £$1$ and bets £1 at a time, winning each bet with probability $\frac{2}{5}$. Find the probability of reaching £$4$ before £0 (3 s.f. if not exact). [3]
>
> > [!mine]- Worked answer
> > $\rho = q/p = \frac{3}{2}$
> > $P = \frac{1 - \rho^k}{1 - \rho^N}$
> > $= 0.123$
> > **Answer: $0.123$**
>
>
> ### Question 62-11
> For the irreducible chain with $P = \left(\begin{matrix}\frac{4}{5} & \frac{1}{5}\\\frac{1}{10} & \frac{9}{10}\end{matrix}\right)$, find the mean return time to state $1$. [3]
>
> > [!mine]- Worked answer
> > $\pi_1 = \frac{1}{3}$
> > $m_1 = 1/\pi_1 = 3$
> > **Answer: $3$**
>
>
> ### Question 62-12
> Events occur as a Poisson process of rate $1.5$ per hour. Find the probability that the first event happens after time $2$ hours (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > Inter-arrival times are $\mathrm{Exp}(\lambda)$
> > $P(T > t) = e^{-\lambda t} = 0.0498$
> > **Answer: $0.0498$**
>
>
> ### Question 62-13
> From state 1 a chain moves to absorbing state 0 with probability $\frac{2}{5}$, to absorbing state 2 with probability $\frac{3}{10}$, and stays at 1 otherwise. Find the expected time to absorption. [2]
>
> > [!mine]- Worked answer
> > $k_1 = 1 + \frac{3}{10}k_1$
> > $k_1 = \frac{10}{7}$
> > **Answer: $\frac{10}{7}$**
>
>
> ### Question 62-14
> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{3}{5} & \frac{2}{5}\\\frac{7}{10} & \frac{3}{10}\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Balance: $\frac{2}{5}\pi_1 = \frac{7}{10}\pi_2$
> > $\pi_1 + \pi_2 = 1$
> > $\pi = \left(\frac{7}{11}, \frac{4}{11}\right)$
> > **Answer: $\left(\frac{7}{11}, \frac{4}{11}\right)$**
>
>
> ### Question 62-15
> For $P = \left(\begin{matrix}\frac{4}{5} & \frac{1}{5}\\\frac{1}{5} & \frac{4}{5}\end{matrix}\right)$, find $P(X_{3} = 2 \mid X_0 = 2)$. [3]
>
> > [!mine]- Worked answer
> > Compute $P^{3}$
> > Entry $(2, 2)$: $\frac{76}{125}$
> > **Answer: $\frac{76}{125}$**
>
>
> ### Question 62-16
> A gambler starts with £$1$ and bets £1 at a time, winning each bet with probability $\frac{2}{5}$. Find the probability of reaching £$5$ before £0 (3 s.f. if not exact). [3]
>
> > [!mine]- Worked answer
> > $\rho = q/p = \frac{3}{2}$
> > $P = \frac{1 - \rho^k}{1 - \rho^N}$
> > $= 0.0758$
> > **Answer: $0.0758$**
>
>
> ### Question 62-17
> For the irreducible chain with $P = \left(\begin{matrix}\frac{2}{5} & \frac{3}{5}\\\frac{4}{5} & \frac{1}{5}\end{matrix}\right)$, find the mean return time to state $2$. [3]
>
> > [!mine]- Worked answer
> > $\pi_2 = \frac{3}{7}$
> > $m_2 = 1/\pi_2 = \frac{7}{3}$
> > **Answer: $\frac{7}{3}$**
>
>
> ### Question 62-18
> Events occur as a Poisson process of rate $0.5$ per hour. Find the expected time until the 3rd event (hours). [2]
>
> > [!mine]- Worked answer
> > $T_3 \sim \mathrm{Gamma}(3, \lambda)$
> > $E[T_3] = 3/\lambda = 6$
> > **Answer: $6$**
>
>
> ### Question 62-19
> From state 1 a chain moves to absorbing state 0 with probability $\frac{3}{10}$, to absorbing state 2 with probability $\frac{2}{5}$, and stays at 1 otherwise. Find the probability it is absorbed at 0. [2]
>
> > [!mine]- Worked answer
> > $h_1 = \frac{3}{10} + \frac{3}{10}h_1$
> > $h_1 = \frac{3}{7}$
> > **Answer: $\frac{3}{7}$**
>
>
> ### Question 62-20
> Find the stationary distribution $(\pi_1, \pi_2)$ of the Markov chain with transition matrix $P = \left(\begin{matrix}\frac{3}{10} & \frac{7}{10}\\\frac{2}{5} & \frac{3}{5}\end{matrix}\right)$. [3]
>
> > [!mine]- Worked answer
> > Balance: $\frac{7}{10}\pi_1 = \frac{2}{5}\pi_2$
> > $\pi_1 + \pi_2 = 1$
> > $\pi = \left(\frac{4}{11}, \frac{7}{11}\right)$
> > **Answer: $\left(\frac{4}{11}, \frac{7}{11}\right)$**
>
>
> ### Question 62-21
> For $P = \left(\begin{matrix}\frac{9}{10} & \frac{1}{10}\\\frac{9}{10} & \frac{1}{10}\end{matrix}\right)$, find $P(X_{3} = 1 \mid X_0 = 2)$. [3]
>
> > [!mine]- Worked answer
> > Compute $P^{3}$
> > Entry $(2, 1)$: $\frac{9}{10}$
> > **Answer: $\frac{9}{10}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
