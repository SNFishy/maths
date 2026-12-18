---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 47
page: "questions"
tags: ["oc/ch47", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> [[47 Source Notes|Source]] [[47 Simple Notes|Simple]] [[47 Derivations|Proofs]] [[47 Flashcards|Flashcards]] **Questions** [[47 Exam Paper|Paper]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Practice Questions|◀ 46]] [[48 Practice Questions|48 ▶]]

# 47 · Practice Questions

> [!lede]
> 21 questions for chapter 47

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 47})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 47-1
> Use Lagrange multipliers to maximise $xy$ subject to $x + y = 10$. [4]
>
> > [!mine]- Mark scheme
> > - $(y, x) = \lambda(1, 1)$ ✓
> > - so $x = y$ ✓
> > - $x = y = 5$ ✓
> > - maximum 25 ✓
>
>
> ### Question 47-2
> Why is the gradient perpendicular to level curves? [2]
>
> > [!mine]- Model answer
> > Along a level curve $f$ is constant, so $\frac{df}{dt} = \nabla f\cdot\mathbf r'(t) = 0$: the gradient is perpendicular to every tangent.
>
>
> ### Question 47-3
> Why does polar integration need an extra $r$? [2]
>
> > [!mine]- Model answer
> > A small polar box has sides $dr$ and $r\,d\theta$, so its area is $r\,dr\,d\theta$.
>
>
> ### Question 47-4
> True or false? $f_{xy} = f_{yx}$ whenever second partials are continuous. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Clairaut's theorem.
>
>
> ### Question 47-5
> True or false? The gradient points in the direction of steepest descent. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Steepest ascent.
>
>
> ### Question 47-6
> True or false? If $\nabla f = \mathbf 0$ then $f$ has an extremum. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It may be a saddle.
>
>
> ### Question 47-7
> True or false? The order of integration never matters for the answer. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** For continuous functions on nice regions (Fubini), but limits must be adjusted.
>
>
> ### Question 47-8
> Find $\dfrac{\partial f}{\partial x}$ for $f(x, y) = x \ln{\left(y \right)} - 3 y$. [2]
>
> > [!mine]- Worked answer
> > Treat $y$ as a constant.
> > $= \ln{\left(y \right)}$
> > **Answer: $\ln{\left(y \right)}$**
>
>
> ### Question 47-9
> Find the directional derivative of $f = x^{2} - 2 x y - y^{2}$ at $(-3, -1)$ in the direction of $\begin{pmatrix}1 \\ 1\end{pmatrix}$. [3]
>
> > [!mine]- Worked answer
> > $\nabla f = \begin{pmatrix}-4 \\ 8\end{pmatrix}$ at the point
> > Unit vector $\dfrac{1}{\sqrt{2}}\begin{pmatrix}1 \\ 1\end{pmatrix}$
> > $D_{\mathbf u}f = 2 \sqrt{2}$
> > **Answer: $2 \sqrt{2}$**
>
>
> ### Question 47-10
> $f(x, y) = x^{2} + 4 x - y^{2} + 6 y$ has one stationary point, at $(-2, 3)$. Is it a minimum, maximum or saddle point? [3]
>
> > [!mine]- Worked answer
> > $f_{xx} = 2$, $f_{yy} = -2$, $f_{xy} = 0$
> > $D = f_{xx}f_{yy} - f_{xy}^2 = -4$
> > So it is a saddle point.
> > **Answer: $\text{saddle point}$**
>
>
> ### Question 47-11
> Evaluate $\displaystyle\int_{0}^{1}\int_{0}^{2} x y\,dx\,dy$. [3]
>
> > [!mine]- Worked answer
> > Integrate in $x$, then in $y$.
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 47-12
> Evaluate $\displaystyle\iint_D x^{2} + y^{2}\,dA$ where $D$ is the disc $x^2 + y^2 \le 4$. [4]
>
> > [!mine]- Worked answer
> > $dA = r\,dr\,d\theta$
> > $= 8 \pi$
> > **Answer: $8 \pi$**
>
>
> ### Question 47-13
> Find the minimum of $x^2 + y^2$ subject to $x + y = 11$. [4]
>
> > [!mine]- Worked answer
> > $2x = \lambda$, $2y = \lambda$ so $x = y$
> > $x = y = \frac{11}{2}$
> > $= \frac{121}{2}$
> > **Answer: $\frac{121}{2}$**
>
>
> ### Question 47-14
> Find the Jacobian $\dfrac{\partial(x, y)}{\partial(u, v)}$ for $x = 3 u + 2 v$, $y = - 4 u + v$. [2]
>
> > [!mine]- Worked answer
> > Determinant of the matrix of partial derivatives
> > $= 11$
> > **Answer: $11$**
>
>
> ### Question 47-15
> Find $\dfrac{\partial f}{\partial x}$ for $f(x, y) = x \ln{\left(y \right)} + y$. [2]
>
> > [!mine]- Worked answer
> > Treat $y$ as a constant.
> > $= \ln{\left(y \right)}$
> > **Answer: $\ln{\left(y \right)}$**
>
>
> ### Question 47-16
> Find the directional derivative of $f = x^{2} + 2 x y - 2 y^{2}$ at $(-2, 2)$ in the direction of $\begin{pmatrix}1 \\ 1\end{pmatrix}$. [3]
>
> > [!mine]- Worked answer
> > $\nabla f = \begin{pmatrix}0 \\ -12\end{pmatrix}$ at the point
> > Unit vector $\dfrac{1}{\sqrt{2}}\begin{pmatrix}1 \\ 1\end{pmatrix}$
> > $D_{\mathbf u}f = - 6 \sqrt{2}$
> > **Answer: $- 6 \sqrt{2}$**
>
>
> ### Question 47-17
> $f(x, y) = x^{2} - 6 x + 2 y^{2} + 12 y + 28$ has one stationary point, at $(3, -3)$. Is it a minimum, maximum or saddle point? [3]
>
> > [!mine]- Worked answer
> > $f_{xx} = 2$, $f_{yy} = 4$, $f_{xy} = 0$
> > $D = f_{xx}f_{yy} - f_{xy}^2 = 8$
> > So it is a minimum.
> > **Answer: $\text{minimum}$**
>
>
> ### Question 47-18
> Evaluate $\displaystyle\iint_R x y\,dA$ where $R$ is the triangle $0 \le y \le x \le 3$. [4]
>
> > [!mine]- Worked answer
> > $\displaystyle\int_0^{3}\int_0^x x y\,dy\,dx$
> > $= \frac{81}{8}$
> > **Answer: $\frac{81}{8}$**
>
>
> ### Question 47-19
> Evaluate $\displaystyle\iint_D 1\,dA$ where $D$ is the disc $x^2 + y^2 \le 9$. [4]
>
> > [!mine]- Worked answer
> > $dA = r\,dr\,d\theta$
> > $= 9 \pi$
> > **Answer: $9 \pi$**
>
>
> ### Question 47-20
> Find the maximum of $f = xy$ subject to $x + y = 10$. [4]
>
> > [!mine]- Worked answer
> > $\nabla f = \lambda\nabla g$: $y = \lambda$, $x = \lambda$
> > $x = y = 5$
> > $f = 25$
> > **Answer: $25$**
>
>
> ### Question 47-21
> Find the Jacobian $\dfrac{\partial(x, y)}{\partial(u, v)}$ for $x = - 2 u - v$, $y = u + 3 v$. [2]
>
> > [!mine]- Worked answer
> > Determinant of the matrix of partial derivatives
> > $= -5$
> > **Answer: $-5$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
