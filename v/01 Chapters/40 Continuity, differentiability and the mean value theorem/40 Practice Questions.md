---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 40
page: "questions"
tags: ["oc/ch40", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] **Questions** [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Practice Questions|◀ 39]] [[41 Practice Questions|41 ▶]]

# 40 · Practice Questions

> [!lede]
> 14 questions for chapter 40

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 40})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 40-1
> Find $\displaystyle\lim_{x\to 0} \frac{x - \sin{\left(x \right)}}{x^{3}}$. [3]
>
> > [!mine]- Worked answer
> > $\tfrac00$ form: differentiate top and bottom (repeat if needed).
> > $= \frac{1}{6}$
> > **Answer: $\frac{1}{6}$**
>
>
> ### Question 40-2
> Find the value $c \in (0, 2)$ given by the mean value theorem for $f(x) = x^{3}$ on $[0, 2]$. [3]
>
> > [!mine]- Worked answer
> > $f'(c) = \dfrac{f(2) - f(0)}{2 - 0} = 4$
> > $c = \frac{2 \sqrt{3}}{3}$
> > **Answer: $\frac{2 \sqrt{3}}{3}$**
>
>
> ### Question 40-3
> $f(x) = x^{2} + 1$ for $x < -2$ and $f(x) = - 3 x + k$ for $x \ge -2$. Find $k$ so that $f$ is continuous. [2]
>
> > [!mine]- Worked answer
> > Left limit at $-2$: $5$
> > Right value: $6 + k$
> > $k = -1$
> > **Answer: $-1$**
>
>
> ### Question 40-4
> Find the degree-2 Taylor polynomial of $f(x) = \ln{\left(x \right)}$ about $x = 2$. [3]
>
> > [!mine]- Worked answer
> > $T_2 = f(a) + f'(a)(x - a) + \tfrac12 f''(a)(x - a)^2$
> > $= \frac{x}{2} - \frac{\left(x - 2\right)^{2}}{8} - 1 + \ln{\left(2 \right)}$
> > **Answer: $\frac{x}{2} - \frac{\left(x - 2\right)^{2}}{8} - 1 + \ln{\left(2 \right)}$**
>
>
> ### Question 40-5
> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(2)$ for $f(x) = x^{3}$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{f(2 + h) - f(2)}{h} = \frac{\left(h + 2\right)^{3} - 8}{h}$
> > Let $h \to 0$: $12$
> > **Answer: $12$**
>
>
> ### Question 40-6
> Find $\displaystyle\lim_{x\to 0} \frac{\ln{\left(2 x + 1 \right)}}{\sin{\left(4 x \right)}}$. [3]
>
> > [!mine]- Worked answer
> > $\tfrac00$ form: differentiate top and bottom (repeat if needed).
> > $= \frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 40-7
> Find the value $c \in (0, 2)$ given by the mean value theorem for $f(x) = x^{2}$ on $[0, 2]$. [3]
>
> > [!mine]- Worked answer
> > $f'(c) = \dfrac{f(2) - f(0)}{2 - 0} = 2$
> > $c = 1$
> > **Answer: $1$**
>
>
> ### Question 40-8
> $f(x) = x^{2} + 1$ for $x < 1$ and $f(x) = x + k$ for $x \ge 1$. Find $k$ so that $f$ is continuous. [2]
>
> > [!mine]- Worked answer
> > Left limit at $1$: $2$
> > Right value: $1 + k$
> > $k = 1$
> > **Answer: $1$**
>
>
> ### Question 40-9
> Find the degree-2 Taylor polynomial of $f(x) = \ln{\left(x \right)}$ about $x = 1$. [3]
>
> > [!mine]- Worked answer
> > $T_2 = f(a) + f'(a)(x - a) + \tfrac12 f''(a)(x - a)^2$
> > $= x - \frac{\left(x - 1\right)^{2}}{2} - 1$
> > **Answer: $x - \frac{\left(x - 1\right)^{2}}{2} - 1$**
>
>
> ### Question 40-10
> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(1)$ for $f(x) = \sqrt{x}$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{f(1 + h) - f(1)}{h} = \frac{\sqrt{h + 1} - 1}{h}$
> > Let $h \to 0$: $\frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 40-11
> Find $\displaystyle\lim_{x\to 0} \frac{- 2 x + \tan{\left(2 x \right)}}{x^{3}}$. [3]
>
> > [!mine]- Worked answer
> > $\tfrac00$ form: differentiate top and bottom (repeat if needed).
> > $= \frac{8}{3}$
> > **Answer: $\frac{8}{3}$**
>
>
> ### Question 40-12
> Find the value $c \in (0, 2)$ given by the mean value theorem for $f(x) = x^{2}$ on $[0, 2]$. [3]
>
> > [!mine]- Worked answer
> > $f'(c) = \dfrac{f(2) - f(0)}{2 - 0} = 2$
> > $c = 1$
> > **Answer: $1$**
>
>
> ### Question 40-13
> $f(x) = x^{2} - 5$ for $x < 2$ and $f(x) = - x + k$ for $x \ge 2$. Find $k$ so that $f$ is continuous. [2]
>
> > [!mine]- Worked answer
> > Left limit at $2$: $-1$
> > Right value: $-2 + k$
> > $k = 1$
> > **Answer: $1$**
>
>
> ### Question 40-14
> Find the degree-2 Taylor polynomial of $f(x) = \frac{1}{x}$ about $x = 4$. [3]
>
> > [!mine]- Worked answer
> > $T_2 = f(a) + f'(a)(x - a) + \tfrac12 f''(a)(x - a)^2$
> > $= - \frac{x}{16} + \frac{\left(x - 4\right)^{2}}{64} + \frac{1}{2}$
> > **Answer: $- \frac{x}{16} + \frac{\left(x - 4\right)^{2}}{64} + \frac{1}{2}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
