---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 31
page: "flashcards"
tags: ["oc/ch31", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] **Flashcards** [[31 Practice Questions|Questions]] [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Flashcards|◀ 30]] [[32 Flashcards|32 ▶]]

# 31 · Flashcards

> [!lede]
> 42 flashcards for chapter 31. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch31/definitions
Define: Scalar product::$\mathbf a\cdot\mathbf b = |\mathbf a||\mathbf b|\cos\theta = \sum a_ib_i$.
Define: Vector product::$\mathbf a\times\mathbf b$, a vector perpendicular to both with magnitude $|\mathbf a||\mathbf b|\sin\theta$.
Define: Direction vector::A vector parallel to a line.
Define: Normal vector::A vector perpendicular to a plane.
Define: Skew lines::Lines in 3D that are not parallel and do not intersect.
Define: Scalar triple product::$\mathbf a\cdot(\mathbf b\times\mathbf c)$, the signed volume of a parallelepiped.

## Name the term
#flashcards/oc/ch31/terms
Which term means: $\mathbf a\cdot\mathbf b = |\mathbf a||\mathbf b|\cos\theta = \sum a_ib_i$.::Scalar product
Which term means: $\mathbf a\times\mathbf b$, a vector perpendicular to both with magnitude $|\mathbf a||\mathbf b|\sin\theta$.::Vector product
Which term means: A vector parallel to a line.::Direction vector
Which term means: A vector perpendicular to a plane.::Normal vector
Which term means: Lines in 3D that are not parallel and do not intersect.::Skew lines
Which term means: $\mathbf a\cdot(\mathbf b\times\mathbf c)$, the signed volume of a parallelepiped.::Scalar triple product

## Equations
#flashcards/oc/ch31/equations
Write the equation for: Scalar product::$\mathbf a\cdot\mathbf b = |\mathbf a||\mathbf b|\cos\theta$
In $\mathbf a\cdot\mathbf b = |\mathbf a||\mathbf b|\cos\theta$, what does each symbol mean?::$\theta$ is the angle between them.
When do you use: Scalar product?::Use to find angles.
Write the equation for: Vector equation of a plane::$\mathbf r\cdot\mathbf n = \mathbf a\cdot\mathbf n$
In $\mathbf r\cdot\mathbf n = \mathbf a\cdot\mathbf n$, what does each symbol mean?::$\mathbf n$ is normal and $A$ lies in the plane.
When do you use: Vector equation of a plane?::Use to write planes.
Write the equation for: Point to plane distance::$D = \frac{|n_1x_0 + n_2y_0 + n_3z_0 - d|}{\sqrt{n_1^2 + n_2^2 + n_3^2}}$
In $D = \frac{|n_1x_0 + n_2y_0 + n_3z_0 - d|}{\sqrt{n_1^2 + n_2^2 + n_3^2}}$, what does each symbol mean?::the plane is $n_1x + n_2y + n_3z = d$.
When do you use: Point to plane distance?::Use for shortest distances.

## Key facts
#flashcards/oc/ch31/facts
$(1, 2, 3)\cdot(4, 0, -1)$?::1.
Perpendicular test?::$\mathbf a\cdot\mathbf b = 0$.
$\mathbf i\times\mathbf j$?::$\mathbf k$.
Normal of $3x - y + 2z = 7$?::$(3, -1, 2)$.
$|\mathbf a\times\mathbf b|$ means?::Area of the parallelogram.
Lines neither parallel nor meeting?::Skew.

## Explain why
#flashcards/oc/ch31/why
Why is the angle between a line and a plane $90° - \phi$, where $\phi$ is the angle to the normal?::The normal is perpendicular to the plane, so the line's angle to the plane and to the normal add to $90°$.
Why does $\mathbf a\times\mathbf b$ give a normal to a plane containing $\mathbf a$ and $\mathbf b$?::The cross product is perpendicular to both vectors, and hence to every combination of them, which is the whole plane's direction.

## True or false
#flashcards/oc/ch31/truefalse
True or false: $\mathbf a\times\mathbf b = \mathbf b\times\mathbf a$.::False. $\mathbf b\times\mathbf a = -\mathbf a\times\mathbf b$.
True or false: $\mathbf a\cdot\mathbf a = |\mathbf a|^2$.::True. Angle zero.
True or false: Two non-parallel lines in 3D must meet.::False. They may be skew.
True or false: Parallel vectors have zero cross product.::True. $\sin0 = 0$.

## Quick questions
#flashcards/oc/ch31/mcq
The angle between $(1, 0, 0)$ and $(1, 1, 0)$ is::$45°$ ($\cos\theta = \frac{1}{\sqrt2}$.)
$(1, 0, 0)\times(0, 0, 1) =$::$(0, -1, 0)$ ($\mathbf i\times\mathbf k = -\mathbf j$.)

## Cause and effect
#flashcards/oc/ch31/cause
What does this lead to: $\mathbf a\cdot\mathbf b = 0$?::The vectors are perpendicular
What does this lead to: $\mathbf a\times\mathbf b = \mathbf 0$?::The vectors are parallel
What does this lead to: $\mathbf a\cdot(\mathbf b\times\mathbf c) = 0$?::The three vectors are coplanar
What does this lead to: Two normals are parallel?::The planes are parallel

## Common mistakes
#flashcards/oc/ch31/mistakes
What is wrong with: "Angle between line and plane = angle between direction and normal."::Subtract from $90°$.
What is wrong with: "$|\mathbf a\times\mathbf b| = |\mathbf a||\mathbf b|\cos\theta$."::It is $\sin\theta$.

## Sequences
#flashcards/oc/ch31/order
Put in order: Deciding whether two lines intersect::Check whether the direction vectors are parallel → Set the position vectors equal → Solve two of the component equations for $\lambda$, $\mu$ → Check the third component → If consistent they meet; if not, they are skew

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
