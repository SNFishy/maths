---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 56
page: "questions"
tags: ["oc/ch56", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> [[56 Source Notes|Source]] [[56 Simple Notes|Simple]] [[56 Derivations|Proofs]] [[56 Flashcards|Flashcards]] **Questions** [[56 Exam Paper|Paper]] [[56 Definitions|Defs]] [[56 Equations|Eqns]] [[55 Practice Questions|◀ 55]] [[57 Practice Questions|57 ▶]]

# 56 · Practice Questions

> [!lede]
> 18 questions for chapter 56

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 11 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 56})
```

> [!list]- Show all 18 questions as one long list (for searching or printing)
> ### Question 56-1
> Show that $T(x) = \frac{x}{2} + 1$ is a contraction on $\mathbb R$ and find its fixed point. [3]
>
> > [!mine]- Mark scheme
> > - $|T(x) - T(y)| = \frac12|x - y|$ ✓
> > - $k = \frac12 < 1$ and $\mathbb R$ complete ✓
> > - fixed point $x = \frac x2 + 1 \Rightarrow x = 2$ ✓
>
>
> ### Question 56-2
> Why is the limit of a uniformly convergent sequence of continuous functions continuous? [2]
>
> > [!mine]- Model answer
> > Choose $n$ with $\|f_n - f\|_\infty < \frac\varepsilon3$; then $|f(x) - f(y)| \le \frac\varepsilon3 + |f_n(x) - f_n(y)| + \frac\varepsilon3$, and continuity of $f_n$ handles the middle term.
>
>
> ### Question 56-3
> Why does a contraction on a complete space have a fixed point? [3]
>
> > [!mine]- Model answer
> > The iterates form a Cauchy sequence because distances shrink geometrically; completeness gives a limit, and continuity of $T$ makes it fixed.
>
>
> ### Question 56-4
> True or false? A set can be both open and closed. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\emptyset$ and $X$ always are.
>
>
> ### Question 56-5
> True or false? Every closed and bounded set in any metric space is compact. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** True in $\mathbb R^n$ but not, e.g., in an infinite discrete space.
>
>
> ### Question 56-6
> True or false? Continuous images of connected sets are connected. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This generalises the IVT.
>
>
> ### Question 56-7
> True or false? Pointwise limits of continuous functions are continuous. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $x^n$ on $[0, 1]$.
>
>
> ### Question 56-8
> Find $d_1(\mathbf p, \mathbf q)$ (the taxicab metric) for $\mathbf p = (1, -1)$ and $\mathbf q = (-1, 1)$. [2]
>
> > [!mine]- Worked answer
> > Coordinate differences: 2, 2
> > $d_1 = 4$
> > **Answer: $4$**
>
>
> ### Question 56-9
> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x$ and $g(x) = x^{2}$. [3]
>
> > [!mine]- Worked answer
> > $|f - g| = \left|{x^{2} - x}\right|$
> > Check endpoints and stationary points in $[0, 1]$
> > $\sup = \frac{1}{4}$
> > **Answer: $\frac{1}{4}$**
>
>
> ### Question 56-10
> $T(x) = \frac{x}{2} - 2$ is a contraction on $\mathbb R$. Find its unique fixed point. [2]
>
> > [!mine]- Worked answer
> > Lipschitz constant $\frac{1}{2} < 1$, so Banach's theorem applies
> > Solve $x = \frac{x}{2} - 2$
> > $x = -4$
> > **Answer: $-4$**
>
>
> ### Question 56-11
> The interior of $S = (1, 3) \cup \{5\}$ is an open interval $(p, q)$. Find $p + q$. [2]
>
> > [!mine]- Worked answer
> > $S^\circ = (1, 3)$
> > $p + q = 4$
> > **Answer: $4$**
>
>
> ### Question 56-12
> Find $d_1(\mathbf p, \mathbf q)$ (the taxicab metric) for $\mathbf p = (4, -1, 5)$ and $\mathbf q = (-5, 0, -2)$. [2]
>
> > [!mine]- Worked answer
> > Coordinate differences: 9, 1, 7
> > $d_1 = 17$
> > **Answer: $17$**
>
>
> ### Question 56-13
> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x^{2}$ and $g(x) = 2 x^{3}$. [3]
>
> > [!mine]- Worked answer
> > $|f - g| = \left|{2 x^{3} - x^{2}}\right|$
> > Check endpoints and stationary points in $[0, 1]$
> > $\sup = 1$
> > **Answer: $1$**
>
>
> ### Question 56-14
> $T(x) = \frac{x}{3} + 5$ is a contraction on $\mathbb R$. Find its unique fixed point. [2]
>
> > [!mine]- Worked answer
> > Lipschitz constant $\frac{1}{3} < 1$, so Banach's theorem applies
> > Solve $x = \frac{x}{3} + 5$
> > $x = \frac{15}{2}$
> > **Answer: $\frac{15}{2}$**
>
>
> ### Question 56-15
> The interior of $S = (-2, -1]$ is an open interval $(p, q)$. Find $p + q$. [2]
>
> > [!mine]- Worked answer
> > $S^\circ = (-2, -1)$
> > $p + q = -3$
> > **Answer: $-3$**
>
>
> ### Question 56-16
> Find $d_2(\mathbf p, \mathbf q)$ (the Euclidean metric) for $\mathbf p = (1, -4, 3)$ and $\mathbf q = (1, -3, 5)$. [2]
>
> > [!mine]- Worked answer
> > Coordinate differences: 0, 1, 2
> > $d_2 = \sqrt{5}$
> > **Answer: $\sqrt{5}$**
>
>
> ### Question 56-17
> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x^{2}$ and $g(x) = x^{3}$. [3]
>
> > [!mine]- Worked answer
> > $|f - g| = \left|{x^{3} - x^{2}}\right|$
> > Check endpoints and stationary points in $[0, 1]$
> > $\sup = \frac{4}{27}$
> > **Answer: $\frac{4}{27}$**
>
>
> ### Question 56-18
> $T(x) = \frac{2 x}{3} + 5$ is a contraction on $\mathbb R$. Find its unique fixed point. [2]
>
> > [!mine]- Worked answer
> > Lipschitz constant $\frac{2}{3} < 1$, so Banach's theorem applies
> > Solve $x = \frac{2 x}{3} + 5$
> > $x = 15$
> > **Answer: $15$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
