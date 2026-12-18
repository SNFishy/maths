---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 47
page: "flashcards"
tags: ["oc/ch47", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 47"]]})
```

> [!tabs]
> [[47 Source Notes|Source]] [[47 Simple Notes|Simple]] [[47 Derivations|Proofs]] **Flashcards** [[47 Practice Questions|Questions]] [[47 Exam Paper|Paper]] [[47 Definitions|Defs]] [[47 Equations|Eqns]] [[46 Flashcards|◀ 46]] [[48 Flashcards|48 ▶]]

# 47 · Flashcards

> [!lede]
> 58 flashcards for chapter 47. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch47/definitions
Define: Partial derivative::The derivative of a multivariable function with respect to one variable, others held constant.
Define: Gradient::The vector $\nabla f$ of first partial derivatives.
Define: Directional derivative::The rate of change of $f$ in a unit direction $\mathbf u$, $\nabla f\cdot\mathbf u$.
Define: Hessian matrix::The matrix of second partial derivatives.
Define: Saddle point::A critical point that is neither a local max nor min.
Define: Lagrange multiplier::The scalar $\lambda$ in $\nabla f = \lambda\nabla g$ for constrained optimisation.
Define: Jacobian::The determinant $\frac{\partial(x, y)}{\partial(u, v)}$ scaling area under a change of variables.
Define: Fubini's theorem::A double integral of a continuous function equals either iterated integral.

## Name the term
#flashcards/oc/ch47/terms
Which term means: The derivative of a multivariable function with respect to one variable, others held constant.::Partial derivative
Which term means: The vector $\nabla f$ of first partial derivatives.::Gradient
Which term means: The rate of change of $f$ in a unit direction $\mathbf u$, $\nabla f\cdot\mathbf u$.::Directional derivative
Which term means: The matrix of second partial derivatives.::Hessian matrix
Which term means: A critical point that is neither a local max nor min.::Saddle point
Which term means: The scalar $\lambda$ in $\nabla f = \lambda\nabla g$ for constrained optimisation.::Lagrange multiplier
Which term means: The determinant $\frac{\partial(x, y)}{\partial(u, v)}$ scaling area under a change of variables.::Jacobian
Which term means: A double integral of a continuous function equals either iterated integral.::Fubini's theorem

## Equations
#flashcards/oc/ch47/equations
Write the equation for: Multivariable chain rule::$\frac{df}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$
In $\frac{df}{dt} = \frac{\partial f}{\partial x}\frac{dx}{dt} + \frac{\partial f}{\partial y}\frac{dy}{dt}$, what does each symbol mean?::$x$, $y$ depend on $t$.
When do you use: Multivariable chain rule?::Use for rates along paths.
Write the equation for: Second derivative test::$D = f_{xx}f_{yy} - f_{xy}^2$
In $D = f_{xx}f_{yy} - f_{xy}^2$, what does each symbol mean?::evaluated at a critical point.
When do you use: Second derivative test?::Use to classify critical points.
Write the equation for: Polar area element::$dA = r\,dr\,d\theta$
In $dA = r\,dr\,d\theta$, what does each symbol mean?::$x = r\cos\theta$, $y = r\sin\theta$.
When do you use: Polar area element?::Use for discs and sectors.

## Key facts
#flashcards/oc/ch47/facts
$\frac{\partial}{\partial x}(x^2y^3)$?::$2xy^3$.
$\nabla(x^2 + y^2)$?::$(2x, 2y)$.
$D < 0$ means?::Saddle.
Jacobian for polar?::$r$.
$\iint_{x^2+y^2\le1}1\,dA$?::$\pi$.
Lagrange condition?::$\nabla f = \lambda\nabla g$.

## Theorems
#flashcards/oc/ch47/theorems
State the theorem: Clairaut's (Schwarz's) theorem::If $f_{xy}$ and $f_{yx}$ are continuous near a point, then $f_{xy} = f_{yx}$ there.
Proof idea: Clairaut's (Schwarz's) theorem::Write the second difference $\Delta = f(a+h, b+k) - f(a+h, b) - f(a, b+k) + f(a, b)$ and apply the mean value theorem twice, in each order; continuity lets $h, k \to 0$ give the same limit both ways.
State the theorem: Chain rule (several variables)::If $z = f(x, y)$ is differentiable and $x = x(t)$, $y = y(t)$, then $\dfrac{dz}{dt} = f_x \dfrac{dx}{dt} + f_y \dfrac{dy}{dt}$.
Proof idea: Chain rule (several variables)::Differentiability gives $\Delta z = f_x\Delta x + f_y\Delta y + o(\lvert(\Delta x, \Delta y)\rvert)$; divide by $\Delta t$ and let $\Delta t \to 0$.
State the theorem: Second derivative test (two variables)::At a stationary point let $D = f_{xx}f_{yy} - f_{xy}^2$. If $D > 0$ and $f_{xx} > 0$ it is a local minimum; $D > 0$ and $f_{xx} < 0$ a local maximum; $D < 0$ a saddle; $D = 0$ the test fails.
Proof idea: Second derivative test (two variables)::The second-order Taylor expansion is a quadratic form with the Hessian; $D > 0$ with $f_{xx} > 0$ means the Hessian is positive definite, and $D < 0$ means it is indefinite.
State the theorem: Lagrange multipliers::If $f$ has a local extremum on $g = c$ at a point where $\nabla g \ne \mathbf 0$, then $\nabla f = \lambda \nabla g$ there for some $\lambda$.
Proof idea: Lagrange multipliers::Along any curve in the constraint surface through the point, $f$ is stationary, so $\nabla f$ is perpendicular to every tangent direction; so is $\nabla g$, and the tangent space has codimension 1, so they are parallel.
State the theorem: Change of variables in a double integral::$\iint_R f(x, y)\,dx\,dy = \iint_S f(x(u, v), y(u, v))\,\lvert J\rvert\,du\,dv$ with $J = \dfrac{\partial(x, y)}{\partial(u, v)}$.
Proof idea: Change of variables in a double integral::A small rectangle $du\,dv$ maps to approximately a parallelogram spanned by $\mathbf r_u\,du$ and $\mathbf r_v\,dv$, whose area is $\lvert\det(\mathbf r_u, \mathbf r_v)\rvert\,du\,dv = \lvert J\rvert\,du\,dv$.
State the theorem: Fubini's theorem::If $f$ is continuous on a rectangle $[a, b] \times [c, d]$ then $\iint f\,dA = \int_a^b\!\int_c^d f\,dy\,dx = \int_c^d\!\int_a^b f\,dx\,dy$.
Proof idea: Fubini's theorem::Both iterated integrals are limits of the same double Riemann sums, summed in a different order; uniform continuity makes both converge to the double integral.

## Explain why
#flashcards/oc/ch47/why
Why is the gradient perpendicular to level curves?::Along a level curve $f$ is constant, so $\frac{df}{dt} = \nabla f\cdot\mathbf r'(t) = 0$: the gradient is perpendicular to every tangent.
Why does polar integration need an extra $r$?::A small polar box has sides $dr$ and $r\,d\theta$, so its area is $r\,dr\,d\theta$.

## True or false
#flashcards/oc/ch47/truefalse
True or false: $f_{xy} = f_{yx}$ whenever second partials are continuous.::True. Clairaut's theorem.
True or false: The gradient points in the direction of steepest descent.::False. Steepest ascent.
True or false: If $\nabla f = \mathbf 0$ then $f$ has an extremum.::False. It may be a saddle.
True or false: The order of integration never matters for the answer.::True. For continuous functions on nice regions (Fubini), but limits must be adjusted.

## Quick questions
#flashcards/oc/ch47/mcq
The critical point of $f = x^2 - y^2$ at the origin is::a saddle ($D = (2)(-2) - 0 < 0$.)
$\int_0^1\int_0^2 xy\,dy\,dx =$::$1$ ($\int_0^1 2x\,dx = 1$.)

## Cause and effect
#flashcards/oc/ch47/cause
What does this lead to: Moving along a level curve?::$f$ does not change
What does this lead to: $D > 0$ and $f_{xx} < 0$?::Local maximum
What does this lead to: Constraint curve tangent to a level curve?::$\nabla f$ parallel to $\nabla g$
What does this lead to: Changing to polar coordinates?::Include a factor $r$

## Common mistakes
#flashcards/oc/ch47/mistakes
What is wrong with: "$\iint_{\text{disc}}f\,dA = \int_0^{2\pi}\int_0^Rf\,dr\,d\theta$."::Include the Jacobian: $f\,r\,dr\,d\theta$.
What is wrong with: "$\frac{\partial}{\partial x}(x^2y) = 2xy + x^2$."::$y$ is constant: $2xy$.

## Sequences
#flashcards/oc/ch47/order
Put in order: Classifying critical points of $f(x, y)$::Find $f_x$ and $f_y$ → Solve $f_x = f_y = 0$ simultaneously → Find $f_{xx}$, $f_{yy}$, $f_{xy}$ → Compute $D$ at each point → Classify using the signs of $D$ and $f_{xx}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
