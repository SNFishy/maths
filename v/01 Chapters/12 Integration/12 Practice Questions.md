---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 12
page: "questions"
tags: ["oc/ch12", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] **Questions** [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Practice Questions|◀ 11]] [[13 Practice Questions|13 ▶]]

# 12 · Practice Questions

> [!lede]
> 14 questions for chapter 12

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 12})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 12-1
> Find $\displaystyle\int \left(- 3 x - \frac{2}{\sqrt{x}}\right)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Add one to the power and divide by the new power: $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + c$.
> > $= - 4 \sqrt{x} - \frac{3 x^{2}}{2} + c$
> > **Answer: $- 4 \sqrt{x} - \frac{3 x^{2}}{2} + c$**
>
>
> ### Question 12-2
> Evaluate $\displaystyle\int_{-1}^{4} \left(2 x^{2} + 3 x + 4\right)dx$. [3]
>
> > [!mine]- Worked answer
> > $\left[\frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x\right]_{-1}^{4}$
> > $= (\frac{248}{3}) - (- \frac{19}{6})$
> > $= \frac{515}{6}$
> > **Answer: $\frac{515}{6}$**
>
>
> ### Question 12-3
> Find the area enclosed by the curve $y = - x^{2} - 2 x$ and the $x$-axis. [4]
>
> > [!mine]- Worked answer
> > Roots: $x = -2$ and $x = 0$
> > $\displaystyle\int_{-2}^{0} \left(- x^{2} - 2 x\right)dx$
> > $= \frac{4}{3}$
> > **Answer: $\frac{4}{3}$**
>
>
> ### Question 12-4
> A curve has $\dfrac{dy}{dx} = - 2 x^{2} + 3 x + 4$ and passes through $(-1, -6)$. Find $y$ in terms of $x$. [4]
>
> > [!mine]- Worked answer
> > $y = - \frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x + c$
> > $-6 = - \frac{11}{6} + c$, so $c = - \frac{25}{6}$
> > $y = - \frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x - \frac{25}{6}$
> > **Answer: $y = - \frac{2 x^{3}}{3} + \frac{3 x^{2}}{2} + 4 x - \frac{25}{6}$**
>
>
> ### Question 12-5
> Find the area of the region enclosed by the line $y = 3 x + 2$ and the curve $y = x^{2} - 2 x + 6$. [5]
>
> > [!mine]- Worked answer
> > Intersections: $x^{2} - 2 x + 6 = 3 x + 2$ gives $x = 1, 4$
> > Area $= \displaystyle\int_{1}^{4} \left(- x^{2} + 5 x - 4\right)dx$
> > $= \frac{9}{2}$
> > **Answer: $\frac{9}{2}$**
>
>
> ### Question 12-6
> Find $\displaystyle\int \left(- 2 \sqrt{x} - \frac{1}{\sqrt{x}}\right)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Add one to the power and divide by the new power: $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + c$.
> > $= - \frac{4 x^{\frac{3}{2}}}{3} - 2 \sqrt{x} + c$
> > **Answer: $- \frac{4 x^{\frac{3}{2}}}{3} - 2 \sqrt{x} + c$**
>
>
> ### Question 12-7
> Evaluate $\displaystyle\int_{-3}^{4} \left(- x^{2} + 4 x - 3\right)dx$. [3]
>
> > [!mine]- Worked answer
> > $\left[- \frac{x^{3}}{3} + 2 x^{2} - 3 x\right]_{-3}^{4}$
> > $= (- \frac{4}{3}) - (36)$
> > $= - \frac{112}{3}$
> > **Answer: $- \frac{112}{3}$**
>
>
> ### Question 12-8
> Find the area enclosed by the curve $y = - x^{2} + 5 x - 4$ and the $x$-axis. [4]
>
> > [!mine]- Worked answer
> > Roots: $x = 1$ and $x = 4$
> > $\displaystyle\int_{1}^{4} \left(- x^{2} + 5 x - 4\right)dx$
> > $= \frac{9}{2}$
> > **Answer: $\frac{9}{2}$**
>
>
> ### Question 12-9
> A curve has $\dfrac{dy}{dx} = 3 x^{2} + 4$ and passes through $(2, -9)$. Find $y$ in terms of $x$. [4]
>
> > [!mine]- Worked answer
> > $y = x^{3} + 4 x + c$
> > $-9 = 16 + c$, so $c = -25$
> > $y = x^{3} + 4 x - 25$
> > **Answer: $y = x^{3} + 4 x - 25$**
>
>
> ### Question 12-10
> Find the area of the region enclosed by the line $y = 3 x + 1$ and the curve $y = x^{2} + 5 x + 1$. [5]
>
> > [!mine]- Worked answer
> > Intersections: $x^{2} + 5 x + 1 = 3 x + 1$ gives $x = -2, 0$
> > Area $= \displaystyle\int_{-2}^{0} \left(- x^{2} - 2 x\right)dx$
> > $= \frac{4}{3}$
> > **Answer: $\frac{4}{3}$**
>
>
> ### Question 12-11
> Find $\displaystyle\int \left(- 4 x^{\frac{3}{2}} + 3 x\right)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Add one to the power and divide by the new power: $\int x^n\,dx = \dfrac{x^{n+1}}{n+1} + c$.
> > $= - \frac{8 x^{\frac{5}{2}}}{5} + \frac{3 x^{2}}{2} + c$
> > **Answer: $- \frac{8 x^{\frac{5}{2}}}{5} + \frac{3 x^{2}}{2} + c$**
>
>
> ### Question 12-12
> Evaluate $\displaystyle\int_{-3}^{3} \left(3 x^{2} - 2 x - 6\right)dx$. [3]
>
> > [!mine]- Worked answer
> > $\left[x^{3} - x^{2} - 6 x\right]_{-3}^{3}$
> > $= (0) - (-18)$
> > $= 18$
> > **Answer: $18$**
>
>
> ### Question 12-13
> Find the area enclosed by the curve $y = - x^{2} + 6 x - 5$ and the $x$-axis. [4]
>
> > [!mine]- Worked answer
> > Roots: $x = 1$ and $x = 5$
> > $\displaystyle\int_{1}^{5} \left(- x^{2} + 6 x - 5\right)dx$
> > $= \frac{32}{3}$
> > **Answer: $\frac{32}{3}$**
>
>
> ### Question 12-14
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
