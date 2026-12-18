---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 19
page: "questions"
tags: ["oc/ch19", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 19"]]})
```

> [!tabs]
> [[19 Source Notes|Source]] [[19 Simple Notes|Simple]] [[19 Derivations|Proofs]] [[19 Flashcards|Flashcards]] **Questions** [[19 Exam Paper|Paper]] [[19 Definitions|Defs]] [[19 Equations|Eqns]] [[18 Practice Questions|◀ 18]] [[20 Practice Questions|20 ▶]]

# 19 · Practice Questions

> [!lede]
> 21 questions for chapter 19

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 19})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 19-1
> Show that $x^3 - 3x - 1 = 0$ has a root between 1 and 2. [2]
>
> > [!mine]- Mark scheme
> > - $f(1) = -3 < 0$ and $f(2) = 1 > 0$ ✓
> > - sign change and $f$ continuous so a root lies between ✓
>
>
> ### Question 19-2
> Why does the trapezium rule overestimate for a convex curve? [2]
>
> > [!mine]- Model answer
> > The curve bends below each straight chord, so the trapezia include extra area above the curve.
>
>
> ### Question 19-3
> Why can a change of sign fail to show a root? [2]
>
> > [!mine]- Model answer
> > The function may be discontinuous, like $\frac1x$, jumping from negative to positive without crossing zero.
>
>
> ### Question 19-4
> True or false? If $f(1) < 0$ and $f(2) > 0$ there must be a root in $(1, 2)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only if $f$ is continuous.
>
>
> ### Question 19-5
> True or false? More strips make the trapezium rule more accurate. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The error shrinks as $h$ shrinks.
>
>
> ### Question 19-6
> True or false? Newton–Raphson always converges. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It can diverge or jump to another root.
>
>
> ### Question 19-7
> True or false? $x = \cos t$, $y = \sin t$ traces a unit circle. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $x^2 + y^2 = 1$.
>
>
> ### Question 19-8
> Use one iteration of the Newton–Raphson method with $x_0 = 0.5$ to find an approximation to a root of $x^{3} - 4 x^{2} + x + 5 = 0$. Give $x_1$ to 4 decimal places. [3]
>
> > [!mine]- Worked answer
> > $f'(x) = 3 x^{2} - 8 x + 1$
> > $x_1 = x_0 - \dfrac{f(x_0)}{f'(x_0)} = 0.5 - \dfrac{4.625}{-2.25}$
> > $= 2.5556$
> > **Answer: $2.5556$**
>
>
> ### Question 19-9
> Use the iteration $x_{n+1} = \sqrt[3]{5x_n + 4}$ with $x_0 = 1$ to find $x_3$, to 4 decimal places. [3]
>
> > [!mine]- Worked answer
> > $x_1 = 2.080084$
> > $x_2 = 2.432904$
> > $x_3 = 2.5284$
> > **Answer: $2.5284$**
>
>
> ### Question 19-10
> Use the trapezium rule with $4$ strips to estimate $\displaystyle\int_{0}^{2} \frac{1}{x + 1}\,dx$. Give 3 s.f. [4]
>
> > [!mine]- Worked answer
> > $h = \frac{1}{2}$; $y$-values: 1, 0.66667, 0.5, 0.4, 0.33333
> > $\dfrac{h}{2}[y_0 + y_4 + 2(\ldots)]$
> > $\approx 1.12$
> > **Answer: $1.12$**
>
>
> ### Question 19-11
> Find the Cartesian equation of the curve $x = 1\cos t$, $y = 3\sin t$. [3]
>
> > [!mine]- Worked answer
> > $\cos^2 t + \sin^2 t = 1$
> > $\dfrac{x^2}{1} + \dfrac{y^2}{9} = 1$
> > **Answer: $\dfrac{x^2}{1} + \dfrac{y^2}{9} = 1$**
>
>
> ### Question 19-12
> $f(x) = x^{3} + x - 3$. Calculate $f(1.2) \times f(1.3)$ to 3 s.f., and so say whether there is a root between them. [3]
>
> > [!mine]- Worked answer
> > $f(1.2) = -0.072$, $f(1.3) = 0.497$
> > Product $= -0.0358$
> > Negative product: a change of sign, so (as $f$ is continuous) a root lies in the interval.
> > **Answer: $-0.0358$**
>
>
> ### Question 19-13
> A curve has parametric equations $x = t^{3}$, $y = t^{2} - 4$. Find the coordinates of the point where $t = -2$. [1]
>
> > [!mine]- Worked answer
> > $x = -8$, $y = 0$
> > **Answer: $(-8, 0)$**
>
>
> ### Question 19-14
> Use one iteration of the Newton–Raphson method with $x_0 = 2$ to find an approximation to a root of $x^{3} + x^{2} - 5 x + 5 = 0$. Give $x_1$ to 4 decimal places. [3]
>
> > [!mine]- Worked answer
> > $f'(x) = 3 x^{2} + 2 x - 5$
> > $x_1 = x_0 - \dfrac{f(x_0)}{f'(x_0)} = 2 - \dfrac{7}{11}$
> > $= 1.3636$
> > **Answer: $1.3636$**
>
>
> ### Question 19-15
> Use the iteration $x_{n+1} = \sqrt[3]{5x_n + 5}$ with $x_0 = 1$ to find $x_3$, to 4 decimal places. [3]
>
> > [!mine]- Worked answer
> > $x_1 = 2.154435$
> > $x_2 = 2.507825$
> > $x_3 = 2.5982$
> > **Answer: $2.5982$**
>
>
> ### Question 19-16
> Use the trapezium rule with $2$ strips to estimate $\displaystyle\int_{0}^{1} \sqrt{x^{2} + 1}\,dx$. Give 3 s.f. [4]
>
> > [!mine]- Worked answer
> > $h = \frac{1}{2}$; $y$-values: 1, 1.1180, 1.4142
> > $\dfrac{h}{2}[y_0 + y_2 + 2(\ldots)]$
> > $\approx 1.16$
> > **Answer: $1.16$**
>
>
> ### Question 19-17
> Find the Cartesian equation of the curve $x = 4\cos t$, $y = 5\sin t$. [3]
>
> > [!mine]- Worked answer
> > $\cos^2 t + \sin^2 t = 1$
> > $\dfrac{x^2}{16} + \dfrac{y^2}{25} = 1$
> > **Answer: $\dfrac{x^2}{16} + \dfrac{y^2}{25} = 1$**
>
>
> ### Question 19-18
> $f(x) = x^{3} + 3 x + 3$. Calculate $f(-0.9) \times f(-0.8)$ to 3 s.f., and so say whether there is a root between them. [3]
>
> > [!mine]- Worked answer
> > $f(-0.9) = -0.429$, $f(-0.8) = 0.088$
> > Product $= -0.0378$
> > Negative product: a change of sign, so (as $f$ is continuous) a root lies in the interval.
> > **Answer: $-0.0378$**
>
>
> ### Question 19-19
> A curve has parametric equations $x = 3 t^{2} - t$, $y = 4 - t$. Find the coordinates of the point where $t = -1$. [1]
>
> > [!mine]- Worked answer
> > $x = 4$, $y = 5$
> > **Answer: $(4, 5)$**
>
>
> ### Question 19-20
> Use one iteration of the Newton–Raphson method with $x_0 = 0.5$ to find an approximation to a root of $x^{3} + 2 x^{2} + 2 = 0$. Give $x_1$ to 4 decimal places. [3]
>
> > [!mine]- Worked answer
> > $f'(x) = 3 x^{2} + 4 x$
> > $x_1 = x_0 - \dfrac{f(x_0)}{f'(x_0)} = 0.5 - \dfrac{2.625}{2.75}$
> > $= -0.4545$
> > **Answer: $-0.4545$**
>
>
> ### Question 19-21
> Use the iteration $x_{n+1} = \sqrt[3]{7x_n + 2}$ with $x_0 = 3$ to find $x_3$, to 4 decimal places. [3]
>
> > [!mine]- Worked answer
> > $x_1 = 2.843867$
> > $x_2 = 2.798088$
> > $x_3 = 2.7844$
> > **Answer: $2.7844$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
