---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 4
page: "flashcards"
tags: ["oc/ch04", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] **Flashcards** [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Flashcards|◀ 3]] [[05 Flashcards|5 ▶]]

# 4 · Flashcards

> [!lede]
> 42 flashcards for chapter 4. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch04/definitions
Define: Simultaneous equations::Two or more equations that must all be satisfied by the same values.
Define: Elimination::Removing a variable by adding or subtracting multiples of equations.
Define: Substitution::Replacing a variable using an expression from another equation.
Define: Tangent::A line that touches a curve at one point without crossing it there; substituting gives a repeated root.
Define: Critical values::The values where an inequality's expression equals zero; they split the number line into intervals.
Define: Region::The set of points in the plane satisfying one or more inequalities.
Define: Set notation::Writing a solution set, e.g. $\{x : x > 2\}$, with $\cup$ for "or" and $\cap$ for "and".

## Name the term
#flashcards/oc/ch04/terms
Which term means: Two or more equations that must all be satisfied by the same values.::Simultaneous equations
Which term means: Removing a variable by adding or subtracting multiples of equations.::Elimination
Which term means: Replacing a variable using an expression from another equation.::Substitution
Which term means: A line that touches a curve at one point without crossing it there; substituting gives a repeated root.::Tangent
Which term means: The values where an inequality's expression equals zero; they split the number line into intervals.::Critical values
Which term means: The set of points in the plane satisfying one or more inequalities.::Region
Which term means: Writing a solution set, e.g. $\{x : x > 2\}$, with $\cup$ for "or" and $\cap$ for "and".::Set notation

## Equations
#flashcards/oc/ch04/equations
Write the equation for: Reversing an inequality::$a < b \Rightarrow -a > -b$
In $a < b \Rightarrow -a > -b$, what does each symbol mean?::$a, b$ are real.
When do you use: Reversing an inequality?::Use it whenever you multiply or divide an inequality by a negative number.
Write the equation for: Tangency condition::$b^2 - 4ac = 0$
In $b^2 - 4ac = 0$, what does each symbol mean?::$ax^2 + bx + c = 0$ comes from substituting a line into a curve.
When do you use: Tangency condition?::Use it to find when a line is a tangent to a curve.

## Key facts
#flashcards/oc/ch04/facts
How do you solve a linear equation with a quadratic one?::Substitute the linear one into the quadratic.
Solve $x^2 < 9$.::$-3 < x < 3$.
Solve $x^2 > 9$.::$x < -3$ or $x > 3$.
What line style shows $y < 2x + 1$ on a graph?::A dashed line (the boundary is not included).
What happens to $<$ when you divide by $-2$?::It becomes $>$.
What does $\Delta < 0$ mean after substituting a line into a curve?::The line and curve don't meet.

## Explain why
#flashcards/oc/ch04/why
Why must the inequality sign reverse when multiplying by a negative number?::Multiplying by a negative reflects numbers through zero, so their order reverses. For example $2 < 5$ but $-2 > -5$.
Why is sketching the graph the safest way to solve a quadratic inequality?::The sketch shows where the curve is above or below the axis. This avoids sign errors and shows whether the answer is between the roots or outside them.

## True or false
#flashcards/oc/ch04/truefalse
True or false: $-2x > 6$ means $x > -3$.::False. Divide by $-2$ and reverse: $x < -3$.
True or false: The solution of $(x - 1)(x - 4) < 0$ is $1 < x < 4$.::True. The ∪ parabola is below the axis between the roots.
True or false: A solid boundary line means the line is included.::True. Solid for $\le$ and $\ge$.
True or false: A line and a circle can meet in three points.::False. Substitution gives a quadratic: at most two.

## Quick questions
#flashcards/oc/ch04/mcq
Solve $2x^2 - 5x - 3 \le 0$.::$-\frac12 \le x \le 3$ (Roots $-\frac12, 3$; ∪ shape is below the axis between them.)
The line $y = x + k$ is a tangent to $y = x^2 + 3x$. Find $k$.::$-1$ ($x^2 + 2x - k = 0$; $4 + 4k = 0$.)

## Cause and effect
#flashcards/oc/ch04/cause
What does this lead to: Multiplying an inequality by $-1$?::The inequality sign reverses
What does this lead to: Substituting a line into a curve gives $\Delta = 0$?::The line is a tangent
What does this lead to: A ∪ parabola and "$> 0$"?::The solution is outside the roots
What does this lead to: A ∪ parabola and "$< 0$"?::The solution is between the roots

## Common mistakes
#flashcards/oc/ch04/mistakes
What is wrong with: "$x^2 > 4 \Rightarrow x > \pm 2$."::The solution is $x < -2$ or $x > 2$.
What is wrong with: "$x^2 < 5x \Rightarrow x < 5$ (dividing by $x$)."::$x$ may be negative; solve $x(x - 5) < 0$ to get $0 < x < 5$.
What is wrong with: "$x < -1$ or $x > 4$ can be written $-1 > x > 4$."::That says $x$ is both less than $-1$ and greater than 4, which is impossible.

## Sequences
#flashcards/oc/ch04/order
Put in order: Solving a quadratic inequality::Rearrange so one side is zero → Find the critical values → Sketch the parabola → Read off the region above or below the axis → Write the answer in inequality or set notation

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
