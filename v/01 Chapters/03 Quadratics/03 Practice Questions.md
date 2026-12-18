---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 3
page: "questions"
tags: ["oc/ch03", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] **Questions** [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Practice Questions|◀ 2]] [[04 Practice Questions|4 ▶]]

# 3 · Practice Questions

> [!lede]
> 24 questions for chapter 3

> [!about]- How this page works
> 10 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 3})
```

> [!list]- Show all 24 questions as one long list (for searching or printing)
> ### Question 3-1
> Prove that $x^2 - 4x + 7 > 0$ for all real $x$. [3]
>
> > [!mine]- Mark scheme
> > - $x^2 - 4x + 7 = (x - 2)^2 + 3$ ✓
> > - $(x - 2)^2 \ge 0$ ✓
> > - so the expression is at least 3, which is positive ✓
>
>
> ### Question 3-2
> Find the values of $k$ for which $kx^2 + 4x + k = 0$ has equal roots. [3]
>
> > [!mine]- Mark scheme
> > - $\Delta = 16 - 4k^2$ ✓
> > - Set $16 - 4k^2 = 0$ ✓
> > - $k = \pm 2$ ✓
>
>
> ### Question 3-3
> Why does the sign of the discriminant decide the number of real roots? [4]
>
> > [!mine]- Model answer
> > In the formula the discriminant sits under the square root. A positive number has two square roots giving two roots, zero gives one root, and a negative number has no real square root so there are no real roots.
>
>
> ### Question 3-4
> Why does completing the square show the minimum value of $x^2 + bx + c$? [3]
>
> > [!mine]- Model answer
> > The square $(x + b/2)^2$ is never negative and equals 0 only at $x = -b/2$. So the expression is smallest there, and the minimum value is the constant left over.
>
>
> ### Question 3-5
> True or false? A quadratic with $\Delta = 0$ touches the $x$-axis. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It has one repeated root.
>
>
> ### Question 3-6
> True or false? $x^2 + 1 = 0$ has two real roots. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\Delta = -4 < 0$: no real roots.
>
>
> ### Question 3-7
> True or false? The line of symmetry of $y = x^2 - 6x$ is $x = 3$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $(x - 3)^2 - 9$.
>
>
> ### Question 3-8
> True or false? If $a < 0$, the vertex of $y = ax^2 + bx + c$ is a minimum. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is a maximum.
>
>
> ### Question 3-9
> True or false? The roots of $x^2 - 5x + 6 = 0$ add to 5. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Sum $= -b/a = 5$ (roots 2 and 3).
>
>
> ### Question 3-10
> True or false? $2^{2x} - 3 \cdot 2^x + 2 = 0$ is a quadratic in $2^x$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Let $u = 2^x$: $u^2 - 3u + 2 = 0$.
>
>
> ### Question 3-11
> Solve $x^{2} + 4 x + 3 = 0$. [2]
>
> > [!mine]- Worked answer
> > Factorise: $\left(x + 1\right) \left(x + 3\right) = 0$
> > $x = -3 \text{ or } x = -1$
> > **Answer: $x = -3 \text{ or } x = -1$**
>
>
> ### Question 3-12
> Write $3 x^{2} + 18 x + 38$ in the form $a(x + p)^2 + q$. Hence state the coordinates of the turning point of $y = 3 x^{2} + 18 x + 38$. [3]
>
> > [!mine]- Worked answer
> > Take out the factor 3: half the coefficient of $x$ is $3$.
> > $3 x^{2} + 18 x + 38 = 3\left(x + 3\right)^{2} + 11$
> > The turning point is $(-3, 11)$.
> > **Answer: $3\left(x + 3\right)^{2} + 11;\ (-3, 11)$**
>
>
> ### Question 3-13
> Find the set of values of $k$ for which $3x^2 + kx + 3 = 0$ has no real roots. (Use $x$ for $k$ when you type the answer, e.g. -2 < x < 2.) [3]
>
> > [!mine]- Worked answer
> > No real roots: $b^2 - 4ac < 0$.
> > $k^2 < 36$
> > $-6 < k < 6$
> > **Answer: $-6 < k < 6$**
>
>
> ### Question 3-14
> Solve $2 x^{2} + 4 x - 8 = 0$, giving your answers in exact (surd) form. [3]
>
> > [!mine]- Worked answer
> > $x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ with $a = 2, b = 4, c = -8$.
> > $b^2 - 4ac = 80$
> > $x = \dfrac{-4 \pm \sqrt{80}}{4}$
> > **Answer: $x = -1 + \sqrt{5} \text{ or } x = - \sqrt{5} - 1$**
>
>
> ### Question 3-15
> Find the coordinates of the turning point of $y = x^{2} + 8 x + 8$ and say whether it is a maximum or a minimum. (Type the coordinates.) [3]
>
> > [!mine]- Worked answer
> > $x = -\dfrac{b}{2a} = -4$
> > $y = -8$
> > $a > 0$, so it is a minimum.
> > **Answer: $(-4, -8)\text{, a minimum}$**
>
>
> ### Question 3-16
> Solve $x^{4} - 40 x^{2} + 144 = 0$. [3]
>
> > [!mine]- Worked answer
> > Let $u = x^2$: a quadratic in $u$.
> > $(u - 4)(u - 36) = 0$, so $u = 4$ or $u = 36$.
> > $x = -6, -2, 2, 6$
> > **Answer: $-6, -2, 2, 6$**
>
>
> ### Question 3-17
> Solve $2 x^{2} + 7 x + 3 = 0$. [2]
>
> > [!mine]- Worked answer
> > Factorise: $\left(x + 3\right) \left(2 x + 1\right) = 0$
> > $x = -3 \text{ or } x = - \frac{1}{2}$
> > **Answer: $x = -3 \text{ or } x = - \frac{1}{2}$**
>
>
> ### Question 3-18
> Write $- x^{2} - 8 x - 12$ in the form $a(x + p)^2 + q$. Hence state the coordinates of the turning point of $y = - x^{2} - 8 x - 12$. [3]
>
> > [!mine]- Worked answer
> > Take out the factor -1: half the coefficient of $x$ is $4$.
> > $- x^{2} - 8 x - 12 = -\left(x + 4\right)^{2} + 4$
> > The turning point is $(-4, 4)$.
> > **Answer: $-\left(x + 4\right)^{2} + 4;\ (-4, 4)$**
>
>
> ### Question 3-19
> The equation $x^2 + kx + 2 = 0$ has equal roots. Find the possible values of $k$. [3]
>
> > [!mine]- Worked answer
> > Equal roots: $b^2 - 4ac = 0$.
> > $k^2 - 4(1)(2) = 0$, so $k^2 = 8$
> > $k = \pm 2 \sqrt{2}$
> > **Answer: $k = \pm 2 \sqrt{2}$**
>
>
> ### Question 3-20
> Solve $3 x^{2} + 2 x - 7 = 0$, giving your answers in exact (surd) form. [3]
>
> > [!mine]- Worked answer
> > $x = \dfrac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ with $a = 3, b = 2, c = -7$.
> > $b^2 - 4ac = 88$
> > $x = \dfrac{-2 \pm \sqrt{88}}{6}$
> > **Answer: $x = - \frac{1}{3} + \frac{\sqrt{22}}{3} \text{ or } x = - \frac{\sqrt{22}}{3} - \frac{1}{3}$**
>
>
> ### Question 3-21
> Find the coordinates of the turning point of $y = x^{2} - 16 x - 6$ and say whether it is a maximum or a minimum. (Type the coordinates.) [3]
>
> > [!mine]- Worked answer
> > $x = -\dfrac{b}{2a} = 8$
> > $y = -70$
> > $a > 0$, so it is a minimum.
> > **Answer: $(8, -70)\text{, a minimum}$**
>
>
> ### Question 3-22
> Solve $x^{4} - 52 x^{2} + 576 = 0$. [3]
>
> > [!mine]- Worked answer
> > Let $u = x^2$: a quadratic in $u$.
> > $(u - 16)(u - 36) = 0$, so $u = 16$ or $u = 36$.
> > $x = -6, -4, 4, 6$
> > **Answer: $-6, -4, 4, 6$**
>
>
> ### Question 3-23
> Solve $x^{2} + 11 x + 24 = 0$. [2]
>
> > [!mine]- Worked answer
> > Factorise: $\left(x + 3\right) \left(x + 8\right) = 0$
> > $x = -8 \text{ or } x = -3$
> > **Answer: $x = -8 \text{ or } x = -3$**
>
>
> ### Question 3-24
> Write $3 x^{2} - 36 x + 103$ in the form $a(x + p)^2 + q$. Hence state the coordinates of the turning point of $y = 3 x^{2} - 36 x + 103$. [3]
>
> > [!mine]- Worked answer
> > Take out the factor 3: half the coefficient of $x$ is $-6$.
> > $3 x^{2} - 36 x + 103 = 3\left(x - 6\right)^{2} - 5$
> > The turning point is $(6, -5)$.
> > **Answer: $3\left(x - 6\right)^{2} - 5;\ (6, -5)$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
