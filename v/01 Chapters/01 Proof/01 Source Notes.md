---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "source"
tags: ["oc/ch01", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> **Source** [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Source Notes|2 ▶]]

# 1 · Proof

> [!lede]
> The full notes for chapter 1, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 1 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

## Contents
[[#1.1 Statements, implication and equivalence|1.1]] · [[#1.2 Proof by deduction|1.2]] · [[#1.3 Proof by exhaustion|1.3]] · [[#1.4 Disproof by counter-example|1.4]] · [[#1.5 Proof by contradiction|1.5]] · [[#1.6 Writing proofs well|1.6]]

## 1.1 Statements, implication and equivalence

> [!sec]- Read 1.1
> A **statement** is a sentence that is either true or false. Proof is about showing which. Most results have the form "if $P$ then $Q$", written $P \Rightarrow Q$: whenever $P$ is true, $Q$ must be true too. The arrow points one way only. $x = 3 \Rightarrow x^2 = 9$ is true, but $x^2 = 9 \Rightarrow x = 3$ is false, because $x$ could be $-3$.
>
> When the implication works in both directions we write $P \Leftrightarrow Q$ and say $P$ is true **if and only if** $Q$ is true. $x^2 = 9 \Leftrightarrow x = 3$ or $x = -3$.
>
> The **converse** of $P \Rightarrow Q$ is $Q \Rightarrow P$. A statement can be true while its converse is false, so never assume the converse holds.
>
> > [!example] Choosing the arrow
> > $x > 2 \Rightarrow x^2 > 4$ is true. The converse $x^2 > 4 \Rightarrow x > 2$ is false: take $x = -3$. So the right connective is $\Rightarrow$, not $\Leftrightarrow$.


## 1.2 Proof by deduction

> [!sec]- Read 1.2
> In a **proof by deduction** you start from known facts or definitions and use algebra to reach the result, one justified step at a time. The key is to write general numbers algebraically:
> - an even number is $2n$ and an odd number is $2n + 1$, for an integer $n$;
> - consecutive integers are $n$ and $n + 1$;
> - a multiple of 3 is $3n$; a rational number is $\frac{a}{b}$ with integers $a, b$ and $b \ne 0$.
>
> > [!example] The sum of two odd numbers is even
> > Let the odd numbers be $2m + 1$ and $2n + 1$ for integers $m, n$. Then $(2m+1) + (2n+1) = 2(m + n + 1)$. Since $m + n + 1$ is an integer, the sum is a multiple of 2, so it is even. ∎
>
> Always finish with a sentence that says what has been shown, in words. That concluding statement usually carries a mark.
>
> > [!example] Completing the square in a proof
> > Prove $x^2 - 6x + 10 > 0$ for all real $x$. We have $x^2 - 6x + 10 = (x - 3)^2 + 1$. Since $(x-3)^2 \ge 0$, the expression is at least $1$, so it is always positive. ∎


## 1.3 Proof by exhaustion

> [!sec]- Read 1.3
> In a **proof by exhaustion** you split the situation into a finite number of cases that cover every possibility, then prove the result in each case.
>
> > [!example] $n^2 + n$ is even for every integer $n$
> > Case 1: $n$ even, $n = 2k$. Then $n^2 + n = 4k^2 + 2k = 2(2k^2 + k)$, even.
> > Case 2: $n$ odd, $n = 2k + 1$. Then $n^2 + n = (2k+1)(2k+2) = 2(2k+1)(k+1)$, even.
> > Every integer is even or odd, so $n^2 + n$ is always even. ∎
>
> Exhaustion is also how you check a claim about a small set, such as "every prime between 20 and 30 is one more or one less than a multiple of 6": list 23 and 29 and check both.


## 1.4 Disproof by counter-example

> [!sec]- Read 1.4
> To show a statement is false you need just one **counter-example**: a single case where the hypothesis holds but the conclusion fails. No amount of examples can prove a general statement, but one counter-example disproves it.
>
> > [!example] "$2^n - 1$ is prime for every prime $n$"
> > $n = 11$ is prime but $2^{11} - 1 = 2047 = 23 \times 89$. So the statement is false.
>
> State the counter-example clearly, show it satisfies the conditions and show the conclusion fails.


## 1.5 Proof by contradiction

> [!sec]- Read 1.5
> In a **proof by contradiction** you assume the statement is false, then reason until you reach something impossible. The assumption must have been wrong, so the statement is true.
>
> > [!example] $\sqrt 2$ is irrational
> > Suppose $\sqrt 2 = \frac{a}{b}$ with integers $a, b$ having no common factor. Then $a^2 = 2b^2$, so $a^2$ is even, so $a$ is even: $a = 2c$. Then $4c^2 = 2b^2$, so $b^2 = 2c^2$ and $b$ is even. Both $a$ and $b$ are even, contradicting "no common factor". So $\sqrt 2$ is irrational. ∎
>
> > [!example] There are infinitely many primes
> > Suppose there are only finitely many, $p_1, p_2, \ldots, p_k$. Let $N = p_1p_2\cdots p_k + 1$. Dividing $N$ by any $p_i$ leaves remainder 1, so no $p_i$ divides $N$. But $N > 1$ has a prime factor, which must be a prime not in the list. Contradiction. ∎
>
> The useful fact in both proofs is: if $n^2$ is even then $n$ is even (prove it by contrapositive: if $n$ is odd then $n^2$ is odd).


## 1.6 Writing proofs well

> [!sec]- Read 1.6
> - Define every letter ("let $n$ be an integer").
> - Use $\Rightarrow$ only where each step really implies the next.
> - Do not start from what you are trying to prove and work to something true: that proves the converse, if anything.
> - End with a conclusion in words.

## Key Terms

[[01 Definitions#Statement|statement]], [[01 Definitions#Proof|proof]], [[01 Definitions#Implication|implication]], [[01 Definitions#If and only if|if and only if]], [[01 Definitions#Converse|converse]], [[01 Definitions#Proof by deduction|proof by deduction]], [[01 Definitions#Proof by exhaustion|proof by exhaustion]], [[01 Definitions#Counter-example|counter-example]], [[01 Definitions#Proof by contradiction|proof by contradiction]], [[01 Definitions#Rational number|rational number]], [[01 Definitions#Irrational number|irrational number]], [[01 Definitions#Prime number|prime number]]

## Summary

A proof is a chain of logical steps from things you know to the result; A-level uses deduction, exhaustion, contradiction and counter-examples.

---
Worked problems are in [[01 Practice Questions]] and the chapter paper is [[01 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
