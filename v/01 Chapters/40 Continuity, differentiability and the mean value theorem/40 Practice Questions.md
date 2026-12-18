---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 40
page: "questions"
tags: ["oc/ch40", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] **Questions** [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Practice Questions|◀ 39]] [[41 Practice Questions|41 ▶]]

# 40 · Practice Questions

> [!lede]
> 21 questions for chapter 40

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 40})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 40-1
> Use the MVT to show that $|\sin x - \sin y| \le |x - y|$ for all real $x$, $y$. [3]
>
> > [!mine]- Mark scheme
> > - by MVT $\sin x - \sin y = \cos c\,(x - y)$ for some $c$ ✓
> > - $|\cos c| \le 1$ ✓
> > - so $|\sin x - \sin y| \le |x - y|$ ✓
>
>
> ### Question 40-2
> Why does differentiability imply continuity? [2]
>
> > [!mine]- Model answer
> > $f(a + h) - f(a) = h\cdot\frac{f(a + h) - f(a)}{h} \to 0\cdot f'(a) = 0$, so $f(a + h) \to f(a)$.
>
>
> ### Question 40-3
> Why does $f' > 0$ on an interval mean $f$ is increasing? [2]
>
> > [!mine]- Model answer
> > For $x < y$ the MVT gives $f(y) - f(x) = f'(c)(y - x) > 0$.
>
>
> ### Question 40-4
> True or false? Every continuous function is differentiable. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $|x|$ at 0.
>
>
> ### Question 40-5
> True or false? A continuous function on $(0, 1)$ must attain a maximum. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\frac1x$ on $(0, 1)$, or $x$ itself, which never reaches 1.
>
>
> ### Question 40-6
> True or false? The IVT guarantees a root of $x^3 - x - 1$ in $[1, 2]$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Continuous with a sign change.
>
>
> ### Question 40-7
> True or false? L'Hôpital applies to $\lim_{x\to0}\frac{\cos x}{x}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The form is $\frac10$, not $\frac00$.
>
>
> ### Question 40-8
> Find $\displaystyle\lim_{x\to 0} \frac{x - \sin{\left(x \right)}}{x^{3}}$. [3]
>
> > [!mine]- Worked answer
> > $\tfrac00$ form: differentiate top and bottom (repeat if needed).
> > $= \frac{1}{6}$
> > **Answer: $\frac{1}{6}$**
>
>
> ### Question 40-9
> Find the value $c \in (0, 2)$ given by the mean value theorem for $f(x) = x^{3}$ on $[0, 2]$. [3]
>
> > [!mine]- Worked answer
> > $f'(c) = \dfrac{f(2) - f(0)}{2 - 0} = 4$
> > $c = \frac{2 \sqrt{3}}{3}$
> > **Answer: $\frac{2 \sqrt{3}}{3}$**
>
>
> ### Question 40-10
> $f(x) = x^{2} + 1$ for $x < -2$ and $f(x) = - 3 x + k$ for $x \ge -2$. Find $k$ so that $f$ is continuous. [2]
>
> > [!mine]- Worked answer
> > Left limit at $-2$: $5$
> > Right value: $6 + k$
> > $k = -1$
> > **Answer: $-1$**
>
>
> ### Question 40-11
> Find the degree-2 Taylor polynomial of $f(x) = \ln{\left(x \right)}$ about $x = 2$. [3]
>
> > [!mine]- Worked answer
> > $T_2 = f(a) + f'(a)(x - a) + \tfrac12 f''(a)(x - a)^2$
> > $= \frac{x}{2} - \frac{\left(x - 2\right)^{2}}{8} - 1 + \ln{\left(2 \right)}$
> > **Answer: $\frac{x}{2} - \frac{\left(x - 2\right)^{2}}{8} - 1 + \ln{\left(2 \right)}$**
>
>
> ### Question 40-12
> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(2)$ for $f(x) = x^{3}$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{f(2 + h) - f(2)}{h} = \frac{\left(h + 2\right)^{3} - 8}{h}$
> > Let $h \to 0$: $12$
> > **Answer: $12$**
>
>
> ### Question 40-13
> Find $\displaystyle\lim_{x\to 0} \frac{\ln{\left(2 x + 1 \right)}}{\sin{\left(4 x \right)}}$. [3]
>
> > [!mine]- Worked answer
> > $\tfrac00$ form: differentiate top and bottom (repeat if needed).
> > $= \frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 40-14
> Find the value $c \in (0, 2)$ given by the mean value theorem for $f(x) = x^{2}$ on $[0, 2]$. [3]
>
> > [!mine]- Worked answer
> > $f'(c) = \dfrac{f(2) - f(0)}{2 - 0} = 2$
> > $c = 1$
> > **Answer: $1$**
>
>
> ### Question 40-15
> $f(x) = x^{2} + 1$ for $x < 1$ and $f(x) = x + k$ for $x \ge 1$. Find $k$ so that $f$ is continuous. [2]
>
> > [!mine]- Worked answer
> > Left limit at $1$: $2$
> > Right value: $1 + k$
> > $k = 1$
> > **Answer: $1$**
>
>
> ### Question 40-16
> Find the degree-2 Taylor polynomial of $f(x) = \ln{\left(x \right)}$ about $x = 1$. [3]
>
> > [!mine]- Worked answer
> > $T_2 = f(a) + f'(a)(x - a) + \tfrac12 f''(a)(x - a)^2$
> > $= x - \frac{\left(x - 1\right)^{2}}{2} - 1$
> > **Answer: $x - \frac{\left(x - 1\right)^{2}}{2} - 1$**
>
>
> ### Question 40-17
> Use $f'(a) = \displaystyle\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ to find $f'(1)$ for $f(x) = \sqrt{x}$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{f(1 + h) - f(1)}{h} = \frac{\sqrt{h + 1} - 1}{h}$
> > Let $h \to 0$: $\frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 40-18
> Find $\displaystyle\lim_{x\to 0} \frac{- 2 x + \tan{\left(2 x \right)}}{x^{3}}$. [3]
>
> > [!mine]- Worked answer
> > $\tfrac00$ form: differentiate top and bottom (repeat if needed).
> > $= \frac{8}{3}$
> > **Answer: $\frac{8}{3}$**
>
>
> ### Question 40-19
> Find the value $c \in (0, 2)$ given by the mean value theorem for $f(x) = x^{2}$ on $[0, 2]$. [3]
>
> > [!mine]- Worked answer
> > $f'(c) = \dfrac{f(2) - f(0)}{2 - 0} = 2$
> > $c = 1$
> > **Answer: $1$**
>
>
> ### Question 40-20
> $f(x) = x^{2} - 5$ for $x < 2$ and $f(x) = - x + k$ for $x \ge 2$. Find $k$ so that $f$ is continuous. [2]
>
> > [!mine]- Worked answer
> > Left limit at $2$: $-1$
> > Right value: $-2 + k$
> > $k = 1$
> > **Answer: $1$**
>
>
> ### Question 40-21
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
