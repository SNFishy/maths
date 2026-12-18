---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "source"
tags: ["oc/ch01", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> **Source** [[01 Simple Notes|Simple]] [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Source Notes|2 ▶]]

# 1 · Proof

> [!lede]
> The full notes for chapter 1, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 1 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 7 (proof); Siklos, *Advanced Problems in Mathematics*, the early STEP problems on proof and the "how to do mathematics" advice in the introduction.; Hammack, *Book of Proof* (3rd ed.), chapters 4 (direct proof), 5 (contrapositive) and 6 (contradiction)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

## Contents
[[#1.1 Statements, implication and equivalence|1.1]] · [[#1.2 Proof by deduction|1.2]] · [[#1.3 Proof by exhaustion|1.3]] · [[#1.4 Disproof by counter-example|1.4]] · [[#1.5 Proof by contradiction|1.5]] · [[#1.6 Writing proofs well|1.6]] · [[#1.7 Choosing a method (after *Book of Proof*)|1.7]]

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
>
> **Why the words matter.** A *statement* is a sentence that is either true or false: "$7$ is prime" is a statement, "$x > 3$" is not (until we know $x$). An *implication* $P \Rightarrow Q$ says "whenever $P$ is true, $Q$ is true". It says nothing about what happens when $P$ is false, which is why "if $n$ is a multiple of $4$ then $n$ is even" is true even though $6$ is even and not a multiple of $4$.
>
> - The **converse** of $P \Rightarrow Q$ is $Q \Rightarrow P$. It is a different statement and may be false.
> - The **contrapositive** is $\lnot Q \Rightarrow \lnot P$. It is *always* equivalent to the original, so proving it is a legitimate way to prove $P \Rightarrow Q$.
> - $P \Leftrightarrow Q$ ("if and only if", "iff") means both directions hold, so a proof needs two halves.
>
> > [!example] Necessary or sufficient?
> > "$x = 2$" is **sufficient** for "$x^2 = 4$" ($x = 2 \Rightarrow x^2 = 4$) but not **necessary** ($x = -2$ also works). "$x^2 = 4$" is necessary for "$x = 2$". Writing $x^2 = 4 \Leftrightarrow x = 2$ would be wrong; the correct statement is $x^2 = 4 \Leftrightarrow x = \pm 2$.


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
>
> A proof by deduction starts from things known to be true (definitions, algebra, earlier results) and moves by valid steps to the conclusion. The key move is to **translate words into algebra**: an even number is $2k$, an odd number is $2k + 1$, consecutive integers are $n$ and $n + 1$, a multiple of $3$ is $3k$, a rational number is $\frac pq$ with $q \ne 0$.
>
> > [!example] The sum of three consecutive integers is a multiple of 3
> > Let the integers be $n - 1$, $n$, $n + 1$. Their sum is $3n$, which is $3 \times$ an integer, so it is a multiple of $3$. ∎
> > Choosing the middle one as $n$ made the algebra symmetric. That choice is worth looking for.
>
> > [!example] $n^3 - n$ is always divisible by 6
> > $n^3 - n = (n - 1)n(n + 1)$, a product of three consecutive integers. Among any two consecutive integers one is even, and among any three one is a multiple of $3$. So the product is divisible by $2$ and by $3$, hence by $6$ (as $2$ and $3$ share no factor). ∎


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
>
> Exhaustion splits the problem into a **finite** number of cases that together cover everything, and checks each one. Common splits: even/odd; the remainders $0, 1, 2$ on division by $3$; positive/zero/negative.
>
> > [!example] Every square number is of the form $3k$ or $3k + 1$
> > Every integer is $3m$, $3m + 1$ or $3m + 2$.
> > - $(3m)^2 = 9m^2 = 3(3m^2)$
> > - $(3m + 1)^2 = 9m^2 + 6m + 1 = 3(3m^2 + 2m) + 1$
> > - $(3m + 2)^2 = 9m^2 + 12m + 4 = 3(3m^2 + 4m + 1) + 1$
> > So no square leaves remainder $2$ on division by $3$. ∎
>
> Checking every case is only a proof when the cases are finite and complete. "It works for $n = 1, 2, \dots, 10$" proves nothing about $n = 11$.


## 1.4 Disproof by counter-example

> [!sec]- Read 1.4
> To show a statement is false you need just one **counter-example**: a single case where the hypothesis holds but the conclusion fails. No amount of examples can prove a general statement, but one counter-example disproves it.
>
> > [!example] "$2^n - 1$ is prime for every prime $n$"
> > $n = 11$ is prime but $2^{11} - 1 = 2047 = 23 \times 89$. So the statement is false.
>
> State the counter-example clearly, show it satisfies the conditions and show the conclusion fails.
>
> One counter-example is enough to destroy a universal claim ("for all $n$, ..."). Choose it to be as simple as possible and *show* that it fails, with numbers.
>
> > [!example] "$n^2 + n + 41$ is prime for every positive integer $n$"
> > It holds for $n = 1, \dots, 39$, which is why it is so tempting. But $n = 41$ gives $41^2 + 41 + 41 = 41 \times 43$, which is not prime. Lots of supporting cases never prove a general statement.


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
>
> To prove $P$ by contradiction, assume $\lnot P$ and deduce something impossible. Two classic patterns:
>
> > [!example] $\sqrt 2$ is irrational
> > Suppose $\sqrt 2 = \frac ab$ with $a, b$ integers with no common factor. Then $a^2 = 2b^2$, so $a^2$ is even, so $a$ is even (an odd number squared is odd). Write $a = 2c$: $4c^2 = 2b^2$, so $b^2 = 2c^2$ and $b$ is even too. Now $a$ and $b$ share the factor $2$: contradiction. ∎
>
> > [!example] There are infinitely many primes
> > Suppose there are only finitely many, $p_1, \dots, p_k$. Let $N = p_1p_2\cdots p_k + 1$. Dividing $N$ by any $p_i$ leaves remainder $1$, so no $p_i$ divides $N$. But $N > 1$ has a prime factor, which must be a prime not on the list: contradiction. ∎
> > Note that $N$ itself need not be prime ($2\cdot3\cdot5\cdot7\cdot11\cdot13 + 1 = 30031 = 59 \times 509$).


## 1.6 Writing proofs well

> [!sec]- Read 1.6
> - Define every letter ("let $n$ be an integer").
> - Use $\Rightarrow$ only where each step really implies the next.
> - Do not start from what you are trying to prove and work to something true: that proves the converse, if anything.
> - End with a conclusion in words.
>
> A good proof can be read by someone else without guessing. Define every letter ("let $n$ be an integer"), say which method you are using, write in full sentences with $\Rightarrow$ only where you mean "implies", and finish with a concluding sentence that repeats the claim. Watch out for:
> - **Working backwards** from what you want to prove. Starting with $a^2 + b^2 \ge 2ab$ and reaching $(a - b)^2 \ge 0$ is fine as rough work, but the written proof must run the other way, or every step must be reversible ($\Leftrightarrow$).
> - **Dividing by something that could be zero**, or squaring both sides of an inequality whose sides might be negative.
>
> > [!example] Prove that $a^2 + b^2 \ge 2ab$ for all real $a, b$
> > For all real $a, b$, $(a - b)^2 \ge 0$, since a square is never negative. Expanding, $a^2 - 2ab + b^2 \ge 0$, so $a^2 + b^2 \ge 2ab$, with equality exactly when $a = b$. ∎


## 1.7 Choosing a method (after *Book of Proof*)

> [!sec]- Read 1.7
> Hammack's advice is to decide the method **before** you start writing, by looking at the shape of the statement.
>
> - **Direct proof** of $P \Rightarrow Q$: assume $P$, use definitions, arrive at $Q$. Best when $P$ gives you something to work with, such as "$n$ is odd", which you can rewrite as $n = 2k + 1$.
> - **Contrapositive**: prove $\lnot Q \Rightarrow \lnot P$ instead. It is logically the same statement. Use it when $\lnot Q$ is easier to work with than $P$, typically when $Q$ says something *is not* true ("$n$ is not divisible by 3") or when $P$ involves a square or product.
> - **Contradiction**: assume the statement is false and reach something impossible. Use it for statements with no obvious "if" part, like "$\sqrt2$ is irrational" or "there are infinitely many primes".
>
> The most useful habit from the book: **write the definitions out in symbols before you start.** "Even" means $n = 2k$ for some integer $k$; "$a \mid b$" means $b = ak$ for some integer $k$. Most short proofs are just definitions joined together.
>
> > [!example] Contrapositive: if $n^2$ is even then $n$ is even
> > A direct proof stalls, because $n^2 = 2k$ tells you nothing obvious about $n$. The contrapositive is "if $n$ is odd then $n^2$ is odd". Let $n = 2k + 1$. Then $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, which is odd. Since the contrapositive is true, so is the original. ∎
>
> > [!example] Direct proof with divisibility: if $a \mid b$ and $b \mid c$ then $a \mid c$
> > Write out the definitions: $b = ak$ and $c = bm$ for integers $k, m$. Then $c = (ak)m = a(km)$, and $km$ is an integer, so $a \mid c$. ∎
>
> > [!example] Contradiction: no integers $a, b$ satisfy $18a + 6b = 1$
> > Suppose they did. The left side is $6(3a + b)$, a multiple of $6$, but $1$ is not a multiple of $6$. Contradiction, so no such integers exist. ∎

## Key Terms

[[01 Definitions#Statement|statement]], [[01 Definitions#Proof|proof]], [[01 Definitions#Implication|implication]], [[01 Definitions#If and only if|if and only if]], [[01 Definitions#Converse|converse]], [[01 Definitions#Proof by deduction|proof by deduction]], [[01 Definitions#Proof by exhaustion|proof by exhaustion]], [[01 Definitions#Counter-example|counter-example]], [[01 Definitions#Proof by contradiction|proof by contradiction]], [[01 Definitions#Rational number|rational number]], [[01 Definitions#Irrational number|irrational number]], [[01 Definitions#Prime number|prime number]]

## Summary

A proof is a chain of logical steps from things you know to the result; A-level uses deduction, exhaustion, contradiction and counter-examples.

---
Worked problems are in [[01 Practice Questions]] and the chapter paper is [[01 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
