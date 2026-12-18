---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 6
page: "questions"
tags: ["oc/ch06", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] **Questions** [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Practice Questions|◀ 5]] [[07 Practice Questions|7 ▶]]

# 6 · Practice Questions

> [!lede]
> 19 questions for chapter 6

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 6})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 6-1
> The curve $y = x^2$ is translated to give $y = x^2 - 6x + 11$. Describe the translation. [3]
>
> > [!mine]- Mark scheme
> > - $x^2 - 6x + 11 = (x - 3)^2 + 2$ ✓
> > - It is $f(x - 3) + 2$ ✓
> > - Translation by $\begin{pmatrix}3\\2\end{pmatrix}$ ✓
>
>
> ### Question 6-2
> Why does $f(x + a)$ move the graph left? [3]
>
> > [!mine]- Model answer
> > The new function takes at $x$ the value $f$ had at $x + a$. So each feature appears $a$ units earlier, i.e. to the left.
>
>
> ### Question 6-3
> Why can sketching two graphs tell you how many solutions an equation has? [3]
>
> > [!mine]- Model answer
> > Each solution of $f(x) = g(x)$ is an $x$ where the curves have the same height, which is an intersection. Counting crossings counts solutions.
>
>
> ### Question 6-4
> True or false? $y = -f(x)$ reflects the graph in the $y$-axis. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It reflects in the $x$-axis.
>
>
> ### Question 6-5
> True or false? $y = \frac1x$ has asymptotes $x = 0$ and $y = 0$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It never meets either axis.
>
>
> ### Question 6-6
> True or false? $y = 3f(x)$ triples every $y$-coordinate. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Vertical stretch, factor 3.
>
>
> ### Question 6-7
> True or false? $y = f(x) + 2$ moves the graph right by 2. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It moves up by 2.
>
>
> ### Question 6-8
> The curve $y = f(x)$ has a maximum at $(-2, -4)$. Write down the coordinates of the maximum point on $y = f(x  + 2)$. [2]
>
> > [!mine]- Worked answer
> > $f(x+a)$ is a translation by $-2$ in the $x$-direction.
> > $(-4, -4)$
> > **Answer: $(-4, -4)$**
>
>
> ### Question 6-9
> Write down the equations of the asymptotes of $y = \dfrac{-4}{x - 4}  + 4$. Type them as a point (x-asymptote, y-asymptote). [2]
>
> > [!mine]- Worked answer
> > The denominator is zero at $x = 4$: vertical asymptote.
> > As $x \to \pm\infty$, $y \to 4$: horizontal asymptote.
> > **Answer: $x = 4,\ y = 4$**
>
>
> ### Question 6-10
> $y \propto x$, and $y = 46$ when $x = 3$. Find $y$ when $x = 8$. [3]
>
> > [!mine]- Worked answer
> > $y = kx^{1}$
> > $k = \frac{46}{3}$
> > $y = \frac{46}{3} \times 8^{1} = \frac{368}{3}$
> > **Answer: $\frac{368}{3}$**
>
>
> ### Question 6-11
> The curve $y = \left(x - 1\right) \left(x + 1\right) \left(x + 3\right)$ crosses the $y$-axis at $(0, c)$. Find $c$. [1]
>
> > [!mine]- Worked answer
> > Put $x = 0$.
> > $c = -3$
> > **Answer: $-3$**
>
>
> ### Question 6-12
> The curve $y = f(x)$ has a maximum at $(0, -1)$. Write down the coordinates of the maximum point on $y = f(3x)$. [2]
>
> > [!mine]- Worked answer
> > $f(ax)$ is a stretch, scale factor $\frac{1}{3}$, parallel to the $x$-axis.
> > $(0, -1)$
> > **Answer: $(0, -1)$**
>
>
> ### Question 6-13
> Write down the equations of the asymptotes of $y = \dfrac{1}{x - 4}  + 5$. Type them as a point (x-asymptote, y-asymptote). [2]
>
> > [!mine]- Worked answer
> > The denominator is zero at $x = 4$: vertical asymptote.
> > As $x \to \pm\infty$, $y \to 5$: horizontal asymptote.
> > **Answer: $x = 4,\ y = 5$**
>
>
> ### Question 6-14
> $y \propto \frac{1}{x^2}$, and $y = 23$ when $x = 9$. Find $y$ when $x = 6$. [3]
>
> > [!mine]- Worked answer
> > $y = kx^{-2}$
> > $k = 1863$
> > $y = 1863 \times 6^{-2} = \frac{207}{4}$
> > **Answer: $\frac{207}{4}$**
>
>
> ### Question 6-15
> The curve $y = \left(- x - 5\right) \left(x - 5\right) \left(x - 2\right)$ crosses the $y$-axis at $(0, c)$. Find $c$. [1]
>
> > [!mine]- Worked answer
> > Put $x = 0$.
> > $c = -50$
> > **Answer: $-50$**
>
>
> ### Question 6-16
> The curve $y = f(x)$ has a maximum at $(-2, 0)$. Write down the coordinates of the maximum point on $y = f(2x)$. [2]
>
> > [!mine]- Worked answer
> > $f(ax)$ is a stretch, scale factor $\frac{1}{2}$, parallel to the $x$-axis.
> > $(-1, 0)$
> > **Answer: $(-1, 0)$**
>
>
> ### Question 6-17
> Write down the equations of the asymptotes of $y = \dfrac{4}{x - 2}  - 2$. Type them as a point (x-asymptote, y-asymptote). [2]
>
> > [!mine]- Worked answer
> > The denominator is zero at $x = 2$: vertical asymptote.
> > As $x \to \pm\infty$, $y \to -2$: horizontal asymptote.
> > **Answer: $x = 2,\ y = -2$**
>
>
> ### Question 6-18
> $y \propto \frac{1}{x}$, and $y = 9$ when $x = 5$. Find $y$ when $x = 1$. [3]
>
> > [!mine]- Worked answer
> > $y = kx^{-1}$
> > $k = 45$
> > $y = 45 \times 1^{-1} = 45$
> > **Answer: $45$**
>
>
> ### Question 6-19
> The curve $y = x \left(x - 1\right) \left(2 x + 6\right)$ crosses the $y$-axis at $(0, c)$. Find $c$. [1]
>
> > [!mine]- Worked answer
> > Put $x = 0$.
> > $c = 0$
> > **Answer: $0$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
