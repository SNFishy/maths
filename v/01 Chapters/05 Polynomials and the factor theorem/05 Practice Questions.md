---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 5
page: "questions"
tags: ["oc/ch05", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] **Questions** [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Practice Questions|◀ 4]] [[06 Practice Questions|6 ▶]]

# 5 · Practice Questions

> [!lede]
> 21 questions for chapter 5

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 5})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 5-1
> Show that $(x + 3)$ is a factor of $x^3 + 2x^2 - 5x - 6$ and hence factorise it fully. [4]
>
> > [!mine]- Mark scheme
> > - $f(-3) = -27 + 18 + 15 - 6 = 0$ ✓
> > - so $(x + 3)$ is a factor by the factor theorem ✓
> > - Quotient $x^2 - x - 2$ ✓
> > - $(x + 3)(x - 2)(x + 1)$ ✓
>
>
> ### Question 5-2
> Why does the remainder theorem work? [4]
>
> > [!mine]- Model answer
> > Write $f(x) = (x - a)q(x) + r$. Putting $x = a$ makes the first term zero. So $f(a) = r$.
>
>
> ### Question 5-3
> Why do you try divisors of the constant term when looking for integer roots? [2]
>
> > [!mine]- Model answer
> > If $(x - a)$ is a factor of a polynomial with integer coefficients and leading coefficient 1, then $a$ times the other constant terms gives the constant term. So an integer root must divide the constant term.
>
>
> ### Question 5-4
> True or false? $(x + 1)$ is a factor of $x^3 + 1$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $f(-1) = 0$.
>
>
> ### Question 5-5
> True or false? The remainder when $f(x)$ is divided by $(x - 4)$ is $f(-4)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is $f(4)$.
>
>
> ### Question 5-6
> True or false? A cubic always has at least one real root. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Its ends go to $\pm\infty$ in opposite directions, so it crosses the axis.
>
>
> ### Question 5-7
> True or false? $y = (x - 1)^2(x + 2)$ crosses the $x$-axis at $x = 1$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Repeated root: it touches.
>
>
> ### Question 5-8
> Find the remainder when $2 x^{3} + 3 x^{2} + 9 x - 2$ is divided by $(x + 1)$. [2]
>
> > [!mine]- Worked answer
> > Remainder theorem: the remainder is $f(-1)$.
> > $f(-1) = -10$
> > **Answer: $-10$**
>
>
> ### Question 5-9
> $(x + 1)$ is a factor of $f(x) = x^{3} - 4 x^{2} - 5 x + k$. Find $k$. [2]
>
> > [!mine]- Worked answer
> > $f(-1) = 0$
> > $0 + k = 0$
> > $k = 0$
> > **Answer: $0$**
>
>
> ### Question 5-10
> Factorise fully $x^{3} + 2 x^{2} - x - 2$. (It has $(x - 1)$ as a factor.) [3]
>
> > [!mine]- Worked answer
> > Divide by $(x - 1)$: quotient $x^{2} + 3 x + 2$.
> > Factorise the quadratic.
> > $= \left(x - 1\right) \left(x + 1\right) \left(x + 2\right)$
> > **Answer: $\left(x - 1\right) \left(x + 1\right) \left(x + 2\right)$**
>
>
> ### Question 5-11
> Solve $x^{3} - 5 x^{2} + 2 x + 8 = 0$. [4]
>
> > [!mine]- Worked answer
> > Find one root by trial: $f(2) = 0$.
> > Divide: $x^{3} - 5 x^{2} + 2 x + 8 = (x - 2)(x^{2} - 3 x - 4)$
> > $x = -1, 2, 4$
> > **Answer: $x = -1, x = 2, x = 4$**
>
>
> ### Question 5-12
> Divide $x^{3} + 4 x^{2} - 3 x - 14$ by $(x + 4)$. Give the quotient. [3]
>
> > [!mine]- Worked answer
> > Long division (or compare coefficients).
> > Quotient $x^{2} - 3$, remainder $-2$
> > **Answer: $x^{2} - 3$**
>
>
> ### Question 5-13
> Simplify $\dfrac{x^{2} - 4 x - 12}{x^{2} - 2 x - 8}$. [2]
>
> > [!mine]- Worked answer
> > Factorise: $\dfrac{\left(x - 6\right) \left(x + 2\right)}{\left(x - 4\right) \left(x + 2\right)}$
> > Cancel $(x + 2)$: $\frac{x - 6}{x - 4}$
> > **Answer: $\frac{x - 6}{x - 4}$**
>
>
> ### Question 5-14
> Find the remainder when $2 x^{3} - x^{2} + 2 x + 7$ is divided by $(x + 2)$. [2]
>
> > [!mine]- Worked answer
> > Remainder theorem: the remainder is $f(-2)$.
> > $f(-2) = -17$
> > **Answer: $-17$**
>
>
> ### Question 5-15
> $(x + 4)$ is a factor of $f(x) = x^{3} - 4 x^{2} + 5 x + k$. Find $k$. [2]
>
> > [!mine]- Worked answer
> > $f(-4) = 0$
> > $-148 + k = 0$
> > $k = 148$
> > **Answer: $148$**
>
>
> ### Question 5-16
> Factorise fully $x^{3} + 4 x^{2} - x - 4$. (It has $(x - 1)$ as a factor.) [3]
>
> > [!mine]- Worked answer
> > Divide by $(x - 1)$: quotient $x^{2} + 5 x + 4$.
> > Factorise the quadratic.
> > $= \left(x - 1\right) \left(x + 1\right) \left(x + 4\right)$
> > **Answer: $\left(x - 1\right) \left(x + 1\right) \left(x + 4\right)$**
>
>
> ### Question 5-17
> Solve $x^{3} + 5 x^{2} - 16 x - 80 = 0$. [4]
>
> > [!mine]- Worked answer
> > Find one root by trial: $f(-5) = 0$.
> > Divide: $x^{3} + 5 x^{2} - 16 x - 80 = (x + 5)(x^{2} - 16)$
> > $x = -5, -4, 4$
> > **Answer: $x = -5, x = -4, x = 4$**
>
>
> ### Question 5-18
> Divide $x^{3} - 6 x^{2} + 6 x + 2$ by $(x - 2)$. Give the quotient. [3]
>
> > [!mine]- Worked answer
> > Long division (or compare coefficients).
> > Quotient $x^{2} - 4 x - 2$, remainder $-2$
> > **Answer: $x^{2} - 4 x - 2$**
>
>
> ### Question 5-19
> Simplify $\dfrac{x^{2} - 6 x}{x^{2} + 6 x}$. [2]
>
> > [!mine]- Worked answer
> > Factorise: $\dfrac{x \left(x - 6\right)}{x \left(x + 6\right)}$
> > Cancel $(x)$: $\frac{x - 6}{x + 6}$
> > **Answer: $\frac{x - 6}{x + 6}$**
>
>
> ### Question 5-20
> Find the remainder when $x^{3} + 6 x^{2} - 2 x + 9$ is divided by $(x - 4)$. [2]
>
> > [!mine]- Worked answer
> > Remainder theorem: the remainder is $f(4)$.
> > $f(4) = 161$
> > **Answer: $161$**
>
>
> ### Question 5-21
> $(x + 4)$ is a factor of $f(x) = x^{3} + 6 x^{2} + 7 x + k$. Find $k$. [2]
>
> > [!mine]- Worked answer
> > $f(-4) = 0$
> > $4 + k = 0$
> > $k = -4$
> > **Answer: $-4$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
