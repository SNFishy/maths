---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 55
page: "questions"
tags: ["oc/ch55", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] [[55 Simple Notes|Simple]] [[55 Derivations|Proofs]] [[55 Flashcards|Flashcards]] **Questions** [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Practice Questions|◀ 54]] [[56 Practice Questions|56 ▶]]

# 55 · Practice Questions

> [!lede]
> 14 questions for chapter 55

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 55})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 55-1
> How many bisection steps guarantee an interval of width at most $1e-05$ starting from $[0, 2]$? [2]
>
> > [!mine]- Worked answer
> > Width after $n$ steps: $(b - a)/2^n$
> > $2^n \ge 200000$, $n = 18$
> > **Answer: $18$**
>
>
> ### Question 55-2
> Find the value at $x = 3$ of the quadratic interpolating $(0, -3)$, $(2, 7)$, $(4, 1)$. [3]
>
> > [!mine]- Worked answer
> > $p(x) = - 2 x^{2} + 9 x - 3$
> > $p(3) = 6$
> > **Answer: $6$**
>
>
> ### Question 55-3
> Use one step of Heun's method (RK2) with $h = 0.1$ on $y' = x + y$, $y(0) = 2$. Give $y_1$ to 5 d.p. [3]
>
> > [!mine]- Worked answer
> > $k_1 = 2.00000$
> > $k_2 = f(h, y_0 + hk_1) = 2.30000$
> > $y_1 = y_0 + \tfrac h2(k_1 + k_2) = 2.21500$
> > **Answer: $2.21500$**
>
>
> ### Question 55-4
> One Jacobi iteration from $(0, 0)$ for $7x  + y = 4$, $0x + 5y = -1$. Find $(x_1, y_1)$. [2]
>
> > [!mine]- Worked answer
> > Solve each equation for its diagonal unknown using the old values.
> > $(\frac{4}{7}, - \frac{1}{5})$
> > **Answer: $(\frac{4}{7}, - \frac{1}{5})$**
>
>
> ### Question 55-5
> For Euler's method (global error $O(h)$), by what factor does the error shrink when $h$ is divided by $10$? [1]
>
> > [!mine]- Worked answer
> > Error $\propto h^p$, so the factor is $10^p = 10$
> > **Answer: $10$**
>
>
> ### Question 55-6
> How many bisection steps guarantee an interval of width at most $0.0001$ starting from $[0, 1]$? [2]
>
> > [!mine]- Worked answer
> > Width after $n$ steps: $(b - a)/2^n$
> > $2^n \ge 10000$, $n = 14$
> > **Answer: $14$**
>
>
> ### Question 55-7
> Find the value at $x = 2$ of the quadratic interpolating $(-1, 6)$, $(1, -1)$, $(3, 2)$. [3]
>
> > [!mine]- Worked answer
> > $p(x) = \frac{5 x^{2}}{4} - \frac{7 x}{2} + \frac{5}{4}$
> > $p(2) = - \frac{3}{4}$
> > **Answer: $- \frac{3}{4}$**
>
>
> ### Question 55-8
> Use one step of Heun's method (RK2) with $h = 0.2$ on $y' = x y$, $y(0) = 1$. Give $y_1$ to 5 d.p. [3]
>
> > [!mine]- Worked answer
> > $k_1 = 0.00000$
> > $k_2 = f(h, y_0 + hk_1) = 0.20000$
> > $y_1 = y_0 + \tfrac h2(k_1 + k_2) = 1.02000$
> > **Answer: $1.02000$**
>
>
> ### Question 55-9
> One Jacobi iteration from $(0, 0)$ for $6x  + y = -5$, $2x + 6y = -10$. Find $(x_1, y_1)$. [2]
>
> > [!mine]- Worked answer
> > Solve each equation for its diagonal unknown using the old values.
> > $(- \frac{5}{6}, - \frac{5}{3})$
> > **Answer: $(- \frac{5}{6}, - \frac{5}{3})$**
>
>
> ### Question 55-10
> For composite Simpson's rule (error $O(h^4)$), by what factor does the error shrink when $h$ is divided by $4$? [1]
>
> > [!mine]- Worked answer
> > Error $\propto h^p$, so the factor is $4^p = 256$
> > **Answer: $256$**
>
>
> ### Question 55-11
> How many bisection steps guarantee an interval of width at most $0.0001$ starting from $[0, 1]$? [2]
>
> > [!mine]- Worked answer
> > Width after $n$ steps: $(b - a)/2^n$
> > $2^n \ge 10000$, $n = 14$
> > **Answer: $14$**
>
>
> ### Question 55-12
> Find the value at $x = 2$ of the quadratic interpolating $(-2, 8)$, $(-1, 0)$, $(0, -6)$. [3]
>
> > [!mine]- Worked answer
> > $p(x) = x^{2} - 5 x - 6$
> > $p(2) = -12$
> > **Answer: $-12$**
>
>
> ### Question 55-13
> Use one step of Heun's method (RK2) with $h = 0.1$ on $y' = - x^{2} + y$, $y(0) = 2$. Give $y_1$ to 5 d.p. [3]
>
> > [!mine]- Worked answer
> > $k_1 = 2.00000$
> > $k_2 = f(h, y_0 + hk_1) = 2.19000$
> > $y_1 = y_0 + \tfrac h2(k_1 + k_2) = 2.20950$
> > **Answer: $2.20950$**
>
>
> ### Question 55-14
> One Jacobi iteration from $(0, 0)$ for $4x  - y = -2$, $-2x + 5y = -7$. Find $(x_1, y_1)$. [2]
>
> > [!mine]- Worked answer
> > Solve each equation for its diagonal unknown using the old values.
> > $(- \frac{1}{2}, - \frac{7}{5})$
> > **Answer: $(- \frac{1}{2}, - \frac{7}{5})$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
