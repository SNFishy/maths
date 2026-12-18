---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 1
page: "flashcards"
tags: ["oc/ch01", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] **Flashcards** [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Flashcards|2 ▶]]

# 1 · Flashcards

> [!lede]
> 66 flashcards for chapter 1. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch01/definitions
Define: Statement::A sentence that is either true or false.
Define: Proof::A logical argument that shows a statement is true in every case it covers.
Define: Implication::$P \Rightarrow Q$ means that whenever $P$ is true, $Q$ is true.
Define: If and only if::$P \Leftrightarrow Q$: each statement implies the other, so they are equivalent.
Define: Converse::The converse of $P \Rightarrow Q$ is $Q \Rightarrow P$; it need not be true.
Define: Proof by deduction::Starting from known facts and definitions and reasoning step by step to the result.
Define: Proof by exhaustion::Splitting into a finite set of cases that cover every possibility and proving each one.
Define: Counter-example::A single case that satisfies the conditions of a statement but not its conclusion, showing the statement is false.
Define: Proof by contradiction::Assuming the statement is false and deducing something impossible, so the statement must be true.
Define: Rational number::A number that can be written as $\frac ab$ with integers $a$ and $b$, $b \ne 0$.
Define: Irrational number::A real number that cannot be written as a fraction of two integers, such as $\sqrt 2$ or $\pi$.
Define: Prime number::An integer greater than 1 whose only positive factors are 1 and itself.

## Name the term
#flashcards/oc/ch01/terms
Which term means: A sentence that is either true or false.::Statement
Which term means: A logical argument that shows a statement is true in every case it covers.::Proof
Which term means: $P \Rightarrow Q$ means that whenever $P$ is true, $Q$ is true.::Implication
Which term means: $P \Leftrightarrow Q$: each statement implies the other, so they are equivalent.::If and only if
Which term means: The converse of $P \Rightarrow Q$ is $Q \Rightarrow P$; it need not be true.::Converse
Which term means: Starting from known facts and definitions and reasoning step by step to the result.::Proof by deduction
Which term means: Splitting into a finite set of cases that cover every possibility and proving each one.::Proof by exhaustion
Which term means: A single case that satisfies the conditions of a statement but not its conclusion, showing the statement is false.::Counter-example
Which term means: Assuming the statement is false and deducing something impossible, so the statement must be true.::Proof by contradiction
Which term means: A number that can be written as $\frac ab$ with integers $a$ and $b$, $b \ne 0$.::Rational number
Which term means: A real number that cannot be written as a fraction of two integers, such as $\sqrt 2$ or $\pi$.::Irrational number
Which term means: An integer greater than 1 whose only positive factors are 1 and itself.::Prime number

## Equations
#flashcards/oc/ch01/equations
Write the equation for: Even and odd integers::$\text{even} = 2n, \qquad \text{odd} = 2n + 1$
In $\text{even} = 2n, \qquad \text{odd} = 2n + 1$, what does each symbol mean?::$n$ is an integer.
When do you use: Even and odd integers?::Use these to write general numbers in proofs by deduction and exhaustion.
Write the equation for: Difference of two squares::$a^2 - b^2 = (a - b)(a + b)$
In $a^2 - b^2 = (a - b)(a + b)$, what does each symbol mean?::$a, b$ are any numbers.
When do you use: Difference of two squares?::Use it to factorise expressions such as $n^2 - 1 = (n-1)(n+1)$, a product of consecutive-but-one integers.
Write the equation for: Completed square::$x^2 + bx + c = \left(x + \tfrac b2\right)^2 + c - \tfrac{b^2}{4}$
In $x^2 + bx + c = \left(x + \tfrac b2\right)^2 + c - \tfrac{b^2}{4}$, what does each symbol mean?::$b, c$ are constants.
When do you use: Completed square?::Use it to prove an expression is always positive or always negative.

## Key facts
#flashcards/oc/ch01/facts
What is the only thing needed to disprove a general statement?::One counter-example.
How do you write two consecutive integers?::$n$ and $n + 1$.
In a proof by contradiction, what is the first line?::Assume the statement is false (assume the opposite).
What does a proof by exhaustion need?::A finite set of cases that between them cover every possibility.
Is $x^2 = 4 \Rightarrow x = 2$ true?::No: $x$ could be $-2$. The converse $x = 2 \Rightarrow x^2 = 4$ is true.
Why must a proof end with a statement in words?::It says what has been proved and usually earns the final mark.
What fact is used twice in proving $\sqrt2$ is irrational?::If $n^2$ is even then $n$ is even.
How do you show $f(x) > 0$ for all $x$ for a quadratic?::Complete the square: a square plus a positive constant.

