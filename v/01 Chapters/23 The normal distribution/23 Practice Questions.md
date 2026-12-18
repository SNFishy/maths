---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 23
page: "questions"
tags: ["oc/ch23", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] **Questions** [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Practice Questions|◀ 22]] [[24 Practice Questions|24 ▶]]

# 23 · Practice Questions

> [!lede]
> 21 questions for chapter 23

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 23})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 23-1
> $X \sim N(\mu, 25)$ and $P(X > 60) = 0.1$. Find $\mu$. [3]
>
> > [!mine]- Mark scheme
> > - $z = 1.2816$ ✓
> > - $\frac{60 - \mu}{5} = 1.2816$ ✓
> > - $\mu = 53.6$ ✓
>
>
> ### Question 23-2
> Why do we use a continuity correction? [3]
>
> > [!mine]- Model answer
> > A discrete value like 7 corresponds to the interval $6.5$ to $7.5$ on the continuous scale, so the boundaries must move by $\frac12$.
>
>
> ### Question 23-3
> Why does the sample mean have a smaller variance than one observation? [2]
>
> > [!mine]- Model answer
> > Averaging cancels out some random variation; the variance is divided by $n$.
>
>
> ### Question 23-4
> True or false? $P(X = 3) = 0$ for a normal variable. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Continuous: single points have zero probability.
>
>
> ### Question 23-5
> True or false? The normal distribution is symmetric about its mean. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** So mean = median = mode.
>
>
> ### Question 23-6
> True or false? The standard normal has variance $\sigma^2$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It has variance 1.
>
>
> ### Question 23-7
> True or false? Heights of adults might be modelled as normal. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Symmetric and clustered.
>
>
> ### Question 23-8
> $X \sim N(159, 28^2)$. Find $P(X < 131)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > Standardise: $z = \dfrac{x - 159}{28}$
> > $= 0.1587$
> > **Answer: $0.1587$**
>
>
> ### Question 23-9
> $X \sim N(88, 12^2)$. Find $a$ such that $P(X < a) = 0.2$. Give 3 s.f. [2]
>
> > [!mine]- Worked answer
> > $z = \Phi^{-1}(0.2) = -0.8416$
> > $a = 88 + -0.8416\times12 = 77.9$
> > **Answer: $77.9$**
>
>
> ### Question 23-10
> $X \sim N(43, \sigma^2)$ and $P(X > 58) = 0.2$. Find $\sigma$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{58 - 43}{\sigma} = \Phi^{-1}(0.8) = 0.8416$
> > $\sigma = 17.8$
> > **Answer: $17.8$**
>
>
> ### Question 23-11
> $X \sim B(80, 0.4)$. Use a normal approximation with a continuity correction to estimate $P(X \le 36)$, to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $Y \sim N(32, 19.2)$
> > $P(Y < 36.5)$
> > $= 0.848$
> > **Answer: $0.848$**
>
>
> ### Question 23-12
> $H_0: \mu = 47$, $\sigma = 15$. A sample of $25$ has mean $42.14$. Find the test statistic $z$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $\bar X \sim N\left(47, \dfrac{15^2}{25}\right)$
> > $z = \dfrac{42.14 - 47}{15/\sqrt{25}} = -1.62$
> > **Answer: $-1.62$**
>
>
> ### Question 23-13
> $X \sim N(25, 12^2)$. Find $P(X > 34.6)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > Standardise: $z = \dfrac{x - 25}{12}$
> > $= 0.2119$
> > **Answer: $0.2119$**
>
>
> ### Question 23-14
> $X \sim N(111, 27^2)$. Find $a$ such that $P(X < a) = 0.2$. Give 3 s.f. [2]
>
> > [!mine]- Worked answer
> > $z = \Phi^{-1}(0.2) = -0.8416$
> > $a = 111 + -0.8416\times27 = 88.3$
> > **Answer: $88.3$**
>
>
> ### Question 23-15
> $X \sim N(21, \sigma^2)$ and $P(X > 37) = 0.05$. Find $\sigma$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{37 - 21}{\sigma} = \Phi^{-1}(0.95) = 1.6449$
> > $\sigma = 9.73$
> > **Answer: $9.73$**
>
>
> ### Question 23-16
> $X \sim B(120, 0.3)$. Use a normal approximation with a continuity correction to estimate $P(X \le 41)$, to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $Y \sim N(36, 25.2)$
> > $P(Y < 41.5)$
> > $= 0.863$
> > **Answer: $0.863$**
>
>
> ### Question 23-17
> $H_0: \mu = 78$, $\sigma = 8$. A sample of $50$ has mean $80.01$. Find the test statistic $z$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $\bar X \sim N\left(78, \dfrac{8^2}{50}\right)$
> > $z = \dfrac{80.01 - 78}{8/\sqrt{50}} = 1.78$
> > **Answer: $1.78$**
>
>
> ### Question 23-18
> $X \sim N(168, 12^2)$. Find $P(177.6 < X < 189.6)$ to 4 d.p. [2]
>
> > [!mine]- Worked answer
> > Standardise: $z = \dfrac{x - 168}{12}$
> > $= 0.1759$
> > **Answer: $0.1759$**
>
>
> ### Question 23-19
> $X \sim N(160, 6^2)$. Find $a$ such that $P(X < a) = 0.05$. Give 3 s.f. [2]
>
> > [!mine]- Worked answer
> > $z = \Phi^{-1}(0.05) = -1.6449$
> > $a = 160 + -1.6449\times6 = 150$
> > **Answer: $150$**
>
>
> ### Question 23-20
> $X \sim N(24, \sigma^2)$ and $P(X > 40) = 0.025$. Find $\sigma$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{40 - 24}{\sigma} = \Phi^{-1}(0.975) = 1.9600$
> > $\sigma = 8.16$
> > **Answer: $8.16$**
>
>
> ### Question 23-21
> $X \sim B(80, 0.5)$. Use a normal approximation with a continuity correction to estimate $P(X \le 35)$, to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $Y \sim N(40, 20)$
> > $P(Y < 35.5)$
> > $= 0.157$
> > **Answer: $0.157$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
