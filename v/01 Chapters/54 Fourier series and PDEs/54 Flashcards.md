---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 54
page: "flashcards"
tags: ["oc/ch54", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] [[54 Simple Notes|Simple]] [[54 Derivations|Proofs]] **Flashcards** [[54 Practice Questions|Questions]] [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Flashcards|◀ 53]] [[55 Flashcards|55 ▶]]

# 54 · Flashcards

> [!lede]
> 56 flashcards for chapter 54. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch54/definitions
Define: Fourier series::An expansion of a periodic function as a sum of sines and cosines.
Define: Fourier coefficients::The numbers $a_n$, $b_n$ found by integrating $f$ against $\cos$ and $\sin$.
Define: Gibbs phenomenon::The overshoot of about 9% of the jump near a discontinuity in partial Fourier sums.
Define: Parseval's identity::The mean square of $f$ equals the sum of squares of its Fourier coefficients (suitably scaled).
Define: Separation of variables::Seeking PDE solutions of the form $X(x)T(t)$.
Define: Heat equation::$u_t = ku_{xx}$, modelling diffusion.
Define: Wave equation::$u_{tt} = c^2u_{xx}$, modelling vibrations.
Define: Laplace's equation::$\nabla^2u = 0$, modelling steady states.

## Name the term
#flashcards/oc/ch54/terms
Which term means: An expansion of a periodic function as a sum of sines and cosines.::Fourier series
Which term means: The numbers $a_n$, $b_n$ found by integrating $f$ against $\cos$ and $\sin$.::Fourier coefficients
Which term means: The overshoot of about 9% of the jump near a discontinuity in partial Fourier sums.::Gibbs phenomenon
Which term means: The mean square of $f$ equals the sum of squares of its Fourier coefficients (suitably scaled).::Parseval's identity
Which term means: Seeking PDE solutions of the form $X(x)T(t)$.::Separation of variables
Which term means: $u_t = ku_{xx}$, modelling diffusion.::Heat equation
Which term means: $u_{tt} = c^2u_{xx}$, modelling vibrations.::Wave equation
Which term means: $\nabla^2u = 0$, modelling steady states.::Laplace's equation

## Equations
#flashcards/oc/ch54/equations
Write the equation for: Fourier coefficients::$a_n = \frac1L\int_{-L}^Lf(x)\cos\frac{n\pi x}{L}dx, \qquad b_n = \frac1L\int_{-L}^Lf(x)\sin\frac{n\pi x}{L}dx$
In $a_n = \frac1L\int_{-L}^Lf(x)\cos\frac{n\pi x}{L}dx, \qquad b_n = \frac1L\int_{-L}^Lf(x)\sin\frac{n\pi x}{L}dx$, what does each symbol mean?::$f$ has period $2L$.
When do you use: Fourier coefficients?::Use to compute Fourier series.
Write the equation for: Heat equation solution::$u(x, t) = \sum_{n=1}^\infty b_ne^{-k(n\pi/L)^2t}\sin\frac{n\pi x}{L}$
In $u(x, t) = \sum_{n=1}^\infty b_ne^{-k(n\pi/L)^2t}\sin\frac{n\pi x}{L}$, what does each symbol mean?::$u = 0$ at $x = 0, L$ and $b_n$ are sine coefficients of $u(x, 0)$.
When do you use: Heat equation solution?::Use for diffusion in a rod.
Write the equation for: d'Alembert's formula::$u(x, t) = \tfrac12\big[f(x - ct) + f(x + ct)\big] + \frac{1}{2c}\int_{x-ct}^{x+ct}g(s)\,ds$
In $u(x, t) = \tfrac12\big[f(x - ct) + f(x + ct)\big] + \frac{1}{2c}\int_{x-ct}^{x+ct}g(s)\,ds$, what does each symbol mean?::$u(x, 0) = f$ and $u_t(x, 0) = g$.
When do you use: d'Alembert's formula?::Use for waves on an infinite string.

## Key facts
#flashcards/oc/ch54/facts
Fourier series of an odd function contains?::Only sines.
Value at a jump?::Average of left and right limits.
Separation ansatz?::$u = X(x)T(t)$.
Heat equation modes decay like?::$e^{-kn^2\pi^2t/L^2}$.
Laplace's equation?::$u_{xx} + u_{yy} = 0$.
Gibbs overshoot?::About 9% of the jump.

