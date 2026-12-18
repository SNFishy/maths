---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 48
page: "flashcards"
tags: ["oc/ch48", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> [[48 Source Notes|Source]] [[48 Simple Notes|Simple]] [[48 Derivations|Proofs]] **Flashcards** [[48 Practice Questions|Questions]] [[48 Exam Paper|Paper]] [[48 Definitions|Defs]] [[48 Equations|Eqns]] [[47 Flashcards|◀ 47]] [[49 Flashcards|49 ▶]]

# 48 · Flashcards

> [!lede]
> 60 flashcards for chapter 48. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch48/definitions
Define: Vector field::A function assigning a vector to each point of space.
Define: Divergence::$\nabla\cdot\mathbf F$, the net outflow per unit volume.
Define: Curl::$\nabla\times\mathbf F$, the local rotation of a vector field.
Define: Laplacian::$\nabla^2f = f_{xx} + f_{yy} + f_{zz}$.
Define: Line integral::$\int_C\mathbf F\cdot d\mathbf r$, the integral of a field along a curve.
Define: Conservative field::A field $\mathbf F = \nabla\phi$ for some potential $\phi$.
Define: Flux::$\iint_S\mathbf F\cdot d\mathbf S$, the flow of a field through a surface.
Define: Divergence theorem::The flux out of a closed surface equals the integral of the divergence over the enclosed volume.
Define: Stokes' theorem::The circulation around a closed curve equals the flux of the curl through a surface it bounds.

## Name the term
#flashcards/oc/ch48/terms
Which term means: A function assigning a vector to each point of space.::Vector field
Which term means: $\nabla\cdot\mathbf F$, the net outflow per unit volume.::Divergence
Which term means: $\nabla\times\mathbf F$, the local rotation of a vector field.::Curl
Which term means: $\nabla^2f = f_{xx} + f_{yy} + f_{zz}$.::Laplacian
Which term means: $\int_C\mathbf F\cdot d\mathbf r$, the integral of a field along a curve.::Line integral
Which term means: A field $\mathbf F = \nabla\phi$ for some potential $\phi$.::Conservative field
Which term means: $\iint_S\mathbf F\cdot d\mathbf S$, the flow of a field through a surface.::Flux
Which term means: The flux out of a closed surface equals the integral of the divergence over the enclosed volume.::Divergence theorem
Which term means: The circulation around a closed curve equals the flux of the curl through a surface it bounds.::Stokes' theorem

## Equations
#flashcards/oc/ch48/equations
Write the equation for: Green's theorem::$\oint_C P\,dx + Q\,dy = \iint_D\left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$
In $\oint_C P\,dx + Q\,dy = \iint_D\left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA$, what does each symbol mean?::$C$ bounds $D$ anticlockwise.
When do you use: Green's theorem?::Use for plane line integrals and areas.
Write the equation for: Stokes' theorem::$\oint_{\partial S}\mathbf F\cdot d\mathbf r = \iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$
In $\oint_{\partial S}\mathbf F\cdot d\mathbf r = \iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$, what does each symbol mean?::orientations agree by the right-hand rule.
When do you use: Stokes' theorem?::Use to swap circulation and curl flux.
Write the equation for: Divergence theorem::$\oiint_{\partial V}\mathbf F\cdot d\mathbf S = \iiint_V\nabla\cdot\mathbf F\,dV$
In $\oiint_{\partial V}\mathbf F\cdot d\mathbf S = \iiint_V\nabla\cdot\mathbf F\,dV$, what does each symbol mean?::$\partial V$ has outward normal.
When do you use: Divergence theorem?::Use to compute flux through closed surfaces.

## Key facts
#flashcards/oc/ch48/facts
$\nabla\cdot(x, y, z)$?::3.
$\nabla\times(-y, x, 0)$?::$(0, 0, 2)$.
curl grad $f$?::$\mathbf 0$.
div curl $\mathbf F$?::0.
Conservative field line integral depends on?::Only the endpoints.
Area by Green?::$\frac12\oint(x\,dy - y\,dx)$.

## Theorems
#flashcards/oc/ch48/theorems
State the theorem: Gradient theorem::If $\mathbf F = \nabla\phi$ on a region containing the curve $C$ from $A$ to $B$, then $\int_C \mathbf F\cdot d\mathbf r = \phi(B) - \phi(A)$.
Proof idea: Gradient theorem::Parametrise $C$ by $\mathbf r(t)$: the integrand is $\nabla\phi\cdot\mathbf r'(t) = \dfrac{d}{dt}\phi(\mathbf r(t))$, so the fundamental theorem of calculus finishes it.
State the theorem: Green's theorem::For a simple closed curve $C$ traversed anticlockwise bounding $R$: $\oint_C P\,dx + Q\,dy = \iint_R \left(\dfrac{\partial Q}{\partial x} - \dfrac{\partial P}{\partial y}\right) dA$.
Proof idea: Green's theorem::Prove it for regions that are both $x$-simple and $y$-simple: $-\iint P_y\,dA$ integrates in $y$ to the top minus bottom values of $P$, which is $\oint P\,dx$; similarly for $Q$. Glue general regions from such pieces; interior edges cancel.
State the theorem: Stokes' theorem::For an oriented surface $S$ with boundary curve $C$ (right-hand rule): $\oint_C \mathbf F\cdot d\mathbf r = \iint_S (\nabla\times\mathbf F)\cdot d\mathbf S$.
Proof idea: Stokes' theorem::Split $S$ into tiny patches; on each, Green's theorem in the tangent plane gives circulation = curl · area. Adding the patches, interior edges are traversed twice in opposite directions and cancel, leaving the boundary.
State the theorem: Divergence theorem::For a closed surface $S$ with outward normal enclosing $V$: $\iint_S \mathbf F\cdot d\mathbf S = \iiint_V \nabla\cdot\mathbf F\,dV$.
Proof idea: Divergence theorem::For a small box the net outward flux through opposite faces is $\dfrac{\partial F_1}{\partial x}\,dx\,dy\,dz$ and so on, so flux = div × volume. Sum over boxes: shared faces cancel.
State the theorem: Conservative field test::On a simply connected region, a $C^1$ field $\mathbf F$ is conservative if and only if $\nabla\times\mathbf F = \mathbf 0$.
Proof idea: Conservative field test::Conservative ⇒ $\nabla\times\nabla\phi = \mathbf 0$ by symmetry of second derivatives. Conversely, Stokes' theorem makes every closed loop integral zero, so $\phi(P) = \int_{P_0}^{P}\mathbf F\cdot d\mathbf r$ is well defined and $\nabla\phi = \mathbf F$.
State the theorem: Curl of a gradient, divergence of a curl::$\nabla\times(\nabla\phi) = \mathbf 0$ and $\nabla\cdot(\nabla\times\mathbf F) = 0$ for $C^2$ fields.
Proof idea: Curl of a gradient, divergence of a curl::Expand in components: every term is a mixed second partial minus the same partial in the other order, which cancel by Clairaut's theorem.

## Explain why
#flashcards/oc/ch48/why
Why is the line integral of a conservative field path-independent?::$\mathbf F\cdot d\mathbf r = \nabla\phi\cdot d\mathbf r = d\phi$, so the integral is $\phi(B) - \phi(A)$ whatever path joins them.
Why does the divergence theorem make sense physically?::Divergence is the source strength per unit volume; adding all the sources inside must give the total that flows out through the boundary.

## True or false
#flashcards/oc/ch48/truefalse
True or false: $\nabla\cdot\mathbf F$ is a vector.::False. It is a scalar.
True or false: A curl-free field on $\mathbb R^3$ is conservative.::True. $\mathbb R^3$ is simply connected.
True or false: Green's theorem is a special case of Stokes' theorem.::True. Take a flat surface in the $xy$-plane.
True or false: Line integrals don't depend on the orientation of the curve.::False. Reversing the curve changes the sign.

## Quick questions
#flashcards/oc/ch48/mcq
The flux of $\mathbf F = (x, y, z)$ out of the unit sphere is::$4\pi$ ($\nabla\cdot\mathbf F = 3$; $3\times\frac43\pi$.)
Which field is conservative on $\mathbb R^2$?::$(2x, 2y)$ (It is $\nabla(x^2 + y^2)$.)

## Cause and effect
#flashcards/oc/ch48/cause
What does this lead to: $\mathbf F = \nabla\phi$?::Line integrals depend only on endpoints
What does this lead to: $\nabla\cdot\mathbf F = 0$ everywhere?::Net flux through any closed surface is zero
What does this lead to: $\nabla\times\mathbf F = \mathbf 0$ on a simply connected region?::$\mathbf F$ is conservative
What does this lead to: Reversing the direction of a curve?::The line integral changes sign

## Common mistakes
#flashcards/oc/ch48/mistakes
What is wrong with: "$\nabla\times\mathbf F = \mathbf 0$ on $\mathbb R^2\setminus\{0\}$ so $\mathbf F$ is conservative."::The region has a hole; e.g. $\frac{(-y, x)}{x^2 + y^2}$ is curl-free but not conservative.
What is wrong with: "Using inward normals in the divergence theorem."::The normal must point outward.

## Sequences
#flashcards/oc/ch48/order
Put in order: Evaluating a line integral directly::Parametrise the curve as $\mathbf r(t)$, $a \le t \le b$ → Compute $\mathbf r'(t)$ → Substitute $\mathbf r(t)$ into $\mathbf F$ → Form the dot product $\mathbf F\cdot\mathbf r'$ → Integrate from $a$ to $b$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
