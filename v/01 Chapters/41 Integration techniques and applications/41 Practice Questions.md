---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 41
page: "questions"
tags: ["oc/ch41", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> [[41 Source Notes|Source]] [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] **Questions** [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Practice Questions|◀ 40]] [[42 Practice Questions|42 ▶]]

# 41 · Practice Questions

> [!lede]
> 21 questions for chapter 41

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 41})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 41-1
> Find $\frac{d}{dx}\int_0^{x^2}\cos t\,dt$. [2]
>
> > [!mine]- Mark scheme
> > - FTC with chain rule ✓
> > - $2x\cos(x^2)$ ✓
>
>
> ### Question 41-2
> Why does $\frac{d}{dx}\int_a^xf = f(x)$? [2]
>
> > [!mine]- Model answer
> > Increasing $x$ by $h$ adds a thin strip of area about $f(x)h$, so the rate of change of area is $f(x)$.
>
>
> ### Question 41-3
> Why is Simpson's rule more accurate than the trapezium rule? [3]
>
> > [!mine]- Model answer
> > It fits parabolas instead of straight lines, so it is exact for cubics and its error shrinks like $h^4$ rather than $h^2$.
>
>
> ### Question 41-4
> True or false? Every continuous function on $[a, b]$ is Riemann integrable. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A standard theorem.
>
>
> ### Question 41-5
> True or false? $\int_{-1}^1\frac{dx}{x^2} = -2$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The integrand is unbounded at 0; the integral diverges.
>
>
> ### Question 41-6
> True or false? Simpson's rule is exact for cubic polynomials. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The fourth derivative is zero.
>
>
> ### Question 41-7
> True or false? $\int_0^\infty e^{-x}dx = 1$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\lim(1 - e^{-t}) = 1$.
>
>
> ### Question 41-8
> Use $x = 5\sin\theta$ to evaluate $\displaystyle\int_0^{5} \sqrt{25 - x^2}\,dx$. [4]
>
> > [!mine]- Worked answer
> > $dx = 5\cos\theta\,d\theta$
> > $25\displaystyle\int_0^{\pi/2}\cos^2\theta\,d\theta$
> > $= \frac{25 \pi}{4}$
> > **Answer: $\frac{25 \pi}{4}$**
>
>
> ### Question 41-9
> Find the arc length of $y = \frac{2 x^{\frac{3}{2}}}{3}$ from $x = 0$ to $x = 1$. [4]
>
> > [!mine]- Worked answer
> > $s = \displaystyle\int \sqrt{1 + (y')^2}\,dx$
> > $= - \frac{2}{3} + \frac{4 \sqrt{2}}{3}$
> > **Answer: $- \frac{2}{3} + \frac{4 \sqrt{2}}{3}$**
>
>
> ### Question 41-10
> Use Simpson's rule with $4$ strips to estimate $\displaystyle\int_0^{1} \sin{\left(x^{2} \right)}\,dx$, to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $h = 0.25$
> > $\dfrac h3[y_0 + 4(y_1 + y_3 + \cdots) + 2(y_2 + \cdots) + y_n]$
> > $\approx 0.3099$
> > **Answer: $0.3099$**
>
>
> ### Question 41-11
> Express $\dfrac{- 8 x^{2} + 7 x - 7}{(x - 1)(x^2 + 1)}$ in partial fractions. [4]
>
> > [!mine]- Worked answer
> > $\dfrac{A}{x-1} + \dfrac{Bx + C}{x^2 + 1}$
> > $A = -4$, $B = -4$, $C = 3$
> > **Answer: $\frac{3 - 4 x}{x^{2} + 1} - \frac{4}{x - 1}$**
>
>
> ### Question 41-12
> Evaluate $\displaystyle\int_{0}^{1} x e^{x}\,dx$. [4]
>
> > [!mine]- Worked answer
> > Integrate by parts (twice if needed).
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 41-13
> Does $\displaystyle\int_1^\infty \frac{dx}{x^{\frac{3}{2}}}$ converge? If so give its value; otherwise type diverges. [2]
>
> > [!mine]- Worked answer
> > $p = \frac{3}{2} > 1$
> > $= \dfrac{1}{p - 1} = 2$
> > **Answer: $2$**
>
>
> ### Question 41-14
> Use $x = 5\tan\theta$ to evaluate $\displaystyle\int_0^{5} \frac{dx}{(x^2 + 25)^{3/2}}$. [4]
>
> > [!mine]- Worked answer
> > $dx = a\sec^2\theta\,d\theta$
> > Integrand becomes $\frac{1}{a^2}\cos\theta$
> > $= \frac{\sqrt{2}}{50}$
> > **Answer: $\frac{\sqrt{2}}{50}$**
>
>
> ### Question 41-15
> Find the arc length of $y = \cosh{\left(x \right)}$ from $x = 0$ to $x = 1$. [4]
>
> > [!mine]- Worked answer
> > $s = \displaystyle\int \sqrt{1 + (y')^2}\,dx$
> > $= \sinh{\left(1 \right)}$
> > **Answer: $\sinh{\left(1 \right)}$**
>
>
> ### Question 41-16
> Use Simpson's rule with $2$ strips to estimate $\displaystyle\int_0^{1} e^{- x^{2}}\,dx$, to 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $h = 0.5$
> > $\dfrac h3[y_0 + 4(y_1 + y_3 + \cdots) + 2(y_2 + \cdots) + y_n]$
> > $\approx 0.7472$
> > **Answer: $0.7472$**
>
>
> ### Question 41-17
> Express $\dfrac{3 x^{2} + 2 x + 1}{(x - 1)(x^2 + 1)}$ in partial fractions. [4]
>
> > [!mine]- Worked answer
> > $\dfrac{A}{x-1} + \dfrac{Bx + C}{x^2 + 1}$
> > $A = 3$, $B = 0$, $C = 2$
> > **Answer: $\frac{2}{x^{2} + 1} + \frac{3}{x - 1}$**
>
>
> ### Question 41-18
> Evaluate $\displaystyle\int_{0}^{1} x e^{x}\,dx$. [4]
>
> > [!mine]- Worked answer
> > Integrate by parts (twice if needed).
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 41-19
> Does $\displaystyle\int_1^\infty \frac{dx}{x^{3}}$ converge? If so give its value; otherwise type diverges. [2]
>
> > [!mine]- Worked answer
> > $p = 3 > 1$
> > $= \dfrac{1}{p - 1} = \frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 41-20
> Use $x = 4\tan\theta$ to evaluate $\displaystyle\int_0^{4} \frac{dx}{(x^2 + 16)^{3/2}}$. [4]
>
> > [!mine]- Worked answer
> > $dx = a\sec^2\theta\,d\theta$
> > Integrand becomes $\frac{1}{a^2}\cos\theta$
> > $= \frac{\sqrt{2}}{32}$
> > **Answer: $\frac{\sqrt{2}}{32}$**
>
>
> ### Question 41-21
> Find the arc length of $y = 4 x$ from $x = 0$ to $x = 2$. [4]
>
> > [!mine]- Worked answer
> > $s = \displaystyle\int \sqrt{1 + (y')^2}\,dx$
> > $= 2 \sqrt{17}$
> > **Answer: $2 \sqrt{17}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
