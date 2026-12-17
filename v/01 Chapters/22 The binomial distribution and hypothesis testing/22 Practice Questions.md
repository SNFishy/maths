---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 22
page: "questions"
tags: ["oc/ch22", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] [[22 Simple Notes|Simple]] [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] **Questions** [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Practice Questions|◀ 21]] [[23 Practice Questions|23 ▶]]

# 22 · Practice Questions

> [!lede]
> 12 questions for chapter 22

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 22})
```

> [!list]- Show all 12 questions as one long list (for searching or printing)
> ### Question 22-1
> $X \sim B(6, 0.35)$. Find $P(X = 0)$, to 4 decimal places. [2]
>
> > [!mine]- Worked answer
> > $\dbinom{6}{0}(0.35)^{0}(0.65)^{6}$
> > $= 0.0754$
> > **Answer: $0.0754$**
>
>
> ### Question 22-2
> $X \sim B(43, 0.4)$. Find Var(X). [1]
>
> > [!mine]- Worked answer
> > $np(1-p)$ $= 10.32$
> > **Answer: $10.32$**
>
>
> ### Question 22-3
> $X \sim B(30, p)$. Find the critical region for a test of $H_0: p = 0.4$ against $H_1: p < 0.4$ at the $1\%$ level. (Type it using x, e.g. x <= 3.) [3]
>
> > [!mine]- Worked answer
> > Under $H_0$, $X \sim B(30, 0.4)$
> > $P(X \le 5) = 0.0057 \le 0.01$, and the next value exceeds it
> > Critical region $X \le 5$
> > **Answer: $X \le 5$**
>
>
> ### Question 22-4
> A test of $H_0: p = 0.3$ against $H_1: p < 0.3$ uses $n = 20$ trials and $5\%$ significance. $0$ successes are seen. Find the $p$-value to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $P(X \le 0) = 0.0008$
> > $< 0.05$: reject $H_0$
> > State the conclusion in context.
> > **Answer: $0.0008$**
>
>
> ### Question 22-5
> $X \sim B(7, 0.2)$. Find $P(X \ge 2)$, to 4 decimal places. [2]
>
> > [!mine]- Worked answer
> > $1 - P(X \le 1)$
> > $= 0.4233$
> > **Answer: $0.4233$**
>
>
> ### Question 22-6
> $X \sim B(127, 0.3)$. Find Var(X). [1]
>
> > [!mine]- Worked answer
> > $np(1-p)$ $= 26.67$
> > **Answer: $26.67$**
>
>
> ### Question 22-7
> $X \sim B(15, p)$. Find the critical region for a test of $H_0: p = 0.25$ against $H_1: p > 0.25$ at the $5\%$ level. (Type it using x, e.g. x <= 3.) [3]
>
> > [!mine]- Worked answer
> > Under $H_0$, $X \sim B(15, 0.25)$
> > $P(X \ge 8) = 0.0173 \le 0.05$, and the next value exceeds it
> > Critical region $X \ge 8$
> > **Answer: $X \ge 8$**
>
>
> ### Question 22-8
> A test of $H_0: p = 0.3$ against $H_1: p < 0.3$ uses $n = 20$ trials and $5\%$ significance. $1$ successes are seen. Find the $p$-value to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $P(X \le 1) = 0.0076$
> > $< 0.05$: reject $H_0$
> > State the conclusion in context.
> > **Answer: $0.0076$**
>
>
> ### Question 22-9
> $X \sim B(20, 0.35)$. Find $P(X \ge 2)$, to 4 decimal places. [2]
>
> > [!mine]- Worked answer
> > $1 - P(X \le 1)$
> > $= 0.9979$
> > **Answer: $0.9979$**
>
>
> ### Question 22-10
> $X \sim B(186, 0.2)$. Find E(X). [1]
>
> > [!mine]- Worked answer
> > $np$ $= 37.2$
> > **Answer: $37.2$**
>
>
> ### Question 22-11
> $X \sim B(30, p)$. Find the critical region for a test of $H_0: p = 0.5$ against $H_1: p > 0.5$ at the $10\%$ level. (Type it using x, e.g. x <= 3.) [3]
>
> > [!mine]- Worked answer
> > Under $H_0$, $X \sim B(30, 0.5)$
> > $P(X \ge 20) = 0.0494 \le 0.1$, and the next value exceeds it
> > Critical region $X \ge 20$
> > **Answer: $X \ge 20$**
>
>
> ### Question 22-12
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
