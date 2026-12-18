---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 47
page: "paper"
paper: "CH47"
marks: 60
type: "paper"
markscheme: "47 Mark Scheme"
chapters: [47]
tags: ["oc/paper", "oc/ch47"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> [[47 Source Notes|Source]] [[47 Simple Notes|Simple]] [[47 Derivations|Proofs]] [[47 Flashcards|Flashcards]] [[47 Practice Questions|Questions]] **Paper** [[47 Mark Scheme|Mark scheme]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Exam Paper|◀ 46]] [[48 Exam Paper|48 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/47 Multivariable calculus/47 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH47 · Chapter paper
> **Chapter 47: Multivariable calculus**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[47 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/47 Multivariable calculus/47 Exam Paper.md", "code": "CH47", "mins": 60, "qs": [[1, 10], [2, 11], [3, 11], [4, 13], [5, 11], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH47", "paper": "01 Chapters/47 Multivariable calculus/47 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 47})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH47", "where": "paper", "marks": 60, "ms": "01 Chapters/47 Multivariable calculus/47 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/47 Multivariable calculus/47 Exam Paper.md", "ms": "01 Chapters/47 Multivariable calculus/47 Mark Scheme.md", "code": "CH47", "marks": 60})
```

<span class="xq">1</span> This question is about **double integrals**.

<span class="xp">(a)</span> Evaluate $\displaystyle\int_{0}^{2}\int_{0}^{3} x y^{2}\,dx\,dy$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the directional derivative of $f = x^{2} + 3 x y + 2 y^{2}$ at $(-1, 3)$ in the direction of $\begin{pmatrix}4 \\ 3\end{pmatrix}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\dfrac{\partial f}{\partial x}$ for $f(x, y) = x \ln{\left(y \right)} - y$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the Jacobian $\dfrac{\partial(x, y)}{\partial(r, \theta)}$ for polar coordinates $x = r\cos\theta$, $y = r\sin\theta$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **partial derivatives**.

<span class="xp">(a)</span> Find $\dfrac{\partial f}{\partial y}$ for $f(x, y) = x^{2} + 3 x y - 4 y^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find the Jacobian $\dfrac{\partial(x, y)}{\partial(u, v)}$ for $x = - 4 u + 2 v$, $y = - u + 2 v$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the minimum of $x^2 + y^2$ subject to $x + y = 10$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> $f(x, y) = - x^{2} - 4 x - 3 y^{2} - 18 y - 28$ has one stationary point, at $(-2, -3)$. Is it a minimum, maximum or saddle point? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **polar coordinates in double integrals**.

<span class="xp">(a)</span> Evaluate $\displaystyle\iint_D 1\,dA$ where $D$ is the disc $x^2 + y^2 \le 4$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\int_{0}^{2}\int_{0}^{1} x^{2} + y\,dx\,dy$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the maximum of $f = xy$ subject to $x + y = 10$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **double integrals**.

<span class="xp">(a)</span> Evaluate $\displaystyle\iint_R x y^{2}\,dA$ where $R$ is the triangle $0 \le y \le x \le 3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find the directional derivative of $f = x^{2} + x y + y^{2}$ at $(0, 0)$ in the direction of $\begin{pmatrix}0 \\ 1\end{pmatrix}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\dfrac{\partial f}{\partial x}$ for $f(x, y) = 2 x^{2} y - 2 y^{3}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Evaluate $\displaystyle\iint_R e^{x + y}\,dA$ where $R$ is the triangle $0 \le y \le x \le 3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **jacobians**.

<span class="xp">(a)</span> Spherical coordinates $x = r\sin\phi\cos\theta$, $y = r\sin\phi\sin\theta$, $z = r\cos\phi$. The Jacobian is $r^2\sin\phi$. Use it to find the volume of a ball of radius 2. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\iint_D 1\,dA$ where $D$ is the disc $x^2 + y^2 \le 9$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find the minimum of $x^2 + y^2$ subject to $x + y = 7$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Interpret the gradient vector $\nabla f$ at a point of a hill whose height is $f(x, y)$, and explain why it is perpendicular to the contour through that point. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