## Theorems
#flashcards/oc/ch54/theorems
State the theorem: Fourier convergence (Dirichlet)::If $f$ is $2\pi$-periodic and piecewise smooth, its Fourier series converges at every $x$ to $\tfrac12\big(f(x^-) + f(x^+)\big)$.
Proof idea: Fourier convergence (Dirichlet)::Write the partial sum as a convolution with the Dirichlet kernel, then use the Riemann–Lebesgue lemma on the difference quotient, which is piecewise continuous because $f$ is piecewise smooth.
State the theorem: Parseval's identity::For a square-integrable $2\pi$-periodic $f$: $\dfrac{1}{\pi}\int_{-\pi}^{\pi} f^2\,dx = \dfrac{a_0^2}{2} + \sum_{n\ge1}(a_n^2 + b_n^2)$.
Proof idea: Parseval's identity::The functions $1, \cos nx, \sin nx$ are orthogonal; expand $\int f^2 = \int f\cdot(\text{its series})$ and use orthogonality, with completeness of the trigonometric system for equality.
State the theorem: Orthogonality of the trigonometric system::For integers $m, n \ge 1$: $\int_{-\pi}^{\pi}\cos mx\cos nx\,dx = \pi\delta_{mn}$, $\int\sin mx\sin nx\,dx = \pi\delta_{mn}$, $\int\sin mx\cos nx\,dx = 0$.
Proof idea: Orthogonality of the trigonometric system::Use product-to-sum formulas: each integrand becomes cosines of $(m \pm n)x$, which integrate to zero over a full period unless the frequency is zero.
State the theorem: Uniqueness for the heat equation::The heat equation $u_t = ku_{xx}$ on $[0, L]$ with given initial and boundary values has at most one solution.
Proof idea: Uniqueness for the heat equation::For the difference $w$ of two solutions, $E(t) = \int_0^L w^2\,dx$ has $E' = -2k\int w_x^2\,dx \le 0$ and $E(0) = 0$, so $E \equiv 0$.
State the theorem: d'Alembert's solution::The solution of $u_{tt} = c^2u_{xx}$ on the whole line with $u(x, 0) = f$, $u_t(x, 0) = g$ is $u = \tfrac12[f(x - ct) + f(x + ct)] + \dfrac{1}{2c}\int_{x-ct}^{x+ct} g(s)\,ds$.
Proof idea: d'Alembert's solution::Change to $\xi = x - ct$, $\eta = x + ct$: the equation becomes $u_{\xi\eta} = 0$, so $u = F(\xi) + G(\eta)$; fit $F, G$ to the initial data.

## Explain why
#flashcards/oc/ch54/why
Why can we find each Fourier coefficient separately?::The functions $\sin\frac{n\pi x}{L}$ and $\cos\frac{m\pi x}{L}$ are orthogonal, so integrating $f$ against one of them kills every other term.
Why do high-frequency modes vanish quickly in the heat equation?::Mode $n$ decays like $e^{-kn^2t}$, and $n^2$ grows fast, so sharp features smooth out first.

## True or false
#flashcards/oc/ch54/truefalse
True or false: Every continuous periodic function's Fourier series converges at every point.::False. There are continuous counterexamples; piecewise smooth suffices.
True or false: At a jump the Fourier series converges to the average.::True. Dirichlet's theorem.
True or false: The wave equation's solutions decay in time.::False. Without damping they oscillate forever.
True or false: Harmonic functions satisfy the maximum principle.::True. Maxima occur on the boundary.

## Quick questions
#flashcards/oc/ch54/mcq
The Fourier series of $|x|$ on $(-\pi, \pi)$ contains::only cosine terms and a constant ($|x|$ is even.)
Separating $u_t = u_{xx}$ with $u = XT$ gives::$\frac{T'}{T} = \frac{X''}{X} = -\lambda$ (Each side depends on one variable so both equal a constant.)

## Cause and effect
#flashcards/oc/ch54/cause
What does this lead to: $f$ is even?::All $b_n = 0$
What does this lead to: Zero Dirichlet conditions at both ends?::Sine modes $\sin\frac{n\pi x}{L}$
What does this lead to: Mode number $n$ large in the heat equation?::Very rapid decay
What does this lead to: Jump discontinuity?::Gibbs overshoot in partial sums

## Common mistakes
#flashcards/oc/ch54/mistakes
What is wrong with: "$a_0 = \frac{1}{L}\int f$ is the constant term."::The constant term is $\frac{a_0}{2}$.
What is wrong with: "Separation constant taken as positive gives oscillating $X$."::With $+\lambda$ the solutions are exponentials; the sign is chosen so the boundary conditions can be met.

## Sequences
#flashcards/oc/ch54/order
Put in order: Solving a PDE by separation of variables::Assume $u = X(x)T(t)$ and substitute → Divide to separate variables and set both sides to $-\lambda$ → Solve the $X$ problem with the boundary conditions → Solve the $T$ equation for each $\lambda$ → Superpose and fit the initial condition using Fourier series

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
