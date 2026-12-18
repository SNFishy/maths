---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 1
page: "questions"
tags: ["oc/ch01", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] **Questions** [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Practice Questions|2 ▶]]

# 1 · Practice Questions

> [!lede]
> 27 questions for chapter 1

> [!about]- How this page works
> 15 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 1})
```

> [!list]- Show all 27 questions as one long list (for searching or printing)
> ### Question 1-1
> Prove that the sum of any three consecutive integers is a multiple of 3. [3]
>
> > [!mine]- Mark scheme
> > - Let the integers be $n$, $n+1$, $n+2$ ✓
> > - Sum $= 3n + 3$ ✓
> > - $= 3(n+1)$, which is a multiple of 3, so the result is proved ✓
>
>
> ### Question 1-2
> Prove that $n^2 - n$ is even for every integer $n$. [4]
>
> > [!mine]- Mark scheme
> > - Case $n$ even, $n = 2k$: $n^2 - n = 2k(2k - 1)$, even ✓
> > - Case $n$ odd, $n = 2k + 1$: $n^2 - n = (2k+1)(2k)$, even ✓
> > - Both cases shown with factor 2 visible ✓
> > - Every integer is even or odd, so $n^2 - n$ is always even ✓
>
>
> ### Question 1-3
> Prove by contradiction that $\sqrt 3$ is irrational. [5]
>
> > [!mine]- Mark scheme
> > - Assume $\sqrt3 = a/b$ in lowest terms ✓
> > - $a^2 = 3b^2$, so 3 divides $a^2$ and hence $a$ ✓
> > - $a = 3c$ gives $b^2 = 3c^2$, so 3 divides $b$ ✓
> > - 3 is a common factor, contradiction ✓
> > - So $\sqrt3$ is irrational ✓
>
>
> ### Question 1-4
> Show that the statement "$2n^2 + 11$ is prime for every positive integer $n$" is false. [2]
>
> > [!mine]- Mark scheme
> > - Correct counter-example, e.g. $n = 11$ ✓
> > - $2(121) + 11 = 253 = 11 \times 23$, not prime ✓
>
>
> ### Question 1-5
> Why can checking many examples never prove a general statement? [4]
>
> > [!mine]- Model answer
> > Examples only show the statement is true in those cases. A general statement covers infinitely many cases, and there could be an unchecked case where it fails. A proof must cover every case at once, usually by working with a general algebraic number.
>
>
> ### Question 1-6
> Why does the proof that $\sqrt 2$ is irrational assume $a$ and $b$ have no common factor? [4]
>
> > [!mine]- Model answer
> > Any fraction can be simplified to lowest terms, so this assumption loses nothing. The argument then shows both $a$ and $b$ are even, which contradicts having no common factor.
>
>
> ### Question 1-7
> Why is starting from the result and reaching something true not a valid proof? [3]
>
> > [!mine]- Model answer
> > It shows the result implies a true statement, which is the converse direction. A false statement can imply a true one, so this proves nothing unless every step is reversible.
>
>
> ### Question 1-8
> True or false? One counter-example is enough to disprove a statement. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A general statement must hold in every case, so a single failure is enough.
>
>
> ### Question 1-9
> True or false? Checking a statement for $n = 1$ to $1000$ proves it for all $n$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It could fail for a larger $n$; you need a general argument.
>
>
> ### Question 1-10
> True or false? $x > 3 \Rightarrow x^2 > 9$ is true. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** If $x > 3$ then $x^2 > 9$. (The converse is false.)
>
>
> ### Question 1-11
> True or false? The sum of two odd numbers is always odd. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $(2m+1) + (2n+1) = 2(m+n+1)$, which is even.
>
>
> ### Question 1-12
> True or false? If $n^2$ is odd then $n$ is odd. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** If $n$ were even, $n^2$ would be even.
>
>
> ### Question 1-13
> True or false? A proof by contradiction starts by assuming the result is true. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It starts by assuming the result is false.
>
>
> ### Question 1-14
> True or false? $\sqrt 4$ is irrational. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\sqrt 4 = 2 = \frac21$, which is rational.
>
>
> ### Question 1-15
> True or false? The product of a rational and an irrational number is always irrational. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $0 \times \sqrt 2 = 0$ is rational; it is true for non-zero rationals.
>
>
> ### Question 1-16
> A student claims that $n^{2} + 3 n + 7$ is prime for every positive integer $n$. Find the smallest positive integer $n$ that is a counterexample. [2]
>
> > [!mine]- Worked answer
> > Try $n = 1, 2, 3, \ldots$ in turn.
> > $n = 3$: $n^{2} + 3 n + 7 = 25 = 5^{2}$, which is not prime.
> > So $n = 3$ is the smallest counterexample.
> > **Answer: $3$**
>
>
> ### Question 1-17
> Find the largest integer that divides $n^{2} \left(n - 1\right) \left(n + 1\right)$ for every integer $n$. [3]
>
> > [!mine]- Worked answer
> > Try values: $n=2$ gives $12$, $n=3$ gives $72$, $n=4$ gives $240$.
> > The highest common factor of these is $12$.
> > Proof: among consecutive integers there is always a multiple of each prime factor of $12$, so $12$ always divides it.
> > **Answer: $12$**
>
>
> ### Question 1-18
> Find the sum of the first $10$ positive odd numbers. [2]
>
> > [!mine]- Worked answer
> > The first $n$ odd numbers sum to $n^2$.
> > $= 10^2$
> > $= 100$
> > **Answer: $100$**
>
>
> ### Question 1-19
> List every possible remainder when the square of an odd integer is divided by $3$. [2]
>
> > [!mine]- Worked answer
> > Write the integer as one of the odd cases modulo $3$ and square it.
> > The squares leave remainders $0, 1$ only.
> > **Answer: $0, 1$**
>
>
> ### Question 1-20
> A student claims that $n^{2} + n + 41$ is prime for every positive integer $n$. Find the smallest positive integer $n$ that is a counterexample. [2]
>
> > [!mine]- Worked answer
> > Try $n = 1, 2, 3, \ldots$ in turn.
> > $n = 40$: $n^{2} + n + 41 = 1681 = 41^{2}$, which is not prime.
> > So $n = 40$ is the smallest counterexample.
> > **Answer: $40$**
>
>
> ### Question 1-21
> Find the largest integer that divides $n \left(n - 1\right) \left(n + 1\right)$ for every integer $n$. [3]
>
> > [!mine]- Worked answer
> > Try values: $n=2$ gives $6$, $n=3$ gives $24$, $n=4$ gives $60$.
> > The highest common factor of these is $6$.
> > Proof: among consecutive integers there is always a multiple of each prime factor of $6$, so $6$ always divides it.
> > **Answer: $6$**
>
>
> ### Question 1-22
> Find the sum of the first $13$ positive odd numbers. [2]
>
> > [!mine]- Worked answer
> > The first $n$ odd numbers sum to $n^2$.
> > $= 13^2$
> > $= 169$
> > **Answer: $169$**
>
>
> ### Question 1-23
> List every possible remainder when the square of an odd integer is divided by $3$. [2]
>
> > [!mine]- Worked answer
> > Write the integer as one of the odd cases modulo $3$ and square it.
> > The squares leave remainders $0, 1$ only.
> > **Answer: $0, 1$**
>
>
> ### Question 1-24
> A student claims that $n^{2} - 3 n + 19$ is prime for every positive integer $n$. Find the smallest positive integer $n$ that is a counterexample. [2]
>
> > [!mine]- Worked answer
> > Try $n = 1, 2, 3, \ldots$ in turn.
> > $n = 18$: $n^{2} - 3 n + 19 = 289 = 17^{2}$, which is not prime.
> > So $n = 18$ is the smallest counterexample.
> > **Answer: $18$**
>
>
> ### Question 1-25
> Find the largest integer that divides $n^{2} \left(n - 1\right) \left(n + 1\right)$ for every integer $n$. [3]
>
> > [!mine]- Worked answer
> > Try values: $n=2$ gives $12$, $n=3$ gives $72$, $n=4$ gives $240$.
> > The highest common factor of these is $12$.
> > Proof: among consecutive integers there is always a multiple of each prime factor of $12$, so $12$ always divides it.
> > **Answer: $12$**
>
>
> ### Question 1-26
> Find the sum of the first $27$ positive odd numbers. [2]
>
> > [!mine]- Worked answer
> > The first $n$ odd numbers sum to $n^2$.
> > $= 27^2$
> > $= 729$
> > **Answer: $729$**
>
>
> ### Question 1-27
> List every possible remainder when the square of an odd integer is divided by $8$. [2]
>
> > [!mine]- Worked answer
> > Write the integer as one of the odd cases modulo $8$ and square it.
> > The squares leave remainders $1$ only.
> > **Answer: $1$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
