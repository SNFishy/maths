---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 52
page: "questions"
tags: ["oc/ch52", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 52"]]})
```

> [!tabs]
> [[52 Source Notes|Source]] [[52 Simple Notes|Simple]] [[52 Derivations|Proofs]] [[52 Flashcards|Flashcards]] **Questions** [[52 Exam Paper|Paper]] [[52 Definitions|Defs]] [[52 Equations|Eqns]] [[51 Practice Questions|◀ 51]] [[53 Practice Questions|53 ▶]]

# 52 · Practice Questions

> [!lede]
> 21 questions for chapter 52

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 52})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 52-1
> $X_1, \ldots, X_{50}$ are i.i.d. with mean 10 and SD 4. Approximate $P(\bar X > 11)$. [3]
>
> > [!mine]- Mark scheme
> > - $\bar X \approx N(10, \frac{16}{50})$ ✓
> > - $z = \frac{1}{0.566} = 1.77$ ✓
> > - $P \approx 0.038$ ✓
>
>
> ### Question 52-2
> Why can uncorrelated variables still be dependent? [2]
>
> > [!mine]- Model answer
> > Correlation only measures linear association. If $X \sim N(0, 1)$ and $Y = X^2$, $\mathrm{Cov}(X, Y) = E[X^3] = 0$, yet $Y$ is determined by $X$.
>
>
> ### Question 52-3
> Why does the law of large numbers follow from Chebyshev? [2]
>
> > [!mine]- Model answer
> > $\mathrm{Var}(\bar X_n) = \frac{\sigma^2}{n}$, so $P(|\bar X_n - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2} \to 0$.
>
>
> ### Question 52-4
> True or false? If $\rho = 0$ then $X$ and $Y$ are independent. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only for jointly normal variables.
>
>
> ### Question 52-5
> True or false? The CLT requires the population to be normal. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It holds for any finite-variance distribution.
>
>
> ### Question 52-6
> True or false? $E[X + Y] = E[X] + E[Y]$ even if dependent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Linearity always holds.
>
>
> ### Question 52-7
> True or false? A sum of independent normals is normal. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** By MGFs.
>
>
> ### Question 52-8
> $\mathrm{Var}(X) = 25$, $\mathrm{Var}(Y) = 9$, $\mathrm{Cov}(X, Y) = -9$. Find $\mathrm{Var}(2 X - Y)$. [2]
>
> > [!mine]- Worked answer
> > $\mathrm{Var}(aX + bY) = a^2\mathrm{Var}X + b^2\mathrm{Var}Y + 2ab\,\mathrm{Cov}$
> > $= 145$
> > **Answer: $145$**
>
>
> ### Question 52-9
> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/19$ with weights row $X=0$: [2, 1, 4], row $X=1$: [5, 5, 2]. Find $P(Y = 2)$. [2]
>
> > [!mine]- Worked answer
> > Sum the column.
> > $= \frac{6}{19}$
> > **Answer: $\frac{6}{19}$**
>
>
> ### Question 52-10
> $X_1, \ldots, X_{100}$ are iid with mean $15$ and SD $10$. Use the CLT to estimate $P(\bar X < 13)$, to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $\bar X \approx N\left(15, \dfrac{10^2}{100}\right)$
> > $z = -2$
> > $\approx 0.0228$
> > **Answer: $0.0228$**
>
>
> ### Question 52-11
> $X$ has MGF $M(t) = e^{6 e^{t} - 6}$. Find $E(X^2)$. [3]
>
> > [!mine]- Worked answer
> > Differentiate twice and set $t = 0$.
> > $= 42$ (that is $\lambda + \lambda^2$)
> > **Answer: $42$**
>
>
> ### Question 52-12
> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 4\sigma)$. Find it. [1]
>
> > [!mine]- Worked answer
> > $P(|X - \mu| \ge k\sigma) \le \dfrac{1}{k^2}$
> > $= 0.0625$
> > **Answer: $0.0625$**
>
>
> ### Question 52-13
> $X \sim N(42, 25)$ and $Y \sim N(21, 64)$ are independent. Find $P(X + Y < 70)$ to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $X + Y \sim N(63, 89)$
> > $= 0.7710$
> > **Answer: $0.7710$**
>
>
> ### Question 52-14
> $\mathrm{Var}(X) = 36$, $\mathrm{Var}(Y) = 4$, $\mathrm{Cov}(X, Y) = 6$. Find $\mathrm{Var}(- 2 X - 2 Y)$. [2]
>
> > [!mine]- Worked answer
> > $\mathrm{Var}(aX + bY) = a^2\mathrm{Var}X + b^2\mathrm{Var}Y + 2ab\,\mathrm{Cov}$
> > $= 208$
> > **Answer: $208$**
>
>
> ### Question 52-15
> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/14$ with weights row $X=0$: [1, 3, 6], row $X=1$: [1, 2, 1]. Find $P(Y = 0)$. [2]
>
> > [!mine]- Worked answer
> > Sum the column.
> > $= \frac{1}{7}$
> > **Answer: $\frac{1}{7}$**
>
>
> ### Question 52-16
> $X_1, \ldots, X_{49}$ are iid with mean $11$ and SD $12$. Use the CLT to estimate $P(\bar X < 8.4286)$, to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $\bar X \approx N\left(11, \dfrac{12^2}{49}\right)$
> > $z = -1.5$
> > $\approx 0.0668$
> > **Answer: $0.0668$**
>
>
> ### Question 52-17
> $X$ has MGF $M(t) = \frac{1}{1 - t}$. Find $E(X)$. [2]
>
> > [!mine]- Worked answer
> > $E(X^k) = M^{(k)}(0)$
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 52-18
> Chebyshev's inequality gives an upper bound for $P(|X - \mu| \ge 5\sigma)$. Find it. [1]
>
> > [!mine]- Worked answer
> > $P(|X - \mu| \ge k\sigma) \le \dfrac{1}{k^2}$
> > $= 0.04$
> > **Answer: $0.04$**
>
>
> ### Question 52-19
> $X \sim N(41, 49)$ and $Y \sim N(31, 64)$ are independent. Find $P(X + Y < 62)$ to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $X + Y \sim N(72, 113)$
> > $= 0.1734$
> > **Answer: $0.1734$**
>
>
> ### Question 52-20
> $\mathrm{Var}(X) = 36$, $\mathrm{Var}(Y) = 9$, $\mathrm{Cov}(X, Y) = -5.4$. Find $\mathrm{Var}(2 X + 3 Y)$. [2]
>
> > [!mine]- Worked answer
> > $\mathrm{Var}(aX + bY) = a^2\mathrm{Var}X + b^2\mathrm{Var}Y + 2ab\,\mathrm{Cov}$
> > $= 160.2$
> > **Answer: $160.2$**
>
>
> ### Question 52-21
> The joint pmf of $X \in \{0, 1\}$ and $Y \in \{0, 1, 2\}$ is $P(X = i, Y = j) = w_{ij}/21$ with weights row $X=0$: [1, 6, 4], row $X=1$: [6, 2, 2]. Find $P(Y = 0)$. [2]
>
> > [!mine]- Worked answer
> > Sum the column.
> > $= \frac{1}{3}$
> > **Answer: $\frac{1}{3}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
