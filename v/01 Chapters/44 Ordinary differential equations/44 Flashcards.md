---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 44
page: "flashcards"
tags: ["oc/ch44", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] **Flashcards** [[44 Practice Questions|Questions]] [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Flashcards|◀ 43]] [[45 Flashcards|45 ▶]]

# 44 · Flashcards

> [!lede]
> 46 flashcards for chapter 44. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch44/definitions
Define: Order of an ODE::The order of the highest derivative appearing.
Define: Linear ODE::An ODE in which the unknown and its derivatives appear only to the first power and not multiplied together.
Define: Exact equation::$M\,dx + N\,dy = 0$ with $\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$.
Define: Bernoulli equation::$y' + P(x)y = Q(x)y^n$.
Define: Wronskian::$W(y_1, y_2) = y_1y_2' - y_1'y_2$, non-zero for independent solutions.
Define: Equilibrium point::A point where all derivatives of a system vanish.
Define: Saddle point::An equilibrium with real eigenvalues of opposite sign, unstable.
Define: Jacobian matrix::The matrix of partial derivatives used to linearise a system.

## Name the term
#flashcards/oc/ch44/terms
Which term means: The order of the highest derivative appearing.::Order of an ODE
Which term means: An ODE in which the unknown and its derivatives appear only to the first power and not multiplied together.::Linear ODE
Which term means: $M\,dx + N\,dy = 0$ with $\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$.::Exact equation
Which term means: $y' + P(x)y = Q(x)y^n$.::Bernoulli equation
Which term means: $W(y_1, y_2) = y_1y_2' - y_1'y_2$, non-zero for independent solutions.::Wronskian
Which term means: A point where all derivatives of a system vanish.::Equilibrium point
Which term means: An equilibrium with real eigenvalues of opposite sign, unstable.::Saddle point
Which term means: The matrix of partial derivatives used to linearise a system.::Jacobian matrix

## Equations
#flashcards/oc/ch44/equations
Write the equation for: Exactness test::$\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$
In $\frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}$, what does each symbol mean?::the equation is $M\,dx + N\,dy = 0$.
When do you use: Exactness test?::Use to decide if a potential function exists.
Write the equation for: Variation of parameters::$y_p = -y_1\int\frac{y_2g}{W}dx + y_2\int\frac{y_1g}{W}dx$
In $y_p = -y_1\int\frac{y_2g}{W}dx + y_2\int\frac{y_1g}{W}dx$, what does each symbol mean?::$W = y_1y_2' - y_1'y_2$.
When do you use: Variation of parameters?::Use for any forcing $g(x)$.
Write the equation for: Linear system solution::$\mathbf x(t) = \sum_i c_ie^{\lambda_it}\mathbf v_i$
In $\mathbf x(t) = \sum_i c_ie^{\lambda_it}\mathbf v_i$, what does each symbol mean?::$A\mathbf v_i = \lambda_i\mathbf v_i$ are independent.
When do you use: Linear system solution?::Use for $\dot{\mathbf x} = A\mathbf x$.

## Key facts
#flashcards/oc/ch44/facts
Order of $y''' + y = 0$?::3.
Is $yy' = x$ linear?::No.
Substitution for Bernoulli with $n = 3$?::$v = y^{-2}$.
Eigenvalues $-1, -4$: equilibrium type?::Stable node.
Eigenvalues $\pm2i$: type?::Centre.
Eigenvalues $2, -3$: type?::Saddle.

## Explain why
#flashcards/oc/ch44/why
Why does a saddle point count as unstable?::The positive eigenvalue's direction grows exponentially, so almost every nearby trajectory moves away.
Why does $M_y = N_x$ mean a potential exists?::If $F_x = M$ and $F_y = N$ then $M_y = F_{xy} = F_{yx} = N_x$; conversely on a simple region the condition guarantees $F$.

## True or false
#flashcards/oc/ch44/truefalse
True or false: Every first-order ODE has an explicit solution formula.::False. Many must be solved numerically.
True or false: If the Wronskian is non-zero the solutions are independent.::True. That's the test.
True or false: A linear system with eigenvalues $-2, -5$ is asymptotically stable.::True. Both negative.
True or false: Bernoulli equations are linear.::False. They become linear after substitution.

## Quick questions
#flashcards/oc/ch44/mcq
$(2xy + 1)dx + (x^2 + 3y^2)dy = 0$ has solution::$x^2y + x + y^3 = c$ (Exact: $F = x^2y + x + y^3$.)
The equilibrium of $\dot{\mathbf x} = \begin{pmatrix}-1 & 2\\-2 & -1\end{pmatrix}\mathbf x$ is a::stable spiral ($\lambda = -1 \pm 2i$.)

## Cause and effect
#flashcards/oc/ch44/cause
What does this lead to: $M_y = N_x$?::The equation is exact
What does this lead to: All eigenvalues have negative real parts?::The equilibrium is asymptotically stable
What does this lead to: Eigenvalues are complex?::Trajectories spiral or circle
What does this lead to: Substituting $v = y^{1-n}$?::A Bernoulli equation becomes linear

## Common mistakes
#flashcards/oc/ch44/mistakes
What is wrong with: "Eigenvalues $1, -1$ mean stable on average."::Any positive eigenvalue makes it unstable (a saddle).
What is wrong with: "Treating $y^2$ in $y' = y^2$ as linear."::It is nonlinear; separate variables.

## Sequences
#flashcards/oc/ch44/order
Put in order: Classifying an equilibrium of a nonlinear system::Find equilibria by solving $\mathbf f(\mathbf x) = \mathbf 0$ → Compute the Jacobian matrix → Evaluate it at each equilibrium → Find its eigenvalues → Classify by sign and type of eigenvalues

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
