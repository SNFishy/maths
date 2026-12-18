---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 45
page: "questions"
tags: ["oc/ch45", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 45"]]})
```

> [!tabs]
> [[45 Source Notes|Source]] [[45 Simple Notes|Simple]] [[45 Derivations|Proofs]] [[45 Flashcards|Flashcards]] **Questions** [[45 Exam Paper|Paper]] [[45 Definitions|Defs]] [[45 Equations|Eqns]] [[44 Practice Questions|◀ 44]] [[46 Practice Questions|46 ▶]]

# 45 · Practice Questions

> [!lede]
> 21 questions for chapter 45

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 45})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 45-1
> $X$ has pdf $f(x) = kx^2$ on $[0, 3]$. Find $k$ and $E[X]$. [3]
>
> > [!mine]- Mark scheme
> > - $\int_0^3kx^2dx = 9k = 1$ ✓
> > - $k = \frac19$ ✓
> > - $E[X] = \frac19\int_0^3x^3dx = \frac94$ ✓
>
>
> ### Question 45-2
> Why can a pdf take values above 1? [2]
>
> > [!mine]- Model answer
> > Probabilities are areas under the pdf, not its heights; a tall narrow spike can still have area at most 1.
>
>
> ### Question 45-3
> Why is the exponential distribution memoryless? [2]
>
> > [!mine]- Model answer
> > $P(X > s + t) = e^{-\lambda(s + t)} = e^{-\lambda s}e^{-\lambda t}$, so dividing by $P(X > s)$ leaves $e^{-\lambda t} = P(X > t)$.
>
>
> ### Question 45-4
> True or false? For a continuous $X$, $P(X = 3) = 0$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Single points have zero area.
>
>
> ### Question 45-5
> True or false? $E[XY] = E[X]E[Y]$ for all $X$, $Y$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Needs uncorrelated (e.g. independent) variables.
>
>
> ### Question 45-6
> True or false? A CDF is non-decreasing. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Probabilities accumulate.
>
>
> ### Question 45-7
> True or false? The geometric distribution is memoryless. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The discrete analogue of the exponential.
>
>
> ### Question 45-8
> $P(X = -2) = \frac{2}{7}$, $P(X = 1) = \frac{4}{21}$, $P(X = 5) = \frac{5}{21}$, $P(X = 7) = \frac{2}{7}$. Find $\mathrm{E}(X)$. [2]
>
> > [!mine]- Worked answer
> > $E(X) = \sum xP(X = x) = \frac{59}{21}$
> > $= \frac{59}{21}$
> > **Answer: $\frac{59}{21}$**
>
>
> ### Question 45-9
> $X \sim \mathrm{Po}(1)$. Find $P(X = 4)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$
> > $= 0.0153$
> > **Answer: $0.0153$**
>
>
> ### Question 45-10
> $X$ has pdf $f(x) = 6 x \left(1 - x\right)$ for $0 \le x \le 1$. Find $E(X)$. [2]
>
> > [!mine]- Worked answer
> > $E(X) = \displaystyle\int x f(x)\,dx$
> > $= \frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 45-11
> $T \sim \mathrm{Exp}(0.25)$. Find $P(T < 4)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > $P(T > t) = e^{-\lambda t}$
> > $= 0.6321$
> > **Answer: $0.6321$**
>
>
> ### Question 45-12
> From $14$ students, $8$ of whom are in year 1, a committee of $2$ is chosen at random. Find the probability that exactly $1$ are in year 1. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{\binom{8}{1}\binom{6}{1}}{\binom{14}{2}}$
> > $= \frac{48}{91}$
> > **Answer: $\frac{48}{91}$**
>
>
> ### Question 45-13
> $P(X = -3) = \frac{3}{8}$, $P(X = 2) = \frac{1}{16}$, $P(X = 5) = \frac{1}{4}$, $P(X = 7) = \frac{5}{16}$. Find $\mathrm{E}(X)$. [2]
>
> > [!mine]- Worked answer
> > $E(X) = \sum xP(X = x) = \frac{39}{16}$
> > $= \frac{39}{16}$
> > **Answer: $\frac{39}{16}$**
>
>
> ### Question 45-14
> $X \sim \mathrm{Po}(0.5)$. Find $P(X = 5)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$
> > $= 0.0002$
> > **Answer: $0.0002$**
>
>
> ### Question 45-15
> $X$ has pdf $f(x) = 1 - \frac{x}{2}$ for $0 \le x \le 2$. Find the median. [3]
>
> > [!mine]- Worked answer
> > $F(m) = - \frac{m^{2}}{4} + m = \tfrac12$
> > $m = 2 - \sqrt{2}$
> > **Answer: $2 - \sqrt{2}$**
>
>
> ### Question 45-16
> $T \sim \mathrm{Exp}(0.5)$. Find $P(T > 3)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > $P(T > t) = e^{-\lambda t}$
> > $= 0.2231$
> > **Answer: $0.2231$**
>
>
> ### Question 45-17
> From $14$ students, $8$ of whom are in year 1, a committee of $2$ is chosen at random. Find the probability that exactly $2$ are in year 1. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{\binom{8}{2}\binom{6}{0}}{\binom{14}{2}}$
> > $= \frac{4}{13}$
> > **Answer: $\frac{4}{13}$**
>
>
> ### Question 45-18
> $P(X = -3) = \frac{2}{15}$, $P(X = 0) = \frac{1}{3}$, $P(X = 5) = \frac{1}{3}$, $P(X = 7) = \frac{1}{5}$. Find $\mathrm{E}(X)$. [2]
>
> > [!mine]- Worked answer
> > $E(X) = \sum xP(X = x) = \frac{8}{3}$
> > $= \frac{8}{3}$
> > **Answer: $\frac{8}{3}$**
>
>
> ### Question 45-19
> $X \sim \mathrm{Po}(3)$. Find $P(X = 5)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$
> > $= 0.1008$
> > **Answer: $0.1008$**
>
>
> ### Question 45-20
> $X$ has pdf $f(x) = \frac{2 x \left(3 - x\right)}{9}$ for $0 \le x \le 3$. Find the median. [3]
>
> > [!mine]- Worked answer
> > $F(m) = - \frac{2 m^{3}}{27} + \frac{m^{2}}{3} = \tfrac12$
> > $m = \frac{3}{2}$
> > **Answer: $\frac{3}{2}$**
>
>
> ### Question 45-21
> $T \sim \mathrm{Exp}(3)$. Find $P(T > 4)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > $P(T > t) = e^{-\lambda t}$
> > $= 0.0000$
> > **Answer: $0.0000$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
