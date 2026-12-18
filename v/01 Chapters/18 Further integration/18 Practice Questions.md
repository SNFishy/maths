---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 18
page: "questions"
tags: ["oc/ch18", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> [[18 Source Notes|Source]] [[18 Simple Notes|Simple]] [[18 Derivations|Proofs]] [[18 Flashcards|Flashcards]] **Questions** [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Practice Questions|◀ 17]] [[19 Practice Questions|19 ▶]]

# 18 · Practice Questions

> [!lede]
> 21 questions for chapter 18

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 18})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 18-1
> Solve $\frac{dy}{dx} = xy$ given $y = 2$ when $x = 0$. [4]
>
> > [!mine]- Mark scheme
> > - $\int\frac1y dy = \int x\,dx$ ✓
> > - $\ln y = \frac{x^2}{2} + c$ ✓
> > - $c = \ln2$ ✓
> > - $y = 2e^{x^2/2}$ ✓
>
>
> ### Question 18-2
> Why choose $u = x$ and not $u = e^x$ for $\int xe^xdx$? [2]
>
> > [!mine]- Model answer
> > Differentiating $x$ gives 1, making the new integral $\int e^xdx$ simpler. Choosing $u = e^x$ would give $\int\frac{x^2}{2}e^xdx$, which is worse.
>
>
> ### Question 18-3
> Why is the integral of $\frac1x$ written $\ln|x|$? [2]
>
> > [!mine]- Model answer
> > For $x < 0$, $\frac{d}{dx}\ln(-x) = \frac{1}{x}$ too, so the modulus covers both signs.
>
>
> ### Question 18-4
> True or false? $\int\sin^2x\,dx = \frac{\sin^3x}{3} + c$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Use $\sin^2x = \frac12(1 - \cos2x)$.
>
>
> ### Question 18-5
> True or false? $\int\tan x\,dx = \ln|\sec x| + c$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\tan x = \frac{\sin x}{\cos x} = -\frac{(\cos x)'}{\cos x}$.
>
>
> ### Question 18-6
> True or false? In a definite substitution the limits must be changed. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Or substitute back before evaluating.
>
>
> ### Question 18-7
> True or false? Every rational function integrates to a log. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** E.g. $\frac{1}{(x - 1)^2}$ gives $-\frac{1}{x - 1}$.
>
>
> ### Question 18-8
> Find $\displaystyle\int \frac{1}{- x - 5}\,dx$. [2]
>
> > [!mine]- Worked answer
> > Reverse the chain rule: divide by the coefficient of $x$.
> > $= - \ln{\left(\left|{x + 5}\right| \right)} + c$
> > **Answer: $- \ln{\left(\left|{x + 5}\right| \right)} + c$**
>
>
> ### Question 18-9
> Find $\displaystyle\int \ln{\left(x \right)}\,dx$. [4]
>
> > [!mine]- Worked answer
> > By parts with $u = \ln x$ (because $\ln x$ differentiates to something simpler).
> > $= x \ln{\left(x \right)} - x + c$
> > **Answer: $x \ln{\left(x \right)} - x + c$**
>
>
> ### Question 18-10
> Use the substitution $u = x^2 + 4$ to evaluate $\displaystyle\int_0^{3} x(x^2 + 4)^{2}\,dx$. [5]
>
> > [!mine]- Worked answer
> > $du = 2x\,dx$
> > Limits: $u = 4$ to $u = 13$
> > $\tfrac12\displaystyle\int_{4}^{13} u^{2}\,du = \frac{711}{2}$
> > **Answer: $\frac{711}{2}$**
>
>
> ### Question 18-11
> Express $\dfrac{24}{x^{2} - 6 x + 5}$ in partial fractions. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{A}{x - 5} + \dfrac{B}{x - 1}$
> > Cover-up: $A = 6$, $B = -6$
> > $= - \frac{6}{x - 1} + \frac{6}{x - 5}$
> > **Answer: $- \frac{6}{x - 1} + \frac{6}{x - 5}$**
>
>
> ### Question 18-12
> Evaluate $\displaystyle\int_0^{2} \dfrac{- 7 x - 30}{x^{2} + 9 x + 18}\,dx$, giving an exact answer. [5]
>
> > [!mine]- Worked answer
> > Partial fractions: $- \frac{4}{x + 6} - \frac{3}{x + 3}$
> > Integrate to logarithms: $- 3 \ln{\left(x + 3 \right)} - 4 \ln{\left(x + 6 \right)}$
> > $= - 3 \ln{\left(\frac{5}{3} \right)} - 4 \ln{\left(\frac{4}{3} \right)}$
> > **Answer: $- 3 \ln{\left(\frac{5}{3} \right)} - 4 \ln{\left(\frac{4}{3} \right)}$**
>
>
> ### Question 18-13
> Find the exact value of $\displaystyle\int_0^{\pi} \cos^2 2x\,dx$. [4]
>
> > [!mine]- Worked answer
> > $cos^2 A = \tfrac12(1 + \cos 2A)$
> > $= \frac{\pi}{2}$
> > **Answer: $\frac{\pi}{2}$**
>
>
> ### Question 18-14
> Solve $\dfrac{dy}{dx} = -1y$ given that $y = 8$ when $x = 0$. [4]
>
> > [!mine]- Worked answer
> > $\displaystyle\int \dfrac{1}{y}\,dy = \int -1\,dx$
> > $\ln y = -1x + c$
> > $y = 8 e^{- x}$
> > **Answer: $y = 8 e^{- x}$**
>
>
> ### Question 18-15
> Find $\displaystyle\int \sin{\left(x \right)}\,dx$. [2]
>
> > [!mine]- Worked answer
> > Reverse the chain rule: divide by the coefficient of $x$.
> > $= - \cos{\left(x \right)} + c$
> > **Answer: $- \cos{\left(x \right)} + c$**
>
>
> ### Question 18-16
> Find $\displaystyle\int 3 x \cos{\left(2 x \right)}\,dx$. [4]
>
> > [!mine]- Worked answer
> > $\int u\,dv = uv - \int v\,du$
> > $u = 3 x$, $\dfrac{dv}{dx} = \cos{\left(2 x \right)}$
> > $= \frac{3 x \sin{\left(2 x \right)}}{2} + \frac{3 \cos{\left(2 x \right)}}{4} + c$
> > **Answer: $\frac{3 x \sin{\left(2 x \right)}}{2} + \frac{3 \cos{\left(2 x \right)}}{4} + c$**
>
>
> ### Question 18-17
> Use the substitution $u = x^2 + 1$ to evaluate $\displaystyle\int_0^{3} x(x^2 + 1)^{3}\,dx$. [5]
>
> > [!mine]- Worked answer
> > $du = 2x\,dx$
> > Limits: $u = 1$ to $u = 10$
> > $\tfrac12\displaystyle\int_{1}^{10} u^{3}\,du = \frac{9999}{8}$
> > **Answer: $\frac{9999}{8}$**
>
>
> ### Question 18-18
> Express $\dfrac{28 - 8 x}{x^{2} - 8 x + 15}$ in partial fractions. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{A}{x - 5} + \dfrac{B}{x - 3}$
> > Cover-up: $A = -6$, $B = -2$
> > $= - \frac{2}{x - 3} - \frac{6}{x - 5}$
> > **Answer: $- \frac{2}{x - 3} - \frac{6}{x - 5}$**
>
>
> ### Question 18-19
> Evaluate $\displaystyle\int_0^{3} \dfrac{x - 1}{x^{2} + 3 x + 2}\,dx$, giving an exact answer. [5]
>
> > [!mine]- Worked answer
> > Partial fractions: $\frac{3}{x + 2} - \frac{2}{x + 1}$
> > Integrate to logarithms: $- 2 \ln{\left(x + 1 \right)} + 3 \ln{\left(x + 2 \right)}$
> > $= - 2 \ln{\left(4 \right)} + 3 \ln{\left(\frac{5}{2} \right)}$
> > **Answer: $- 2 \ln{\left(4 \right)} + 3 \ln{\left(\frac{5}{2} \right)}$**
>
>
> ### Question 18-20
> Find the exact value of $\displaystyle\int_0^{\pi} \cos^2 2x\,dx$. [4]
>
> > [!mine]- Worked answer
> > $cos^2 A = \tfrac12(1 + \cos 2A)$
> > $= \frac{\pi}{2}$
> > **Answer: $\frac{\pi}{2}$**
>
>
> ### Question 18-21
> Solve $\dfrac{dy}{dx} = 1y$ given that $y = 8$ when $x = 0$. [4]
>
> > [!mine]- Worked answer
> > $\displaystyle\int \dfrac{1}{y}\,dy = \int 1\,dx$
> > $\ln y = 1x + c$
> > $y = 8 e^{x}$
> > **Answer: $y = 8 e^{x}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
