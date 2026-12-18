---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 22
page: "questions"
tags: ["oc/ch22", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] **Questions** [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Practice Questions|◀ 21]] [[23 Practice Questions|23 ▶]]

# 22 · Practice Questions

> [!lede]
> 19 questions for chapter 22

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 22})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 22-1
> In a test of $H_0: p = 0.25$ against $H_1: p > 0.25$ with $n = 20$, 9 successes are observed. $P(X \ge 9) = 0.0409$. Test at 5%. [3]
>
> > [!mine]- Mark scheme
> > - p-value $0.0409 < 0.05$ ✓
> > - reject $H_0$ ✓
> > - sufficient evidence that $p > 0.25$ ✓
>
>
> ### Question 22-2
> Why is the actual significance level usually below the nominal one for a binomial test? [3]
>
> > [!mine]- Model answer
> > The distribution is discrete, so tail probabilities jump; the critical region is the largest whose probability is still at most $\alpha$.
>
>
> ### Question 22-3
> Why do we say "insufficient evidence to reject $H_0$" rather than "$H_0$ is true"? [2]
>
> > [!mine]- Model answer
> > The test only measures how surprising the data are under $H_0$; failing to find surprise doesn't prove $H_0$.
>
>
> ### Question 22-4
> True or false? The number of sixes in 30 dice rolls is binomial. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Independent trials, constant $p = \frac16$.
>
>
> ### Question 22-5
> True or false? Drawing cards without replacement and counting aces is binomial. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $p$ changes; trials not independent.
>
>
> ### Question 22-6
> True or false? $H_1: p > 0.3$ is one-tailed. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Only one direction.
>
>
> ### Question 22-7
> True or false? A p-value is the probability $H_0$ is true. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is $P(\text{data this extreme} \mid H_0)$.
>
>
> ### Question 22-8
> $X \sim B(6, 0.35)$. Find $P(X = 0)$, to 4 decimal places. [2]
>
> > [!mine]- Worked answer
> > $\dbinom{6}{0}(0.35)^{0}(0.65)^{6}$
> > $= 0.0754$
> > **Answer: $0.0754$**
>
>
> ### Question 22-9
> $X \sim B(43, 0.4)$. Find Var(X). [1]
>
> > [!mine]- Worked answer
> > $np(1-p)$ $= 10.32$
> > **Answer: $10.32$**
>
>
> ### Question 22-10
> $X \sim B(30, p)$. Find the critical region for a test of $H_0: p = 0.4$ against $H_1: p < 0.4$ at the $1\%$ level. (Type it using x, e.g. x <= 3.) [3]
>
> > [!mine]- Worked answer
> > Under $H_0$, $X \sim B(30, 0.4)$
> > $P(X \le 5) = 0.0057 \le 0.01$, and the next value exceeds it
> > Critical region $X \le 5$
> > **Answer: $X \le 5$**
>
>
> ### Question 22-11
> A test of $H_0: p = 0.3$ against $H_1: p < 0.3$ uses $n = 20$ trials and $5\%$ significance. $0$ successes are seen. Find the $p$-value to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $P(X \le 0) = 0.0008$
> > $< 0.05$: reject $H_0$
> > State the conclusion in context.
> > **Answer: $0.0008$**
>
>
> ### Question 22-12
> $X \sim B(7, 0.2)$. Find $P(X \ge 2)$, to 4 decimal places. [2]
>
> > [!mine]- Worked answer
> > $1 - P(X \le 1)$
> > $= 0.4233$
> > **Answer: $0.4233$**
>
>
> ### Question 22-13
> $X \sim B(127, 0.3)$. Find Var(X). [1]
>
> > [!mine]- Worked answer
> > $np(1-p)$ $= 26.67$
> > **Answer: $26.67$**
>
>
> ### Question 22-14
> $X \sim B(15, p)$. Find the critical region for a test of $H_0: p = 0.25$ against $H_1: p > 0.25$ at the $5\%$ level. (Type it using x, e.g. x <= 3.) [3]
>
> > [!mine]- Worked answer
> > Under $H_0$, $X \sim B(15, 0.25)$
> > $P(X \ge 8) = 0.0173 \le 0.05$, and the next value exceeds it
> > Critical region $X \ge 8$
> > **Answer: $X \ge 8$**
>
>
> ### Question 22-15
> A test of $H_0: p = 0.3$ against $H_1: p < 0.3$ uses $n = 20$ trials and $5\%$ significance. $1$ successes are seen. Find the $p$-value to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $P(X \le 1) = 0.0076$
> > $< 0.05$: reject $H_0$
> > State the conclusion in context.
> > **Answer: $0.0076$**
>
>
> ### Question 22-16
> $X \sim B(20, 0.35)$. Find $P(X \ge 2)$, to 4 decimal places. [2]
>
> > [!mine]- Worked answer
> > $1 - P(X \le 1)$
> > $= 0.9979$
> > **Answer: $0.9979$**
>
>
> ### Question 22-17
> $X \sim B(186, 0.2)$. Find E(X). [1]
>
> > [!mine]- Worked answer
> > $np$ $= 37.2$
> > **Answer: $37.2$**
>
>
> ### Question 22-18
> $X \sim B(30, p)$. Find the critical region for a test of $H_0: p = 0.5$ against $H_1: p > 0.5$ at the $10\%$ level. (Type it using x, e.g. x <= 3.) [3]
>
> > [!mine]- Worked answer
> > Under $H_0$, $X \sim B(30, 0.5)$
> > $P(X \ge 20) = 0.0494 \le 0.1$, and the next value exceeds it
> > Critical region $X \ge 20$
> > **Answer: $X \ge 20$**
>
>
> ### Question 22-19
> A test of $H_0: p = 0.4$ against $H_1: p < 0.4$ uses $n = 25$ trials and $5\%$ significance. $2$ successes are seen. Find the $p$-value to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $P(X \le 2) = 0.0004$
> > $< 0.05$: reject $H_0$
> > State the conclusion in context.
> > **Answer: $0.0004$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
