---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 48
page: "questions"
tags: ["oc/ch48", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> [[48 Source Notes|Source]] [[48 Simple Notes|Simple]] [[48 Derivations|Proofs]] [[48 Flashcards|Flashcards]] **Questions** [[48 Exam Paper|Paper]] [[48 Definitions|Defs]] [[48 Equations|Eqns]] [[47 Practice Questions|◀ 47]] [[49 Practice Questions|49 ▶]]

# 48 · Practice Questions

> [!lede]
> 21 questions for chapter 48

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 48})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 48-1
> Use Green's theorem to evaluate $\oint_C(-y\,dx + x\,dy)$ round the circle $x^2 + y^2 = 4$ anticlockwise. [3]
>
> > [!mine]- Mark scheme
> > - $Q_x - P_y = 1 - (-1) = 2$ ✓
> > - $\iint_D2\,dA$ ✓
> > - $= 2\times4\pi = 8\pi$ ✓
>
>
> ### Question 48-2
> Why is the line integral of a conservative field path-independent? [2]
>
> > [!mine]- Model answer
> > $\mathbf F\cdot d\mathbf r = \nabla\phi\cdot d\mathbf r = d\phi$, so the integral is $\phi(B) - \phi(A)$ whatever path joins them.
>
>
> ### Question 48-3
> Why does the divergence theorem make sense physically? [2]
>
> > [!mine]- Model answer
> > Divergence is the source strength per unit volume; adding all the sources inside must give the total that flows out through the boundary.
>
>
> ### Question 48-4
> True or false? $\nabla\cdot\mathbf F$ is a vector. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is a scalar.
>
>
> ### Question 48-5
> True or false? A curl-free field on $\mathbb R^3$ is conservative. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\mathbb R^3$ is simply connected.
>
>
> ### Question 48-6
> True or false? Green's theorem is a special case of Stokes' theorem. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Take a flat surface in the $xy$-plane.
>
>
> ### Question 48-7
> True or false? Line integrals don't depend on the orientation of the curve. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Reversing the curve changes the sign.
>
>
> ### Question 48-8
> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (x^{2} y, 2 y z, x z^{2})$. [2]
>
> > [!mine]- Worked answer
> > $\nabla\cdot\mathbf F = \partial_x F_1 + \partial_y F_2 + \partial_z F_3$
> > $= 2 x y + 2 x z + 2 z$
> > **Answer: $2 x y + 2 x z + 2 z$**
>
>
> ### Question 48-9
> Find $\nabla\times\mathbf F$ at $(1, 0, -1)$ for $\mathbf F = (- 2 x^{2}, y^{2}, z^{2})$. (Type three components.) [3]
>
> > [!mine]- Worked answer
> > $\nabla\times\mathbf F = (0, 0, 0)$
> > At the point: $(0, 0, 0)$
> > **Answer: $(0, 0, 0)$**
>
>
> ### Question 48-10
> $\mathbf F = (- 6 x y - 2 z, - 3 x^{2} - 2 z^{2}, - 2 x - 4 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. [3]
>
> > [!mine]- Worked answer
> > Integrate $F_1$ with respect to $x$, then match the other components.
> > $\phi = - 3 x^{2} y - 2 x z - 2 y z^{2} + c$
> > **Answer: $- 3 x^{2} y - 2 x z - 2 y z^{2} + c$**
>
>
> ### Question 48-11
> Evaluate $\displaystyle\oint_C - 2 y\,dx + 3 x\,dy$ anticlockwise round the circle $x^2 + y^2 = 4$. [3]
>
> > [!mine]- Worked answer
> > Green's theorem: $\displaystyle\iint (\partial_x Q - \partial_y P)\,dA$
> > $= (3 - (-2))\pi(2)^2 = 20 \pi$
> > **Answer: $20 \pi$**
>
>
> ### Question 48-12
> Use the divergence theorem to find the outward flux of $\mathbf F = (x + y, y - z, - z)$ through the surface of the cube $[0, 3]^3$. [4]
>
> > [!mine]- Worked answer
> > $\nabla\cdot\mathbf F = 1$
> > $\displaystyle\iiint_{[0,3]^3} 1\,dV = 27$
> > **Answer: $27$**
>
>
> ### Question 48-13
> Find $\nabla^2 f$ for $f = x^{4} + x y z$. [2]
>
> > [!mine]- Worked answer
> > $\nabla^2 f = f_{xx} + f_{yy} + f_{zz}$
> > $= 12 x^{2}$
> > **Answer: $12 x^{2}$**
>
>
> ### Question 48-14
> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (x + y, y - z, 2 z)$. [2]
>
> > [!mine]- Worked answer
> > $\nabla\cdot\mathbf F = \partial_x F_1 + \partial_y F_2 + \partial_z F_3$
> > $= 4$
> > **Answer: $4$**
>
>
> ### Question 48-15
> Find $\nabla\times\mathbf F$ at $(1, 1, 1)$ for $\mathbf F = (x y, y z, x z)$. (Type three components.) [3]
>
> > [!mine]- Worked answer
> > $\nabla\times\mathbf F = (- y, - z, - x)$
> > At the point: $(-1, -1, -1)$
> > **Answer: $(-1, -1, -1)$**
>
>
> ### Question 48-16
> $\mathbf F = (- 2 x y - 2 z, - x^{2} - z^{2}, - 2 x - 2 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. [3]
>
> > [!mine]- Worked answer
> > Integrate $F_1$ with respect to $x$, then match the other components.
> > $\phi = - x^{2} y - 2 x z - y z^{2} + c$
> > **Answer: $- x^{2} y - 2 x z - y z^{2} + c$**
>
>
> ### Question 48-17
> Evaluate $\displaystyle\oint_C - 2 y\,dx + - 3 x\,dy$ anticlockwise round the circle $x^2 + y^2 = 1$. [3]
>
> > [!mine]- Worked answer
> > Green's theorem: $\displaystyle\iint (\partial_x Q - \partial_y P)\,dA$
> > $= (-3 - (-2))\pi(1)^2 = - \pi$
> > **Answer: $- \pi$**
>
>
> ### Question 48-18
> Use the divergence theorem to find the outward flux of $\mathbf F = (y z, x z, x y)$ through the surface of the cube $[0, 2]^3$. [4]
>
> > [!mine]- Worked answer
> > $\nabla\cdot\mathbf F = 0$
> > $\displaystyle\iiint_{[0,2]^3} 0\,dV = 0$
> > **Answer: $0$**
>
>
> ### Question 48-19
> Find $\nabla^2 f$ for $f = x^{2} y + y^{3}$. [2]
>
> > [!mine]- Worked answer
> > $\nabla^2 f = f_{xx} + f_{yy} + f_{zz}$
> > $= 8 y$
> > **Answer: $8 y$**
>
>
> ### Question 48-20
> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (y z, x z, x y)$. [2]
>
> > [!mine]- Worked answer
> > $\nabla\cdot\mathbf F = \partial_x F_1 + \partial_y F_2 + \partial_z F_3$
> > $= 0$
> > **Answer: $0$**
>
>
> ### Question 48-21
> Find $\nabla\times\mathbf F$ at $(-2, -2, 0)$ for $\mathbf F = (x^{2} y, - 3 y z, x z^{2})$. (Type three components.) [3]
>
> > [!mine]- Worked answer
> > $\nabla\times\mathbf F = (3 y, - z^{2}, - x^{2})$
> > At the point: $(-6, 0, -4)$
> > **Answer: $(-6, 0, -4)$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
