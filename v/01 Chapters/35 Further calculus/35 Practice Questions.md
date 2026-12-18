---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 35
page: "questions"
tags: ["oc/ch35", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 35"]]})
```

> [!tabs]
> [[35 Source Notes|Source]] [[35 Simple Notes|Simple]] [[35 Derivations|Proofs]] [[35 Flashcards|Flashcards]] **Questions** [[35 Exam Paper|Paper]] [[35 Definitions|Defs]] [[35 Equations|Eqns]] [[34 Practice Questions|◀ 34]] [[36 Practice Questions|36 ▶]]

# 35 · Practice Questions

> [!lede]
> 19 questions for chapter 35

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 35})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 35-1
> Find $\int\frac{dx}{x^2 + 6x + 13}$. [3]
>
> > [!mine]- Mark scheme
> > - $(x + 3)^2 + 4$ ✓
> > - $\frac12\arctan$ form ✓
> > - $\frac12\arctan\frac{x + 3}{2} + c$ ✓
>
>
> ### Question 35-2
> Why do we complete the square before integrating $\frac{1}{x^2 + 4x + 13}$? [2]
>
> > [!mine]- Model answer
> > It becomes $\frac{1}{(x + 2)^2 + 9}$, which matches the $\frac{1}{a^2 + u^2}$ form with $u = x + 2$, $a = 3$.
>
>
> ### Question 35-3
> Why does the arc length formula have $\sqrt{1 + y'^2}$? [2]
>
> > [!mine]- Model answer
> > A small piece of curve is nearly straight, with horizontal step $dx$ and vertical step $y'dx$; by Pythagoras its length is $\sqrt{1 + y'^2}\,dx$.
>
>
> ### Question 35-4
> True or false? $\int\frac{dx}{1 + x^2} = \ln(1 + x^2) + c$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is $\arctan x + c$.
>
>
> ### Question 35-5
> True or false? The mean value of $\sin x$ over a full period is 0. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Positive and negative parts cancel.
>
>
> ### Question 35-6
> True or false? Arc length is always at least the straight-line distance. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A straight line is shortest.
>
>
> ### Question 35-7
> True or false? $\frac{d}{dx}\arcsin x = \frac{1}{\sqrt{1 + x^2}}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is $\frac{1}{\sqrt{1 - x^2}}$.
>
>
> ### Question 35-8
> The region under $y = e^{x}$ from $x = 0$ to $x = 2$ is rotated through $2\pi$ about the $x$-axis. Find the exact volume. [4]
>
> > [!mine]- Worked answer
> > $V = \pi\displaystyle\int y^2\,dx$
> > $= \pi\displaystyle\int_{0}^{2} e^{2 x}\,dx = - \frac{\pi \left(1 - e^{4}\right)}{2}$
> > **Answer: $- \frac{\pi \left(1 - e^{4}\right)}{2}$**
>
>
> ### Question 35-9
> Evaluate $\displaystyle\int_{0}^{\infty} \frac{1}{\left(x + 4\right)^{2}}\,dx$. [3]
>
> > [!mine]- Worked answer
> > Replace the problem limit by $t$ and let $t$ tend to it.
> > $= \frac{1}{4}$
> > **Answer: $\frac{1}{4}$**
>
>
> ### Question 35-10
> Find the mean value of $x^{2}$ over $[0, 3]$. [3]
>
> > [!mine]- Worked answer
> > Mean value $= \dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,dx$
> > $= 3$
> > **Answer: $3$**
>
>
> ### Question 35-11
> Find $\displaystyle\int \frac{1}{\sqrt{4 - x^{2}}}\,dx$. [2]
>
> > [!mine]- Worked answer
> > Standard integral (formula book).
> > $= \arcsin{\left(\frac{x}{2} \right)} + c$
> > **Answer: $\arcsin{\left(\frac{x}{2} \right)} + c$**
>
>
> ### Question 35-12
> The region under $y = - x^{2} + 2 x$ from $x = 0$ to $x = 2$ is rotated through $2\pi$ about the $x$-axis. Find the exact volume. [4]
>
> > [!mine]- Worked answer
> > $V = \pi\displaystyle\int y^2\,dx$
> > $= \pi\displaystyle\int_{0}^{2} x^{4} - 4 x^{3} + 4 x^{2}\,dx = \frac{16 \pi}{15}$
> > **Answer: $\frac{16 \pi}{15}$**
>
>
> ### Question 35-13
> Evaluate $\displaystyle\int_{0}^{\infty} e^{- 4 x}\,dx$. [3]
>
> > [!mine]- Worked answer
> > Replace the problem limit by $t$ and let $t$ tend to it.
> > $= \frac{1}{4}$
> > **Answer: $\frac{1}{4}$**
>
>
> ### Question 35-14
> Find the mean value of $e^{x}$ over $[0, 1]$. [3]
>
> > [!mine]- Worked answer
> > Mean value $= \dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,dx$
> > $= -1 + e$
> > **Answer: $-1 + e$**
>
>
> ### Question 35-15
> Find $\displaystyle\int \frac{1}{x^{2} + 16}\,dx$. [2]
>
> > [!mine]- Worked answer
> > Standard integral (formula book).
> > $= \frac{\arctan{\left(\frac{x}{4} \right)}}{4} + c$
> > **Answer: $\frac{\arctan{\left(\frac{x}{4} \right)}}{4} + c$**
>
>
> ### Question 35-16
> The region under $y = x^{3}$ from $x = 0$ to $x = 2$ is rotated through $2\pi$ about the $x$-axis. Find the exact volume. [4]
>
> > [!mine]- Worked answer
> > $V = \pi\displaystyle\int y^2\,dx$
> > $= \pi\displaystyle\int_{0}^{2} x^{6}\,dx = \frac{128 \pi}{7}$
> > **Answer: $\frac{128 \pi}{7}$**
>
>
> ### Question 35-17
> Evaluate $\displaystyle\int_{0}^{\infty} x e^{- x}\,dx$. [3]
>
> > [!mine]- Worked answer
> > Replace the problem limit by $t$ and let $t$ tend to it.
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 35-18
> Find the mean value of $x^{3} + 1$ over $[0, 2]$. [3]
>
> > [!mine]- Worked answer
> > Mean value $= \dfrac{1}{b - a}\displaystyle\int_a^b f(x)\,dx$
> > $= 3$
> > **Answer: $3$**
>
>
> ### Question 35-19
> Find $\displaystyle\int \frac{1}{\sqrt{4 - x^{2}}}\,dx$. [2]
>
> > [!mine]- Worked answer
> > Standard integral (formula book).
> > $= \arcsin{\left(\frac{x}{2} \right)} + c$
> > **Answer: $\arcsin{\left(\frac{x}{2} \right)} + c$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
