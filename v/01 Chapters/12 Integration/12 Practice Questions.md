---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 12
page: "questions"
tags: ["oc/ch12", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] **Questions** [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Practice Questions|◀ 11]] [[13 Practice Questions|13 ▶]]

# 12 · Practice Questions

> [!lede]
> 21 questions for chapter 12

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 12})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 12-1
> A curve has $\frac{dy}{dx} = 3x^2 - 4$ and passes through $(2, 5)$. Find its equation. [3]
>
> > [!mine]- Mark scheme
> > - $y = x^3 - 4x + c$ ✓
> > - $5 = 8 - 8 + c$ ✓
> > - $y = x^3 - 4x + 5$ ✓
>
>
> ### Question 12-2
> Why can't you use $\frac{x^{n+1}}{n+1}$ when $n = -1$? [2]
>
> > [!mine]- Model answer
> > You would divide by zero. The integral of $x^{-1}$ is $\ln|x|$, which is not a power of $x$.
>
>
> ### Question 12-3
> Why must you split an area at the roots? [3]
>
> > [!mine]- Model answer
> > Parts below the axis give negative integrals, which cancel parts above. Splitting and adding absolute values gives the true total area.
>
>
> ### Question 12-4
> True or false? $\int_a^b f\,dx$ is always the area between the curve and the axis. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Parts below the axis count negatively.
>
>
> ### Question 12-5
> True or false? $\int_a^a f(x)\,dx = 0$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $F(a) - F(a) = 0$.
>
>
> ### Question 12-6
> True or false? $\int_a^b f\,dx = -\int_b^a f\,dx$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Swapping limits changes the sign.
>
>
> ### Question 12-7
> True or false? $\int x^{-1}\,dx = \frac{x^0}{0}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is $\ln|x| + c$.
>
>
> ### Question 12-8
> Find $\displaystyle\int \left(- 3 x - \frac{2}{\sqrt{x}}\right)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Add one to the power and divide by the new power: $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + c$.
> > $= - 4 \sqrt{x} - \frac{3 x^{2}}{2} + c$
> > **Answer: $- 4 \sqrt{x} - \frac{3 x^{2}}{2} + c$**
>
>
> ### Question 12-9
> Evaluate $\displaystyle\int_{-1}^{4} \left(2 x^{2} + 3 x + 4\right)dx$. [3]
>
> > [!mine]- Worked answer
> > $\left[\frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x\right]_{-1}^{4}$
> > $= (\frac{248}{3}) - (- \frac{19}{6})$
> > $= \frac{515}{6}$
> > **Answer: $\frac{515}{6}$**
>
>
> ### Question 12-10
> Find the area enclosed by the curve $y = - x^{2} - 2 x$ and the $x$-axis. [4]
>
> > [!mine]- Worked answer
> > Roots: $x = -2$ and $x = 0$
> > $\displaystyle\int_{-2}^{0} \left(- x^{2} - 2 x\right)dx$
> > $= \frac{4}{3}$
> > **Answer: $\frac{4}{3}$**
>
>
> ### Question 12-11
> A curve has $\dfrac{dy}{dx} = - 2 x^{2} + 3 x + 4$ and passes through $(-1, -6)$. Find $y$ in terms of $x$. [4]
>
> > [!mine]- Worked answer
> > $y = - \frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x + c$
> > $-6 = - \frac{11}{6} + c$, so $c = - \frac{25}{6}$
> > $y = - \frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x - \frac{25}{6}$
> > **Answer: $y = - \frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x - \frac{25}{6}$**
>
>
> ### Question 12-12
> Find the area of the region enclosed by the line $y = 3 x + 2$ and the curve $y = x^{2} - 2 x + 6$. [5]
>
> > [!mine]- Worked answer
> > Intersections: $x^{2} - 2 x + 6 = 3 x + 2$ gives $x = 1, 4$
> > Area $= \displaystyle\int_{1}^{4} \left(- x^{2} + 5 x - 4\right)dx$
> > $= \frac{9}{2}$
> > **Answer: $\frac{9}{2}$**
>
>
> ### Question 12-13
> Find $\displaystyle\int \left(- 2 \sqrt{x} - \frac{1}{\sqrt{x}}\right)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Add one to the power and divide by the new power: $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + c$.
> > $= - \frac{4 x^{\frac{3}{2}}}{3} - 2 \sqrt{x} + c$
> > **Answer: $- \frac{4 x^{\frac{3}{2}}}{3} - 2 \sqrt{x} + c$**
>
>
> ### Question 12-14
> Evaluate $\displaystyle\int_{-3}^{4} \left(- x^{2} + 4 x - 3\right)dx$. [3]
>
> > [!mine]- Worked answer
> > $\left[- \frac{x^{3}}{3} + 2 x^{2} - 3 x\right]_{-3}^{4}$
> > $= (- \frac{4}{3}) - (36)$
> > $= - \frac{112}{3}$
> > **Answer: $- \frac{112}{3}$**
>
>
> ### Question 12-15
> Find the area enclosed by the curve $y = - x^{2} + 5 x - 4$ and the $x$-axis. [4]
>
> > [!mine]- Worked answer
> > Roots: $x = 1$ and $x = 4$
> > $\displaystyle\int_{1}^{4} \left(- x^{2} + 5 x - 4\right)dx$
> > $= \frac{9}{2}$
> > **Answer: $\frac{9}{2}$**
>
>
> ### Question 12-16
> A curve has $\dfrac{dy}{dx} = 3 x^{2} + 4$ and passes through $(2, -9)$. Find $y$ in terms of $x$. [4]
>
> > [!mine]- Worked answer
> > $y = x^{3} + 4 x + c$
> > $-9 = 16 + c$, so $c = -25$
> > $y = x^{3} + 4 x - 25$
> > **Answer: $y = x^{3} + 4 x - 25$**
>
>
> ### Question 12-17
> Find the area of the region enclosed by the line $y = 3 x + 1$ and the curve $y = x^{2} + 5 x + 1$. [5]
>
> > [!mine]- Worked answer
> > Intersections: $x^{2} + 5 x + 1 = 3 x + 1$ gives $x = -2, 0$
> > Area $= \displaystyle\int_{-2}^{0} \left(- x^{2} - 2 x\right)dx$
> > $= \frac{4}{3}$
> > **Answer: $\frac{4}{3}$**
>
>
> ### Question 12-18
> Find $\displaystyle\int \left(- 4 x^{\frac{3}{2}} + 3 x\right)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Add one to the power and divide by the new power: $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + c$.
> > $= - \frac{8 x^{\frac{5}{2}}}{5} + \frac{3 x^{2}}{2} + c$
> > **Answer: $- \frac{8 x^{\frac{5}{2}}}{5} + \frac{3 x^{2}}{2} + c$**
>
>
> ### Question 12-19
> Evaluate $\displaystyle\int_{-3}^{3} \left(3 x^{2} - 2 x - 6\right)dx$. [3]
>
> > [!mine]- Worked answer
> > $\left[x^{3} - x^{2} - 6 x\right]_{-3}^{3}$
> > $= (0) - (-18)$
> > $= 18$
> > **Answer: $18$**
>
>
> ### Question 12-20
> Find the area enclosed by the curve $y = - x^{2} + 6 x - 5$ and the $x$-axis. [4]
>
> > [!mine]- Worked answer
> > Roots: $x = 1$ and $x = 5$
> > $\displaystyle\int_{1}^{5} \left(- x^{2} + 6 x - 5\right)dx$
> > $= \frac{32}{3}$
> > **Answer: $\frac{32}{3}$**
>
>
> ### Question 12-21
> A curve has $\dfrac{dy}{dx} = 2 x^{2} + x + 5$ and passes through $(0, 0)$. Find $y$ in terms of $x$. [4]
>
> > [!mine]- Worked answer
> > $y = \frac{2 x^{3}}{3} + \frac{x^{2}}{2} + 5 x + c$
> > $0 = 0 + c$, so $c = 0$
> > $y = \frac{2 x^{3}}{3} + \frac{x^{2}}{2} + 5 x$
> > **Answer: $y = \frac{2 x^{3}}{3} + \frac{x^{2}}{2} + 5 x$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