## Explain why
#flashcards/oc/ch01/why
Why can checking many examples never prove a general statement?::Examples only show the statement is true in those cases. A general statement covers infinitely many cases, and there could be an unchecked case where it fails. A proof must cover every case at once, usually by working with a general algebraic number.
Why does the proof that $\sqrt 2$ is irrational assume $a$ and $b$ have no common factor?::Any fraction can be simplified to lowest terms, so this assumption loses nothing. The argument then shows both $a$ and $b$ are even, which contradicts having no common factor.
Why is starting from the result and reaching something true not a valid proof?::It shows the result implies a true statement, which is the converse direction. A false statement can imply a true one, so this proves nothing unless every step is reversible.

## True or false
#flashcards/oc/ch01/truefalse
True or false: One counter-example is enough to disprove a statement.::True. A general statement must hold in every case, so a single failure is enough.
True or false: Checking a statement for $n = 1$ to $1000$ proves it for all $n$.::False. It could fail for a larger $n$; you need a general argument.
True or false: $x > 3 \Rightarrow x^2 > 9$ is true.::True. If $x > 3$ then $x^2 > 9$. (The converse is false.)
True or false: The sum of two odd numbers is always odd.::False. $(2m+1) + (2n+1) = 2(m+n+1)$, which is even.
True or false: If $n^2$ is odd then $n$ is odd.::True. If $n$ were even, $n^2$ would be even.
True or false: A proof by contradiction starts by assuming the result is true.::False. It starts by assuming the result is false.
True or false: $\sqrt 4$ is irrational.::False. $\sqrt 4 = 2 = \frac21$, which is rational.
True or false: The product of a rational and an irrational number is always irrational.::False. $0 \times \sqrt 2 = 0$ is rational; it is true for non-zero rationals.

## Quick questions
#flashcards/oc/ch01/mcq
Which is a counter-example to "$n^2 + n + 41$ is prime for every positive integer $n$"?::$n = 40$ ($40^2 + 40 + 41 = 41^2$, not prime (and $n = 41$ fails too, but 40 is the smallest).)
Which connective makes "$x^2 = 25$ ___ $x = 5$" true?::$\Leftarrow$ ($x = 5$ implies $x^2 = 25$, but not the other way round.)
To prove "$n^3 - n$ is a multiple of 3 for every integer $n$" by exhaustion, which cases are enough?::$n = 3k, 3k+1, 3k+2$ (Every integer leaves remainder 0, 1 or 2 when divided by 3.)
How should a proof by contradiction that there are infinitely many primes begin?::Assume there are finitely many primes (You assume the opposite of what you want to prove.)

## Cause and effect
#flashcards/oc/ch01/cause
What does this lead to: A statement has one counter-example?::The statement is false
What does this lead to: $n^2$ is even?::$n$ is even
What does this lead to: An assumption leads to a contradiction?::The assumption is false
What does this lead to: A quadratic is a square plus a positive constant?::It is positive for every real $x$
What does this lead to: Every case of an exhaustive list is proved?::The statement is proved

## Common mistakes
#flashcards/oc/ch01/mistakes
What is wrong with: "Checking $n = 1, 2, 3, 4, 5$ proves $n^2 + n$ is even for all $n$."::Examples never prove a general statement; use $n = 2k$ and $n = 2k+1$ to cover every integer.
What is wrong with: "To disprove a statement you need several counter-examples."::One counter-example is enough.
What is wrong with: "$x^2 = 16 \Leftrightarrow x = 4$."::Only $x = 4 \Rightarrow x^2 = 16$; $x$ could also be $-4$.
What is wrong with: "In proof by contradiction you assume the result is true and check it works."::You assume the result is false and reach a contradiction.

## Sequences
#flashcards/oc/ch01/order
Put in order: Writing a proof by contradiction::Assume the statement is false → Write the assumption in algebra → Reason step by step from the assumption → Reach a statement that contradicts the assumption or a known fact → Conclude that the original statement is true

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
