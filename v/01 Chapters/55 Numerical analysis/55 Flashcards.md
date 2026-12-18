---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 55
page: "flashcards"
tags: ["oc/ch55", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 55"]]})
```

> [!tabs]
> [[55 Source Notes|Source]] [[55 Simple Notes|Simple]] [[55 Derivations|Proofs]] **Flashcards** [[55 Practice Questions|Questions]] [[55 Exam Paper|Paper]] [[55 Definitions|Defs]] [[55 Equations|Eqns]] [[54 Flashcards|◀ 54]] [[56 Flashcards|56 ▶]]

# 55 · Flashcards

> [!lede]
> 58 flashcards for chapter 55. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch55/definitions
Define: Absolute error::$|x - \tilde x|$, the size of the difference from the true value.
Define: Relative error::$\frac{|x - \tilde x|}{|x|}$.
Define: Catastrophic cancellation::Loss of significant figures when subtracting nearly equal quantities.
Define: Order of convergence::The $p$ with $|e_{n+1}| \approx C|e_n|^p$.
Define: Lagrange interpolation::The unique polynomial of degree $\le n$ through $n + 1$ given points, written with basis polynomials $L_i$.
Define: Runge's phenomenon::Large oscillations of high-degree equally spaced interpolants near the ends.
Define: Euler's method::$y_{n+1} = y_n + hf(t_n, y_n)$.
Define: Condition number::$\kappa(A) = \|A\|\|A^{-1}\|$, measuring sensitivity of $A\mathbf x = \mathbf b$.
Define: LU decomposition::Writing $A = LU$ with $L$ lower and $U$ upper triangular.

## Name the term
#flashcards/oc/ch55/terms
Which term means: $|x - \tilde x|$, the size of the difference from the true value.::Absolute error
Which term means: $\frac{|x - \tilde x|}{|x|}$.::Relative error
Which term means: Loss of significant figures when subtracting nearly equal quantities.::Catastrophic cancellation
Which term means: The $p$ with $|e_{n+1}| \approx C|e_n|^p$.::Order of convergence
Which term means: The unique polynomial of degree $\le n$ through $n + 1$ given points, written with basis polynomials $L_i$.::Lagrange interpolation
Which term means: Large oscillations of high-degree equally spaced interpolants near the ends.::Runge's phenomenon
Which term means: $y_{n+1} = y_n + hf(t_n, y_n)$.::Euler's method
Which term means: $\kappa(A) = \|A\|\|A^{-1}\|$, measuring sensitivity of $A\mathbf x = \mathbf b$.::Condition number
Which term means: Writing $A = LU$ with $L$ lower and $U$ upper triangular.::LU decomposition

## Equations
#flashcards/oc/ch55/equations
Write the equation for: Newton's method error::$e_{n+1} \approx \frac{f''(\alpha)}{2f'(\alpha)}e_n^2$
In $e_{n+1} \approx \frac{f''(\alpha)}{2f'(\alpha)}e_n^2$, what does each symbol mean?::$\alpha$ is a simple root.
When do you use: Newton's method error?::Use to explain quadratic convergence.
Write the equation for: Interpolation error::$f(x) - p_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\prod_{i=0}^n(x - x_i)$
In $f(x) - p_n(x) = \frac{f^{(n+1)}(\xi)}{(n + 1)!}\prod_{i=0}^n(x - x_i)$, what does each symbol mean?::$\xi$ lies in the interval spanned by $x$ and the nodes.
When do you use: Interpolation error?::Use to bound interpolation error.
Write the equation for: Euler's method::$y_{n+1} = y_n + hf(t_n, y_n)$
In $y_{n+1} = y_n + hf(t_n, y_n)$, what does each symbol mean?::$h$ is the step size.
When do you use: Euler's method?::Use as the simplest ODE solver.

## Key facts
#flashcards/oc/ch55/facts
Order of Newton's method?::2.
Order of bisection?::1 (linear).
Global error of Euler?::$O(h)$.
Global error of RK4?::$O(h^4)$.
Double precision machine epsilon?::About $2.2\times10^{-16}$.
Gauss–Seidel converges for?::Diagonally dominant matrices.

## Theorems
#flashcards/oc/ch55/theorems
State the theorem: Convergence of Newton's method::If $f(r) = 0$, $f'(r) \ne 0$ and $f''$ is continuous, Newton's method converges quadratically for starting values close enough to $r$: $e_{n+1} \approx \dfrac{f''(r)}{2f'(r)}e_n^2$.
Proof idea: Convergence of Newton's method::Taylor expand $f(r) = 0$ about $x_n$ to second order and subtract the Newton step; what remains is the $e_n^2$ term.
State the theorem: Fixed-point (contraction) theorem::If $g$ maps $[a, b]$ into itself and $\lvert g'(x)\rvert \le K < 1$ there, then $x_{n+1} = g(x_n)$ converges to the unique fixed point for any start in $[a, b]$.
Proof idea: Fixed-point (contraction) theorem::By the mean value theorem $\lvert x_{n+1} - r\rvert \le K\lvert x_n - r\rvert$, so the error falls at least like $K^n$; two fixed points would contradict $K < 1$.
State the theorem: Error of the trapezium rule::On $[a, b]$ with $n$ strips of width $h$, the error is $-\dfrac{(b - a)h^2}{12}f''(\xi)$ for some $\xi$.
Proof idea: Error of the trapezium rule::For one strip, compare $f$ with its linear interpolant: the error integral is $\tfrac12\int f''(\eta)(x - x_0)(x - x_1)\,dx = -\tfrac{h^3}{12}f''$; add the $n$ strips.
State the theorem: Simpson's rule is exact for cubics::Simpson's rule integrates every polynomial of degree at most 3 exactly.
Proof idea: Simpson's rule is exact for cubics::It is exact for $1, x, x^2$ by construction, and for $x^3$ by odd symmetry about the midpoint; its error term involves $f^{(4)}$.
State the theorem: Lagrange interpolation error::If $p$ interpolates $f$ at $n + 1$ points, then $f(x) - p(x) = \dfrac{f^{(n+1)}(\xi)}{(n + 1)!}\prod_{i=0}^{n}(x - x_i)$.
Proof idea: Lagrange interpolation error::Fix $x$ and apply Rolle's theorem $n + 1$ times to $g(t) = f(t) - p(t) - C\prod(t - x_i)$, which has $n + 2$ zeros.

## Explain why
#flashcards/oc/ch55/why
Why does Newton's method roughly double the number of correct digits each step?::The error is squared each step: if $e_n \approx 10^{-k}$ then $e_{n+1} \approx C10^{-2k}$.
Why is partial pivoting used in Gaussian elimination?::Dividing by a tiny pivot creates huge multipliers that amplify rounding errors; choosing the largest pivot keeps multipliers at most 1.

## True or false
#flashcards/oc/ch55/truefalse
True or false: More interpolation points always reduces error.::False. Runge's phenomenon.
True or false: Bisection always converges if $f$ is continuous with a sign change.::True. The bracket halves.
True or false: A large condition number means the system is sensitive to errors.::True. Relative error can be amplified by $\kappa$.
True or false: Euler's method is exact for $y' = 2$.::True. The solution is linear.

## Quick questions
#flashcards/oc/ch55/mcq
Bisection on an interval of length 1 needs how many steps to get within $10^{-3}$?::$10$ ($2^{-10} < 10^{-3}$.)
Halving $h$ in RK4 reduces the global error by roughly a factor of::$16$ ($O(h^4)$.)

## Cause and effect
#flashcards/oc/ch55/cause
What does this lead to: Subtracting nearly equal numbers?::Loss of significant figures
What does this lead to: Halving $h$ in Euler's method?::Global error roughly halves
What does this lead to: High-degree equally spaced interpolation?::Oscillation near the ends
What does this lead to: Matrix is strictly diagonally dominant?::Jacobi and Gauss–Seidel converge

## Common mistakes
#flashcards/oc/ch55/mistakes
What is wrong with: "Newton's method converges quadratically from any start."::Only near a simple root; it can diverge from a poor start.
What is wrong with: "Local truncation error of Euler is the global error."::Local is $O(h^2)$; accumulated over $\frac1h$ steps the global error is $O(h)$.

## Sequences
#flashcards/oc/ch55/order
Put in order: Solving $A\mathbf x = \mathbf b$ by LU decomposition::Factorise $PA = LU$ with partial pivoting → Permute $\mathbf b$ to get $P\mathbf b$ → Solve $L\mathbf y = P\mathbf b$ by forward substitution → Solve $U\mathbf x = \mathbf y$ by back substitution → Reuse $L$ and $U$ for other right-hand sides

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
