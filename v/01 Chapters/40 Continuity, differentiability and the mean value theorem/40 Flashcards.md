---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 40
page: "flashcards"
tags: ["oc/ch40", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> [[40 Source Notes|Source]] [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] **Flashcards** [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Flashcards|◀ 39]] [[41 Flashcards|41 ▶]]

# 40 · Flashcards

> [!lede]
> 44 flashcards for chapter 40. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch40/definitions
Define: Continuous function::$f$ is continuous at $a$ if $\lim_{x\to a}f(x) = f(a)$.
Define: Intermediate value theorem::A continuous function on $[a, b]$ takes every value between $f(a)$ and $f(b)$.
Define: Extreme value theorem::A continuous function on a closed bounded interval attains a maximum and minimum.
Define: Differentiable::$f$ is differentiable at $a$ if $\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ exists.
Define: Rolle's theorem::If $f(a) = f(b)$ (with continuity and differentiability) then $f'(c) = 0$ for some $c \in (a, b)$.
Define: Mean value theorem::There is $c \in (a, b)$ with $f'(c) = \frac{f(b) - f(a)}{b - a}$.
Define: L'Hôpital's rule::For $\frac00$ or $\frac\infty\infty$ forms, $\lim\frac fg = \lim\frac{f'}{g'}$.

## Name the term
#flashcards/oc/ch40/terms
Which term means: $f$ is continuous at $a$ if $\lim_{x\to a}f(x) = f(a)$.::Continuous function
Which term means: A continuous function on $[a, b]$ takes every value between $f(a)$ and $f(b)$.::Intermediate value theorem
Which term means: A continuous function on a closed bounded interval attains a maximum and minimum.::Extreme value theorem
Which term means: $f$ is differentiable at $a$ if $\lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ exists.::Differentiable
Which term means: If $f(a) = f(b)$ (with continuity and differentiability) then $f'(c) = 0$ for some $c \in (a, b)$.::Rolle's theorem
Which term means: There is $c \in (a, b)$ with $f'(c) = \frac{f(b) - f(a)}{b - a}$.::Mean value theorem
Which term means: For $\frac00$ or $\frac\infty\infty$ forms, $\lim\frac fg = \lim\frac{f'}{g'}$.::L'Hôpital's rule

## Equations
#flashcards/oc/ch40/equations
Write the equation for: $\varepsilon$–$\delta$ continuity::$\forall\varepsilon > 0\ \exists\delta > 0:\ |x - a| < \delta \Rightarrow |f(x) - f(a)| < \varepsilon$
In $\forall\varepsilon > 0\ \exists\delta > 0:\ |x - a| < \delta \Rightarrow |f(x) - f(a)| < \varepsilon$, what does each symbol mean?::$\delta$ may depend on $\varepsilon$ and $a$.
When do you use: $\varepsilon$–$\delta$ continuity?::Use to prove continuity from scratch.
Write the equation for: Mean value theorem::$f'(c) = \frac{f(b) - f(a)}{b - a}$
In $f'(c) = \frac{f(b) - f(a)}{b - a}$, what does each symbol mean?::$c \in (a, b)$.
When do you use: Mean value theorem?::Use to bound differences and prove monotonicity.
Write the equation for: Taylor's theorem (Lagrange remainder)::$f(x) = \sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x - a)^k + \frac{f^{(n+1)}(\xi)}{(n + 1)!}(x - a)^{n+1}$
In $f(x) = \sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x - a)^k + \frac{f^{(n+1)}(\xi)}{(n + 1)!}(x - a)^{n+1}$, what does each symbol mean?::$\xi$ lies between $a$ and $x$.
When do you use: Taylor's theorem (Lagrange remainder)?::Use to bound approximation errors.

## Key facts
#flashcards/oc/ch40/facts
Is $|x|$ differentiable at 0?::No.
Differentiable ⇒ continuous?::Yes.
$\lim_{x\to0}\frac{\sin x}{x}$ by L'Hôpital?::$\frac{\cos0}{1} = 1$.
IVT needs?::Continuity on a closed interval.
MVT in words?::Some tangent is parallel to the chord.
$f' = 0$ on an interval means?::$f$ is constant.

## Explain why
#flashcards/oc/ch40/why
Why does differentiability imply continuity?::$f(a + h) - f(a) = h\cdot\frac{f(a + h) - f(a)}{h} \to 0\cdot f'(a) = 0$, so $f(a + h) \to f(a)$.
Why does $f' > 0$ on an interval mean $f$ is increasing?::For $x < y$ the MVT gives $f(y) - f(x) = f'(c)(y - x) > 0$.

## True or false
#flashcards/oc/ch40/truefalse
True or false: Every continuous function is differentiable.::False. $|x|$ at 0.
True or false: A continuous function on $(0, 1)$ must attain a maximum.::False. $\frac1x$ on $(0, 1)$, or $x$ itself, which never reaches 1.
True or false: The IVT guarantees a root of $x^3 - x - 1$ in $[1, 2]$.::True. Continuous with a sign change.
True or false: L'Hôpital applies to $\lim_{x\to0}\frac{\cos x}{x}$.::False. The form is $\frac10$, not $\frac00$.

## Quick questions
#flashcards/oc/ch40/mcq
$\lim_{x\to0}\frac{e^x - 1 - x}{x^2} =$::$\frac12$ (L'Hôpital twice: $\frac{e^x}{2}$.)
Which function satisfies the hypotheses of Rolle's theorem on $[-1, 1]$?::$x^2$ ($|x|$ is not differentiable at 0; $x^3$ has unequal end values.)

## Cause and effect
#flashcards/oc/ch40/cause
What does this lead to: $f$ continuous and changes sign on $[a, b]$?::$f$ has a root in $(a, b)$
What does this lead to: $f(a) = f(b)$ with $f$ differentiable?::$f'(c) = 0$ somewhere between
What does this lead to: $|f'| \le M$ on an interval?::$|f(x) - f(y)| \le M|x - y|$
What does this lead to: Limit of the form $\frac00$?::L'Hôpital's rule may be used

## Common mistakes
#flashcards/oc/ch40/mistakes
What is wrong with: "L'Hôpital: $\lim\frac fg = \lim\left(\frac fg\right)'$."::Differentiate top and bottom separately.
What is wrong with: "A continuous function on any interval attains its max."::Only on a closed bounded interval.

## Sequences
#flashcards/oc/ch40/order
Put in order: Proving a root exists and is unique::Check $f$ is continuous on $[a, b]$ → Show $f(a)$ and $f(b)$ have opposite signs → Apply the IVT to get a root → Show $f' > 0$ (or $< 0$) on the interval → Conclude $f$ is strictly monotone so the root is unique

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
