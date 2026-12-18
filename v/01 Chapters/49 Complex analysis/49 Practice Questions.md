---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 49
page: "questions"
tags: ["oc/ch49", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> [[49 Source Notes|Source]] [[49 Simple Notes|Simple]] [[49 Derivations|Proofs]] [[49 Flashcards|Flashcards]] **Questions** [[49 Exam Paper|Paper]] [[49 Definitions|Defs]] [[49 Equations|Eqns]] [[48 Practice Questions|◀ 48]] [[50 Practice Questions|50 ▶]]

# 49 · Practice Questions

> [!lede]
> 21 questions for chapter 49

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 49})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 49-1
> Evaluate $\int_{-\infty}^\infty\frac{dx}{x^2 + 4}$ using residues. [4]
>
> > [!mine]- Mark scheme
> > - close in the upper half-plane; arc contribution $\to 0$ ✓
> > - pole inside at $2i$ ✓
> > - residue $\frac{1}{4i}$ ✓
> > - integral $2\pi i\cdot\frac{1}{4i} = \frac\pi2$ ✓
>
>
> ### Question 49-2
> Why must the real part of a holomorphic function be harmonic? [2]
>
> > [!mine]- Model answer
> > From Cauchy–Riemann, $u_{xx} = v_{yx}$ and $u_{yy} = -v_{xy}$; mixed partials are equal so $u_{xx} + u_{yy} = 0$.
>
>
> ### Question 49-3
> Why does Liouville imply the fundamental theorem of algebra? [2]
>
> > [!mine]- Model answer
> > If a non-constant polynomial $p$ had no root, $\frac1p$ would be entire and bounded (since $|p| \to \infty$), so constant: a contradiction.
>
>
> ### Question 49-4
> True or false? A holomorphic function on $\mathbb C$ that is bounded is constant. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Liouville.
>
>
> ### Question 49-5
> True or false? $\oint_\gamma f = 0$ for every closed contour if $f$ has a pole somewhere. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only if the pole is outside $\gamma$ (or residues sum to 0).
>
>
> ### Question 49-6
> True or false? $e^z$ is periodic. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Period $2\pi i$.
>
>
> ### Question 49-7
> True or false? Differentiable in the real sense implies holomorphic. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Cauchy–Riemann must also hold.
>
>
> ### Question 49-8
> Find the residue of $f(z) = \frac{e^{2 z}}{z^{2}}$ at $z = 0$. [3]
>
> > [!mine]- Worked answer
> > Laurent series: coefficient of $1/z$
> > $= 2$
> > **Answer: $2$**
>
>
> ### Question 49-9
> Evaluate $\displaystyle\oint_{|z| = 2.5} \frac{dz}{(z - 2)(z - 7)}$ (anticlockwise). [3]
>
> > [!mine]- Worked answer
> > Only $z = 2$ is inside the contour.
> > Residue $= - \frac{1}{5}$
> > $2\pi i \times - \frac{1}{5} = - \frac{2 i \pi}{5}$
> > **Answer: $- \frac{2 i \pi}{5}$**
>
>
> ### Question 49-10
> Evaluate $\displaystyle\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)^2}$. [5]
>
> > [!mine]- Worked answer
> > Double pole at $z = 1i$
> > $= \frac{\pi}{2}$
> > **Answer: $\frac{\pi}{2}$**
>
>
> ### Question 49-11
> $u(x, y) = x^{3} - 3 x y^{2}$ is the real part of an analytic function. Find a harmonic conjugate $v(x, y)$. [4]
>
> > [!mine]- Worked answer
> > $v_y = u_x$ and $v_x = -u_y$
> > $v = 3 x^{2} y - y^{3} + c$
> > **Answer: $3 x^{2} y - y^{3} + c$**
>
>
> ### Question 49-12
> Find the principal value of $i^i$. [2]
>
> > [!mine]- Worked answer
> > $i^i = e^{i\operatorname{Log} i} = e^{i\cdot i\pi/2}$
> > $= e^{-\pi/2}$
> > **Answer: $e^{- \frac{\pi}{2}}$**
>
>
> ### Question 49-13
> Find the coefficient of $z^{-1}$ in the Laurent series of $\frac{\cos{\left(z \right)}}{z^{5}}$ about $z = 0$. [3]
>
> > [!mine]- Worked answer
> > Expand the numerator as a power series and divide.
> > $= \frac{1}{24}$
> > **Answer: $\frac{1}{24}$**
>
>
> ### Question 49-14
> Find the residue of $f(z) = \frac{e^{3 z}}{z^{2}}$ at $z = 0$. [3]
>
> > [!mine]- Worked answer
> > Laurent series: coefficient of $1/z$
> > $= 3$
> > **Answer: $3$**
>
>
> ### Question 49-15
> Evaluate $\displaystyle\oint_{|z| = 3.5} \frac{dz}{(z - 3)(z - 5)}$ (anticlockwise). [3]
>
> > [!mine]- Worked answer
> > Only $z = 3$ is inside the contour.
> > Residue $= - \frac{1}{2}$
> > $2\pi i \times - \frac{1}{2} = - i \pi$
> > **Answer: $- i \pi$**
>
>
> ### Question 49-16
> Evaluate $\displaystyle\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)^2}$. [5]
>
> > [!mine]- Worked answer
> > Double pole at $z = 1i$
> > $= \frac{\pi}{2}$
> > **Answer: $\frac{\pi}{2}$**
>
>
> ### Question 49-17
> $u(x, y) = 2 x^{2} + 2 x - 2 y^{2}$ is the real part of an analytic function. Find a harmonic conjugate $v(x, y)$. [4]
>
> > [!mine]- Worked answer
> > $v_y = u_x$ and $v_x = -u_y$
> > $v = 4 x y + 2 y + c$
> > **Answer: $4 x y + 2 y + c$**
>
>
> ### Question 49-18
> Write $e^{2 + i\pi}$ in the form $a + bi$ (exact). [2]
>
> > [!mine]- Worked answer
> > $e^{a + ib} = e^a(\cos b + i\sin b)$
> > $= - e^{2}$
> > **Answer: $- e^{2}$**
>
>
> ### Question 49-19
> Find the coefficient of $z^{-1}$ in the Laurent series of $\frac{\cos{\left(z \right)}}{z}$ about $z = 0$. [3]
>
> > [!mine]- Worked answer
> > Expand the numerator as a power series and divide.
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 49-20
> Find the residue of $f(z) = \frac{1}{\left(z - 4\right) \left(z + 1\right)}$ at $z = 4$. [3]
>
> > [!mine]- Worked answer
> > Simple pole: $\lim (z - z_0)f(z)$
> > $= \frac{1}{5}$
> > **Answer: $\frac{1}{5}$**
>
>
> ### Question 49-21
> Evaluate $\displaystyle\oint_{|z| = 3.5} \frac{dz}{(z - 3)(z - 6)}$ (anticlockwise). [3]
>
> > [!mine]- Worked answer
> > Only $z = 3$ is inside the contour.
> > Residue $= - \frac{1}{3}$
> > $2\pi i \times - \frac{1}{3} = - \frac{2 i \pi}{3}$
> > **Answer: $- \frac{2 i \pi}{3}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
