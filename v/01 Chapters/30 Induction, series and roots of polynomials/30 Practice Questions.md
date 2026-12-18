---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 30
page: "questions"
tags: ["oc/ch30", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] **Questions** [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Practice Questions|◀ 29]] [[31 Practice Questions|31 ▶]]

# 30 · Practice Questions

> [!lede]
> 21 questions for chapter 30

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 30})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 30-1
> Prove by induction that $\sum_{r=1}^n r = \frac12n(n + 1)$. [5]
>
> > [!mine]- Mark scheme
> > - basis $n = 1$: both sides 1 ✓
> > - assume true for $n = k$ ✓
> > - $\sum_{r=1}^{k+1} r = \frac12k(k + 1) + (k + 1)$ ✓
> > - $= \frac12(k + 1)(k + 2)$ ✓
> > - conclusion: true for all $n \ge 1$ ✓
>
>
> ### Question 30-2
> Why does induction prove the statement for every $n$? [3]
>
> > [!mine]- Model answer
> > The basis gives $P(1)$; the step turns $P(1)$ into $P(2)$, $P(2)$ into $P(3)$, and so on, reaching any $n$ in finitely many steps.
>
>
> ### Question 30-3
> Why does $\alpha + \beta + \gamma = -\frac ba$? [2]
>
> > [!mine]- Model answer
> > $a(x - \alpha)(x - \beta)(x - \gamma)$ expands to $ax^3 - a(\alpha + \beta + \gamma)x^2 + \cdots$; comparing $x^2$ coefficients gives it.
>
>
> ### Question 30-4
> True or false? Checking the first 100 cases proves a statement for all $n$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** You need the inductive step.
>
>
> ### Question 30-5
> True or false? $\sum_{r=1}^n r^3 = \left(\frac{n(n + 1)}{2}\right)^2$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Standard result.
>
>
> ### Question 30-6
> True or false? For $ax^2 + bx + c$, $\alpha\beta = -\frac ca$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\alpha\beta = \frac ca$.
>
>
> ### Question 30-7
> True or false? The method of differences leaves only a few terms. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Middle terms cancel.
>
>
> ### Question 30-8
> Evaluate $\displaystyle\sum_{r=1}^{28} 2r^2  - 2r$. [2]
>
> > [!mine]- Worked answer
> > Use $\sum r = \tfrac12 n(n+1)$, $\sum r^2 = \tfrac16 n(n+1)(2n+1)$, $\sum r^3 = \tfrac14 n^2(n+1)^2$.
> > $= 14616$
> > **Answer: $14616$**
>
>
> ### Question 30-9
> Use the method of differences, with $\dfrac{1}{r(r+1)} = \dfrac{1}{r} - \dfrac{1}{r+1}$, to find $\displaystyle\sum_{r=1}^{49} \dfrac{1}{r(r+1)}$. [3]
>
> > [!mine]- Worked answer
> > Terms cancel in pairs (telescoping).
> > $= 1 - \dfrac{1}{50} = \frac{49}{50}$
> > **Answer: $\frac{49}{50}$**
>
>
> ### Question 30-10
> The roots of $2 x^{3} + 4 x^{2} - 6 x - 4 = 0$ are $\alpha, \beta, \gamma$. Find $\alpha\beta + \beta\gamma + \gamma\alpha$. [2]
>
> > [!mine]- Worked answer
> > $\sum\alpha = -\dfrac{b}{a} = -2$, $\sum\alpha\beta = \dfrac{c}{a} = -3$, $\alpha\beta\gamma = -\dfrac{d}{a} = 2$
> > $= -3$
> > **Answer: $-3$**
>
>
> ### Question 30-11
> The roots of $x^{3} + 3 x^{2} - 5 x + 5 = 0$ are $\alpha, \beta, \gamma$. Find a cubic equation with integer coefficients whose roots are $3\alpha, 3\beta, 3\gamma$. [3]
>
> > [!mine]- Worked answer
> > Substitute $x = \dfrac{u}{3}$ (then write $x$ for $u$).
> > $x^{3} + 9 x^{2} - 45 x + 135 = 0$
> > **Answer: $x^{3} + 9 x^{2} - 45 x + 135 = 0$**
>
>
> ### Question 30-12
> Prove by induction that $11^n - 1$ is divisible by $10$ for all positive integers $n$. As a check, find $(11^{3} - 1) \div 10$. [5]
>
> > [!mine]- Worked answer
> > Base case $n = 1$: $11 - 1 = 10$, divisible by $10$.
> > Assume $11^k - 1 = 10m$. Then $11^{k+1} - 1 = 11(11^k - 1) + 10 = 10(11m + 1)$.
> > True for $n = 1$ and true for $k$ ⇒ true for $k + 1$, so true for all $n$.
> > Check: $133$
> > **Answer: $133$**
>
>
> ### Question 30-13
> Evaluate $\displaystyle\sum_{r=1}^{25} 1r^2  - 2r$. [2]
>
> > [!mine]- Worked answer
> > Use $\sum r = \tfrac12 n(n+1)$, $\sum r^2 = \tfrac16 n(n+1)(2n+1)$, $\sum r^3 = \tfrac14 n^2(n+1)^2$.
> > $= 4875$
> > **Answer: $4875$**
>
>
> ### Question 30-14
> Use the method of differences, with $\dfrac{1}{r(r+1)} = \dfrac{1}{r} - \dfrac{1}{r+1}$, to find $\displaystyle\sum_{r=1}^{8} \dfrac{1}{r(r+1)}$. [3]
>
> > [!mine]- Worked answer
> > Terms cancel in pairs (telescoping).
> > $= 1 - \dfrac{1}{9} = \frac{8}{9}$
> > **Answer: $\frac{8}{9}$**
>
>
> ### Question 30-15
> The roots of $x^{3} + 6 x^{2} + 4 = 0$ are $\alpha, \beta, \gamma$. Find $\alpha\beta\gamma$. [2]
>
> > [!mine]- Worked answer
> > $\sum\alpha = -\dfrac{b}{a} = -6$, $\sum\alpha\beta = \dfrac{c}{a} = 0$, $\alpha\beta\gamma = -\dfrac{d}{a} = -4$
> > $= -4$
> > **Answer: $-4$**
>
>
> ### Question 30-16
> The roots of $x^{3} - 5 x^{2} - 5 x - 6 = 0$ are $\alpha, \beta, \gamma$. Find a cubic equation with integer coefficients whose roots are $-1\alpha, -1\beta, -1\gamma$. [3]
>
> > [!mine]- Worked answer
> > Substitute $x = \dfrac{u}{-1}$ (then write $x$ for $u$).
> > $x^{3} + 5 x^{2} - 5 x + 6 = 0$
> > **Answer: $x^{3} + 5 x^{2} - 5 x + 6 = 0$**
>
>
> ### Question 30-17
> Prove by induction that $4^n - 1$ is divisible by $3$ for all positive integers $n$. As a check, find $(4^{5} - 1) \div 3$. [5]
>
> > [!mine]- Worked answer
> > Base case $n = 1$: $4 - 1 = 3$, divisible by $3$.
> > Assume $4^k - 1 = 3m$. Then $4^{k+1} - 1 = 4(4^k - 1) + 3 = 3(4m + 1)$.
> > True for $n = 1$ and true for $k$ ⇒ true for $k + 1$, so true for all $n$.
> > Check: $341$
> > **Answer: $341$**
>
>
> ### Question 30-18
> Evaluate $\displaystyle\sum_{r=1}^{36} r^2$. [2]
>
> > [!mine]- Worked answer
> > Use $\sum r = \tfrac12 n(n+1)$, $\sum r^2 = \tfrac16 n(n+1)(2n+1)$, $\sum r^3 = \tfrac14 n^2(n+1)^2$.
> > $= 16206$
> > **Answer: $16206$**
>
>
> ### Question 30-19
> Use the method of differences, with $\dfrac{1}{r(r+1)} = \dfrac{1}{r} - \dfrac{1}{r+1}$, to find $\displaystyle\sum_{r=1}^{38} \dfrac{1}{r(r+1)}$. [3]
>
> > [!mine]- Worked answer
> > Terms cancel in pairs (telescoping).
> > $= 1 - \dfrac{1}{39} = \frac{38}{39}$
> > **Answer: $\frac{38}{39}$**
>
>
> ### Question 30-20
> The roots of $x^{3} - 5 x^{2} - 2 x - 6 = 0$ are $\alpha, \beta, \gamma$. Find $\alpha^2 + \beta^2 + \gamma^2$. [3]
>
> > [!mine]- Worked answer
> > $\sum\alpha = -\dfrac{b}{a} = 5$, $\sum\alpha\beta = \dfrac{c}{a} = -2$, $\alpha\beta\gamma = -\dfrac{d}{a} = 6$
> > $\sum\alpha^2 = (\sum\alpha)^2 - 2\sum\alpha\beta$
> > $= 29$
> > **Answer: $29$**
>
>
> ### Question 30-21
> The roots of $x^{3} - x^{2} - 5 x + 2 = 0$ are $\alpha, \beta, \gamma$. Find a cubic equation with integer coefficients whose roots are $3\alpha, 3\beta, 3\gamma$. [3]
>
> > [!mine]- Worked answer
> > Substitute $x = \dfrac{u}{3}$ (then write $x$ for $u$).
> > $x^{3} - 3 x^{2} - 45 x + 54 = 0$
> > **Answer: $x^{3} - 3 x^{2} - 45 x + 54 = 0$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
