---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 8
page: "flashcards"
tags: ["oc/ch08", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] **Flashcards** [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Flashcards|◀ 7]] [[09 Flashcards|9 ▶]]

# 8 · Flashcards

> [!lede]
> 33 flashcards for chapter 8. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch08/definitions
Define: Factorial::$n! = n \times (n-1) \times \cdots \times 1$, with $0! = 1$.
Define: Binomial coefficient::$\binom nr = \frac{n!}{r!(n-r)!}$, the number of ways to choose $r$ from $n$ and the coefficient in $(a+b)^n$.
Define: Pascal's triangle::A triangle of numbers where each entry is the sum of the two above; row $n$ gives the coefficients of $(a + b)^n$.
Define: General term::The term $\binom nr a^{n-r}b^r$ of the expansion of $(a + b)^n$.

## Name the term
#flashcards/oc/ch08/terms
Which term means: $n! = n \times (n-1) \times \cdots \times 1$, with $0! = 1$.::Factorial
Which term means: $\binom nr = \frac{n!}{r!(n-r)!}$, the number of ways to choose $r$ from $n$ and the coefficient in $(a+b)^n$.::Binomial coefficient
Which term means: A triangle of numbers where each entry is the sum of the two above; row $n$ gives the coefficients of $(a + b)^n$.::Pascal's triangle
Which term means: The term $\binom nr a^{n-r}b^r$ of the expansion of $(a + b)^n$.::General term

## Equations
#flashcards/oc/ch08/equations
Write the equation for: Binomial coefficient::$\binom nr = \frac{n!}{r!\,(n - r)!}$
In $\binom nr = \frac{n!}{r!\,(n - r)!}$, what does each symbol mean?::$0 \le r \le n$.
When do you use: Binomial coefficient?::Use it for coefficients and for counting choices.
Write the equation for: Binomial theorem::$(a + b)^n = \sum_{r=0}^{n}\binom nr a^{n-r}b^r$
In $(a + b)^n = \sum_{r=0}^{n}\binom nr a^{n-r}b^r$, what does each symbol mean?::$n$ is a positive integer.
When do you use: Binomial theorem?::Use it to expand brackets or find a single coefficient.

## Key facts
#flashcards/oc/ch08/facts
$\binom62 =$?::15.
How many terms are in $(a + b)^9$?::10.
Coefficient of $x^2$ in $(1 + x)^7$?::$\binom72 = 21$.
First three terms of $(1 - 2x)^5$?::$1 - 10x + 40x^2$.
What is $\binom n0$?::1.
Symmetry of binomial coefficients?::$\binom nr = \binom n{n-r}$.

## Explain why
#flashcards/oc/ch08/why
Why is $\binom nr$ the coefficient of $a^{n-r}b^r$?::Expanding $n$ brackets, each term picks $a$ or $b$ from every bracket. The terms with $r$ $b$'s correspond to choosing which $r$ brackets give $b$, and there are $\binom nr$ ways.
Why does the approximation $(1 + x)^n \approx 1 + nx$ need $x$ small?::The later terms contain $x^2, x^3, \ldots$, which are tiny when $x$ is small, so dropping them changes the value very little.

## True or false
#flashcards/oc/ch08/truefalse
True or false: $\binom{10}{3} = \binom{10}{7}$.::True. Choosing 3 to take is the same as choosing 7 to leave.
True or false: $(1 + x)^4 = 1 + 4x + 4x^2 + 4x^3 + x^4$.::False. Coefficients are 1, 4, 6, 4, 1.
True or false: The sum of the coefficients of $(1 + x)^n$ is $2^n$.::True. Put $x = 1$.
True or false: $0! = 0$.::False. $0! = 1$.

## Quick questions
#flashcards/oc/ch08/mcq
The coefficient of $x^2$ in $(3 + x)^4$ is::54 ($\binom42 3^2 = 54$.)
The constant term in $\left(x + \frac2x\right)^6$ is::160 ($r = 3$: $\binom63 2^3 = 160$.)

## Cause and effect
#flashcards/oc/ch08/cause
What does this lead to: The power of $b$ in a term is $r$?::The coefficient is $\binom nr$
What does this lead to: $x$ is small?::Higher powers can be neglected
What does this lead to: A negative term in the bracket?::Terms alternate in sign

## Common mistakes
#flashcards/oc/ch08/mistakes
What is wrong with: "The term in $x^3$ of $(1 + 2x)^5$ is $\binom53 2x^3$."::It is $\binom53(2x)^3 = 80x^3$.

## Sequences
#flashcards/oc/ch08/order
Put in order: Finding one coefficient::Write the general term $\binom nr a^{n-r}b^r$ → Choose $r$ to give the required power of $x$ → Substitute $a$ and $b$ including signs and coefficients → Evaluate the number

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
