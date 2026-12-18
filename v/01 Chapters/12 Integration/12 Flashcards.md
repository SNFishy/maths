---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 12
page: "flashcards"
tags: ["oc/ch12", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] **Flashcards** [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Flashcards|◀ 11]] [[13 Flashcards|13 ▶]]

# 12 · Flashcards

> [!lede]
> 40 flashcards for chapter 12. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch12/definitions
Define: Antiderivative::A function $F$ with $F'(x) = f(x)$.
Define: Indefinite integral::$\int f(x)\,dx = F(x) + c$, the family of all antiderivatives.
Define: Constant of integration::The arbitrary constant $c$ in an indefinite integral.
Define: Definite integral::$\int_a^b f(x)\,dx = F(b) - F(a)$.
Define: Fundamental theorem of calculus::Integration and differentiation are inverse processes; the definite integral of $f$ is the change in its antiderivative.

## Name the term
#flashcards/oc/ch12/terms
Which term means: A function $F$ with $F'(x) = f(x)$.::Antiderivative
Which term means: $\int f(x)\,dx = F(x) + c$, the family of all antiderivatives.::Indefinite integral
Which term means: The arbitrary constant $c$ in an indefinite integral.::Constant of integration
Which term means: $\int_a^b f(x)\,dx = F(b) - F(a)$.::Definite integral
Which term means: Integration and differentiation are inverse processes; the definite integral of $f$ is the change in its antiderivative.::Fundamental theorem of calculus

## Equations
#flashcards/oc/ch12/equations
Write the equation for: Integral of a power::$\int x^n\,dx = \frac{x^{n+1}}{n+1} + c$
In $\int x^n\,dx = \frac{x^{n+1}}{n+1} + c$, what does each symbol mean?::$n \ne -1$.
When do you use: Integral of a power?::Use it on every power term.
Write the equation for: Definite integral::$\int_a^b f(x)\,dx = F(b) - F(a)$
In $\int_a^b f(x)\,dx = F(b) - F(a)$, what does each symbol mean?::$F' = f$.
When do you use: Definite integral?::Use it to evaluate integrals with limits.
Write the equation for: Area between curves::$A = \int_a^b \big(g(x) - f(x)\big)\,dx$
In $A = \int_a^b \big(g(x) - f(x)\big)\,dx$, what does each symbol mean?::$g \ge f$ on $[a, b]$.
When do you use: Area between curves?::Use it for the region between two curves.

## Key facts
#flashcards/oc/ch12/facts
$\int x^4\,dx$?::$\frac{x^5}{5} + c$.
$\int \frac{1}{x^2}\,dx$?::$-\frac1x + c$.
$\int_0^1 3x^2\,dx$?::1.
$\int \sqrt x\,dx$?::$\frac23x^{3/2} + c$.
Area below the axis gives what sign?::Negative.
Why $+c$?::Constants differentiate to zero.

## Explain why
#flashcards/oc/ch12/why
Why can't you use $\frac{x^{n+1}}{n+1}$ when $n = -1$?::You would divide by zero. The integral of $x^{-1}$ is $\ln|x|$, which is not a power of $x$.
Why must you split an area at the roots?::Parts below the axis give negative integrals, which cancel parts above. Splitting and adding absolute values gives the true total area.

## True or false
#flashcards/oc/ch12/truefalse
True or false: $\int_a^b f\,dx$ is always the area between the curve and the axis.::False. Parts below the axis count negatively.
True or false: $\int_a^a f(x)\,dx = 0$.::True. $F(a) - F(a) = 0$.
True or false: $\int_a^b f\,dx = -\int_b^a f\,dx$.::True. Swapping limits changes the sign.
True or false: $\int x^{-1}\,dx = \frac{x^0}{0}$.::False. It is $\ln|x| + c$.

## Quick questions
#flashcards/oc/ch12/mcq
$\int (4x^3 - 2x)\,dx =$::$x^4 - x^2 + c$ (Raise powers and divide; include $c$.)
$\int_1^2 2x\,dx =$::$3$ ($[x^2]_1^2 = 4 - 1$.)

## Cause and effect
#flashcards/oc/ch12/cause
What does this lead to: A curve lies below the $x$-axis on $[a, b]$?::The integral is negative
What does this lead to: Integrating a gradient function?::A family of curves differing by $c$
What does this lead to: A known point on the curve?::The value of $c$ can be found
What does this lead to: Swapping the limits?::The sign of the integral changes

## Common mistakes
#flashcards/oc/ch12/mistakes
What is wrong with: "$\int 2x\,dx = x^2$."::Must include $+c$: $x^2 + c$.
What is wrong with: "$\int_0^3 f = F(0) - F(3)$."::It is $F(3) - F(0)$: top minus bottom.

## Sequences
#flashcards/oc/ch12/order
Put in order: Total area when a curve crosses the axis::Find where the curve meets the $x$-axis → Split the interval at those roots → Integrate over each piece → Take the absolute value of each → Add the pieces

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
