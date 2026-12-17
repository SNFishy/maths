---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 11
page: "questions"
tags: ["oc/ch11", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] **Questions** [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] [[11 Equations|Eqns]] [[10 Practice Questions|◀ 10]] [[12 Practice Questions|12 ▶]]

# 11 · Practice Questions

> [!lede]
> 14 questions for chapter 11

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 11})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 11-1
> Find $\dfrac{dy}{dx}$ when $y = 4 x^{4} + \frac{5}{x}$. [2]
>
> > [!mine]- Worked answer
> > Multiply by the power, then reduce the power by one: $\dfrac{d}{dx}x^n = nx^{n-1}$.
> > $\dfrac{dy}{dx} = 16 x^{3} - \frac{5}{x^{2}}$
> > **Answer: $16 x^{3} - \frac{5}{x^{2}}$**
>
>
> ### Question 11-2
> Find the gradient of $y = 2 x^{3} + 2 x^{2} + 9 x + 9$ at the point where $x = -1$. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = 6 x^{2} + 4 x + 9$
> > At $x = -1$: $11$
> > **Answer: $11$**
>
>
> ### Question 11-3
> Find the equation of the normal to $y = x^{3} + 2 x^{2} - 6 x + 2$ at the point where $x = 3$. [4]
>
> > [!mine]- Worked answer
> > Point $(3, 29)$
> > $\dfrac{dy}{dx} = 3 x^{2} + 4 x - 6 = 33$ at $x = 3$
> > Normal gradient $= -\dfrac{1}{33} = - \frac{1}{33}$
> > $y - 29 = - \frac{1}{33}(x - 3)$, so $y = \frac{320}{11} - \frac{x}{33}$
> > **Answer: $y = \frac{320}{11} - \frac{x}{33}$**
>
>
> ### Question 11-4
> Find the coordinates of the stationary points on $y = 2 x^{3} - 3 x^{2} - 72 x + 1$. [4]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = 6 x^{2} - 6 x - 72 = 0$
> > $x = -3$ or $x = 4$
> > $y = 136$ and $y = -207$
> > **Answer: $(-3, 136) \text{ and } (4, -207)$**
>
>
> ### Question 11-5
> The curve $y = - x^{3} + 6 x^{2}$ has a stationary point at $x = 4$. Is it a maximum or a minimum? [3]
>
> > [!mine]- Worked answer
> > $\dfrac{d^2y}{dx^2} = 12 - 6 x$
> > At $x = 4$: $-12$, negative
> > So it is a maximum.
> > **Answer: $\text{maximum}$**
>
>
> ### Question 11-6
> Find the set of values of $x$ for which $f(x) = x^{3} - \frac{15 x^{2}}{2} + 18 x$ is increasing. [3]
>
> > [!mine]- Worked answer
> > $f'(x) = 3 x^{2} - 15 x + 18 = 3(x^{2} - 5 x + 6)$
> > Increasing: $f'(x) > 0$
> > $x < 2 \text{ or } x > 3$
> > **Answer: $x < 2 \text{ or } x > 3$**
>
>
> ### Question 11-7
> Use differentiation from first principles to find the derivative of $f(x) = 5 x^{2} - 2 x$. Give $f'(x)$. [4]
>
> > [!mine]- Worked answer
> > $f'(x) = \lim_{h \to 0} \dfrac{f(x + h) - f(x)}{h}$
> > $f(x + h) - f(x) = 5 h^{2} + 10 h x - 2 h$
> > Divide by $h$: $5 h + 10 x - 2$
> > Let $h \to 0$: $f'(x) = 10 x - 2$
> > **Answer: $10 x - 2$**
>
>
> ### Question 11-8
> Squares of side $x$ cm are cut from the corners of a $30$ cm square sheet, which is folded into an open box. Find the maximum volume. [5]
>
> > [!mine]- Worked answer
> > $V = x(30 - 2x)^2$
> > $\dfrac{dV}{dx} = (30 - 2x)(30 - 6x) = 0$, so $x = 5$
> > $V = 2000$ cm³
> > **Answer: $2000$**
>
>
> ### Question 11-9
> Find $\dfrac{dy}{dx}$ when $y = - 3 x^{\frac{3}{2}} - 3 \sqrt{x} + \frac{3}{x}$. [2]
>
> > [!mine]- Worked answer
> > Multiply by the power, then reduce the power by one: $\dfrac{d}{dx}x^n = nx^{n-1}$.
> > $\dfrac{dy}{dx} = - \frac{9 \sqrt{x}}{2} - \frac{3}{x^{2}} - \frac{3}{2 \sqrt{x}}$
> > **Answer: $- \frac{9 \sqrt{x}}{2} - \frac{3}{x^{2}} - \frac{3}{2 \sqrt{x}}$**
>
>
> ### Question 11-10
> Find the gradient of $y = - x^{3} - 4 x^{2} + 3 x + 9$ at the point where $x = 3$. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = - 3 x^{2} - 8 x + 3$
> > At $x = 3$: $-48$
> > **Answer: $-48$**
>
>
> ### Question 11-11
> Find the equation of the normal to $y = x^{2} - x - 8$ at the point where $x = 1$. [4]
>
> > [!mine]- Worked answer
> > Point $(1, -8)$
> > $\dfrac{dy}{dx} = 2 x - 1 = 1$ at $x = 1$
> > Normal gradient $= -\dfrac{1}{1} = -1$
> > $y - -8 = -1(x - 1)$, so $y = - x - 7$
> > **Answer: $y = - x - 7$**
>
>
> ### Question 11-12
> Find the coordinates of the stationary points on $y = - x^{3} - \frac{9 x^{2}}{2} - 6 x - 5$. [4]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = - 3 x^{2} - 9 x - 6 = 0$
> > $x = -2$ or $x = -1$
> > $y = -3$ and $y = - \frac{5}{2}$
> > **Answer: $(-2, -3) \text{ and } (-1, - \frac{5}{2})$**
>
>
> ### Question 11-13
> The curve $y = x^{3} - \frac{15 x^{2}}{2} + 12 x$ has a stationary point at $x = 4$. Is it a maximum or a minimum? [3]
>
> > [!mine]- Worked answer
> > $\dfrac{d^2y}{dx^2} = 6 x - 15$
> > At $x = 4$: $9$, positive
> > So it is a minimum.
> > **Answer: $\text{minimum}$**
>
>
> ### Question 11-14
> Find the set of values of $x$ for which $f(x) = x^{3} + \frac{3 x^{2}}{2} - 6 x$ is decreasing. [3]
>
> > [!mine]- Worked answer
> > $f'(x) = 3 x^{2} + 3 x - 6 = 3(x^{2} + x - 2)$
> > Decreasing: $f'(x) < 0$
> > $-2 < x < 1$
> > **Answer: $-2 < x < 1$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
