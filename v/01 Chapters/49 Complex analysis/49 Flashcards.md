---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 49
page: "flashcards"
tags: ["oc/ch49", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 49"]]})
```

> [!tabs]
> [[49 Source Notes|Source]] [[49 Simple Notes|Simple]] [[49 Derivations|Proofs]] **Flashcards** [[49 Practice Questions|Questions]] [[49 Exam Paper|Paper]] [[49 Definitions|Defs]] [[49 Equations|Eqns]] [[48 Flashcards|◀ 48]] [[50 Flashcards|50 ▶]]

# 49 · Flashcards

> [!lede]
> 60 flashcards for chapter 49. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch49/definitions
Define: Holomorphic::Complex differentiable at every point of an open set.
Define: Cauchy–Riemann equations::$u_x = v_y$ and $u_y = -v_x$ for $f = u + iv$.
Define: Harmonic function::A function satisfying Laplace's equation $u_{xx} + u_{yy} = 0$.
Define: Branch cut::A curve removed from the plane to make a multivalued function single-valued.
Define: Laurent series::A series $\sum_{n=-\infty}^\infty a_n(z - a)^n$ valid in an annulus.
Define: Pole::An isolated singularity with finitely many negative powers in the Laurent series.
Define: Residue::The coefficient $a_{-1}$ of $(z - a)^{-1}$ in the Laurent series.
Define: Residue theorem::$\oint_\gamma f = 2\pi i\sum\operatorname{Res}$ over singularities inside $\gamma$.
Define: Entire function::A function holomorphic on all of $\mathbb C$.

## Name the term
#flashcards/oc/ch49/terms
Which term means: Complex differentiable at every point of an open set.::Holomorphic
Which term means: $u_x = v_y$ and $u_y = -v_x$ for $f = u + iv$.::Cauchy–Riemann equations
Which term means: A function satisfying Laplace's equation $u_{xx} + u_{yy} = 0$.::Harmonic function
Which term means: A curve removed from the plane to make a multivalued function single-valued.::Branch cut
Which term means: A series $\sum_{n=-\infty}^\infty a_n(z - a)^n$ valid in an annulus.::Laurent series
Which term means: An isolated singularity with finitely many negative powers in the Laurent series.::Pole
Which term means: The coefficient $a_{-1}$ of $(z - a)^{-1}$ in the Laurent series.::Residue
Which term means: $\oint_\gamma f = 2\pi i\sum\operatorname{Res}$ over singularities inside $\gamma$.::Residue theorem
Which term means: A function holomorphic on all of $\mathbb C$.::Entire function

## Equations
#flashcards/oc/ch49/equations
Write the equation for: Cauchy–Riemann equations::$\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$
In $\frac{\partial u}{\partial x} = \frac{\partial v}{\partial y}, \qquad \frac{\partial u}{\partial y} = -\frac{\partial v}{\partial x}$, what does each symbol mean?::$f = u + iv$.
When do you use: Cauchy–Riemann equations?::Use to test holomorphy.
Write the equation for: Cauchy's integral formula::$f^{(n)}(a) = \frac{n!}{2\pi i}\oint_\gamma\frac{f(z)}{(z - a)^{n+1}}dz$
In $f^{(n)}(a) = \frac{n!}{2\pi i}\oint_\gamma\frac{f(z)}{(z - a)^{n+1}}dz$, what does each symbol mean?::$f$ is holomorphic inside and on $\gamma$, $a$ inside.
When do you use: Cauchy's integral formula?::Use to evaluate integrals and prove smoothness.
Write the equation for: Residue at a pole of order $m$::$\operatorname{Res}_{z=a}f = \frac{1}{(m - 1)!}\lim_{z\to a}\frac{d^{m-1}}{dz^{m-1}}\big[(z - a)^mf(z)\big]$
In $\operatorname{Res}_{z=a}f = \frac{1}{(m - 1)!}\lim_{z\to a}\frac{d^{m-1}}{dz^{m-1}}\big[(z - a)^mf(z)\big]$, what does each symbol mean?::$a$ is a pole of order $m$.
When do you use: Residue at a pole of order $m$?::Use to compute residues.

## Key facts
#flashcards/oc/ch49/facts
$\oint_{|z|=1}\frac{dz}{z}$?::$2\pi i$.
Is $\bar z$ holomorphic?::No.
Residue of $\frac{1}{z(z - 2)}$ at 0?::$-\frac12$.
Type of singularity of $\frac{\sin z}{z}$ at 0?::Removable.
Type of $e^{1/z}$ at 0?::Essential.
Liouville's theorem?::Bounded entire functions are constant.

## Theorems
#flashcards/oc/ch49/theorems
State the theorem: Cauchy–Riemann equations::If $f = u + iv$ is complex differentiable at $z_0$ then $u_x = v_y$ and $u_y = -v_x$ there. Conversely, if $u, v$ have continuous partials satisfying them, $f$ is differentiable.
Proof idea: Cauchy–Riemann equations::Compute $f'(z_0)$ as the limit along the real direction ($u_x + iv_x$) and along the imaginary direction ($v_y - iu_y$); the two must agree.
State the theorem: Cauchy's theorem::If $f$ is holomorphic on a simply connected domain $D$ and $\gamma$ is a closed contour in $D$, then $\oint_\gamma f(z)\,dz = 0$.
Proof idea: Cauchy's theorem::Write $\oint f\,dz = \oint (u\,dx - v\,dy) + i\oint(v\,dx + u\,dy)$, apply Green's theorem to each and use the Cauchy–Riemann equations to make both integrands zero (Goursat's proof removes the need for continuous $f'$).
State the theorem: Cauchy's integral formula::If $f$ is holomorphic inside and on a simple closed contour $\gamma$ and $a$ is inside, then $f(a) = \dfrac{1}{2\pi i}\oint_\gamma \dfrac{f(z)}{z - a}\,dz$.
Proof idea: Cauchy's integral formula::Shrink $\gamma$ to a small circle about $a$ (allowed by Cauchy's theorem). On it $f(z) \approx f(a)$ and $\oint \frac{dz}{z - a} = 2\pi i$; the error tends to $0$ by continuity.
State the theorem: Liouville's theorem::A bounded entire function is constant.
Proof idea: Liouville's theorem::By Cauchy's estimate $\lvert f'(a)\rvert \le M/R$ on a circle of radius $R$ about $a$; let $R \to \infty$ to get $f' \equiv 0$.
State the theorem: Residue theorem::If $f$ is holomorphic inside and on $\gamma$ except for isolated singularities $a_k$ inside, then $\oint_\gamma f\,dz = 2\pi i\sum_k \operatorname{Res}(f, a_k)$.
Proof idea: Residue theorem::Cut small circles round each singularity; by Cauchy's theorem the big contour integral equals the sum of the small ones, and on each small circle only the $\frac{c_{-1}}{z - a}$ term of the Laurent series survives, giving $2\pi i\,c_{-1}$.
State the theorem: Fundamental theorem of algebra (via Liouville)::Every non-constant complex polynomial has a root.
Proof idea: Fundamental theorem of algebra (via Liouville)::If $p$ had no root, $1/p$ would be entire, and $\lvert p(z)\rvert \to \infty$ makes $1/p$ bounded, so constant by Liouville: a contradiction.

## Explain why
#flashcards/oc/ch49/why
Why must the real part of a holomorphic function be harmonic?::From Cauchy–Riemann, $u_{xx} = v_{yx}$ and $u_{yy} = -v_{xy}$; mixed partials are equal so $u_{xx} + u_{yy} = 0$.
Why does Liouville imply the fundamental theorem of algebra?::If a non-constant polynomial $p$ had no root, $\frac1p$ would be entire and bounded (since $|p| \to \infty$), so constant: a contradiction.

## True or false
#flashcards/oc/ch49/truefalse
True or false: A holomorphic function on $\mathbb C$ that is bounded is constant.::True. Liouville.
True or false: $\oint_\gamma f = 0$ for every closed contour if $f$ has a pole somewhere.::False. Only if the pole is outside $\gamma$ (or residues sum to 0).
True or false: $e^z$ is periodic.::True. Period $2\pi i$.
True or false: Differentiable in the real sense implies holomorphic.::False. Cauchy–Riemann must also hold.

## Quick questions
#flashcards/oc/ch49/mcq
$\oint_{|z|=2}\frac{e^z}{z - 1}dz =$::$2\pi ie$ (Cauchy's integral formula with $f = e^z$, $a = 1$.)
Which is holomorphic on $\mathbb C$?::$z^2 + e^z$ (The others fail Cauchy–Riemann.)

## Cause and effect
#flashcards/oc/ch49/cause
What does this lead to: $f$ holomorphic inside and on $\gamma$?::$\oint_\gamma f = 0$
What does this lead to: $f$ is entire and bounded?::$f$ is constant
What does this lead to: Laurent series has infinitely many negative powers?::Essential singularity
What does this lead to: Cauchy–Riemann equations hold with continuous partials?::$f$ is holomorphic

## Common mistakes
#flashcards/oc/ch49/mistakes
What is wrong with: "Residue at a double pole is $\lim(z - a)f(z)$."::Use $\lim\frac{d}{dz}[(z - a)^2f(z)]$.
What is wrong with: "$\log z$ is a single-valued function on $\mathbb C\setminus\{0\}$."::It needs a branch cut.

## Sequences
#flashcards/oc/ch49/order
Put in order: Evaluating $\int_{-\infty}^\infty R(x)\,dx$ by residues::Extend to $R(z)$ and close the contour with a large semicircle → Show the semicircle integral tends to 0 → Find the poles in the upper half-plane → Compute their residues → Multiply the sum by $2\pi i$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
