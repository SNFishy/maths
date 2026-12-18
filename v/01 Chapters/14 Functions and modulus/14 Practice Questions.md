---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 14
page: "questions"
tags: ["oc/ch14", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> [[14 Source Notes|Source]] [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] **Questions** [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Practice Questions|◀ 13]] [[15 Practice Questions|15 ▶]]

# 14 · Practice Questions

> [!lede]
> 21 questions for chapter 14

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 14})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 14-1
> $f(x) = \frac{2x + 1}{x - 3}$, $x \ne 3$. Find $f^{-1}(x)$. [3]
>
> > [!mine]- Mark scheme
> > - $y(x - 3) = 2x + 1$ ✓
> > - $x(y - 2) = 3y + 1$ ✓
> > - $f^{-1}(x) = \frac{3x + 1}{x - 2}$ ✓
>
>
> ### Question 14-2
> Why must a function be one-to-one to have an inverse? [2]
>
> > [!mine]- Model answer
> > If two inputs gave the same output, the inverse would have to send that output back to two values, which is not a function.
>
>
> ### Question 14-3
> Why do domain and range swap for an inverse? [2]
>
> > [!mine]- Model answer
> > The inverse takes the outputs of $f$ as its inputs and returns the inputs of $f$ as its outputs.
>
>
> ### Question 14-4
> True or false? $fg$ and $gf$ are always equal. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Order matters in general.
>
>
> ### Question 14-5
> True or false? $\sqrt{x^2} = |x|$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The square root is non-negative.
>
>
> ### Question 14-6
> True or false? The range of $f^{-1}$ is the domain of $f$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They swap.
>
>
> ### Question 14-7
> True or false? $|a + b| = |a| + |b|$ for all $a, b$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $|1 + (-1)| = 0 \ne 2$.
>
>
> ### Question 14-8
> $f(x) = - 5 x - 4$ and $g(x) = 2 x^{2} - 1$. Find $fg(x)$. [2]
>
> > [!mine]- Worked answer
> > $fg(x) = f(g(x))$: apply $g$ first.
> > $= 1 - 10 x^{2}$
> > **Answer: $1 - 10 x^{2}$**
>
>
> ### Question 14-9
> $f(x) = - 2 x - 5$ and $g(x) = x^{2} + 2$. Find $fg(-3)$. [2]
>
> > [!mine]- Worked answer
> > $g(-3) = 11$
> > $f(11) = -27$
> > **Answer: $-27$**
>
>
> ### Question 14-10
> Find $f^{-1}(x)$ for $f(x) = \ln{\left(x + 1 \right)}$. [3]
>
> > [!mine]- Worked answer
> > Write $y = \ln{\left(x + 1 \right)}$ and make $x$ the subject.
> > $x = e^{y} - 1$
> > $f^{-1}(x) = e^{x} - 1$
> > **Answer: $e^{x} - 1$**
>
>
> ### Question 14-11
> Solve $|2 x + 4| = 7$. [2]
>
> > [!mine]- Worked answer
> > $2 x + 4 = 7$ or $2 x + 4 = -7$
> > $x = - \frac{11}{2}, \frac{3}{2}$
> > **Answer: $x = - \frac{11}{2}, x = \frac{3}{2}$**
>
>
> ### Question 14-12
> Solve $|x - 3| < 7$. [3]
>
> > [!mine]- Worked answer
> > $-7 < x - 3 < 7$
> > $-4 < x < 10$
> > **Answer: $-4 < x < 10$**
>
>
> ### Question 14-13
> $f(x) = 2 x^{2} + 20 x + 55$ for $x \in \mathbb{R}$. Find the least value of $f(x)$, which gives the range $f(x) \ge$ this value. [2]
>
> > [!mine]- Worked answer
> > Complete the square: $f(x) = 2(x  + 5)^2  + 5$
> > Least value $5$ when $x = -5$
> > **Answer: $5$**
>
>
> ### Question 14-14
> $f(x) = 4 - 4 x$ and $g(x) = 2 x^{2} - 1$. Find $gf(x)$. [2]
>
> > [!mine]- Worked answer
> > $gf(x) = g(f(x))$: apply $f$ first.
> > $= 32 \left(x - 1\right)^{2} - 1$
> > **Answer: $32 \left(x - 1\right)^{2} - 1$**
>
>
> ### Question 14-15
> $f(x) = 2 x - 6$ and $g(x) = x^{2}$. Find $fg(-4)$. [2]
>
> > [!mine]- Worked answer
> > $g(-4) = 16$
> > $f(16) = 26$
> > **Answer: $26$**
>
>
> ### Question 14-16
> Find $f^{-1}(x)$ for $f(x) = \frac{x - 4}{x - 3}$. [3]
>
> > [!mine]- Worked answer
> > Write $y = \frac{x - 4}{x - 3}$ and make $x$ the subject.
> > $x = \frac{3 y - 4}{y - 1}$
> > $f^{-1}(x) = \frac{3 x - 4}{x - 1}$
> > **Answer: $\frac{3 x - 4}{x - 1}$**
>
>
> ### Question 14-17
> Solve $|4 - x| = 3$. [2]
>
> > [!mine]- Worked answer
> > $4 - x = 3$ or $4 - x = -3$
> > $x = 1, 7$
> > **Answer: $x = 1, x = 7$**
>
>
> ### Question 14-18
> Solve $|x + 2| < 1$. [3]
>
> > [!mine]- Worked answer
> > $-1 < x + 2 < 1$
> > $-3 < x < -1$
> > **Answer: $-3 < x < -1$**
>
>
> ### Question 14-19
> $f(x) = 2 x^{2} + 20 x + 59$ for $x \in \mathbb{R}$. Find the least value of $f(x)$, which gives the range $f(x) \ge$ this value. [2]
>
> > [!mine]- Worked answer
> > Complete the square: $f(x) = 2(x  + 5)^2  + 9$
> > Least value $9$ when $x = -5$
> > **Answer: $9$**
>
>
> ### Question 14-20
> $f(x) = - 4 x$ and $g(x) = \sqrt{x + 4}$. Find $gf(x)$. [2]
>
> > [!mine]- Worked answer
> > $gf(x) = g(f(x))$: apply $f$ first.
> > $= 2 \sqrt{1 - x}$
> > **Answer: $2 \sqrt{1 - x}$**
>
>
> ### Question 14-21
> $f(x) = 4 x - 4$ and $g(x) = x^{2} - 4$. Find $fg(4)$. [2]
>
> > [!mine]- Worked answer
> > $g(4) = 12$
> > $f(12) = 44$
> > **Answer: $44$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
