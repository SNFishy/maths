---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "simple"
tags: ["oc/ch01", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] **Simple** [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Simple Notes|2 ▶]]

# 1 · Proof (simple)

> [!lede]
> Chapter 1 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

> [!oneline] In one sentence
> Prove a general statement with algebra (deduction), by checking every case (exhaustion) or by assuming it is false and reaching a contradiction; disprove one with a single counter-example.

## What this chapter is about
A proof is an argument that shows a statement is true **every** time, not just for the examples you happened to try. Checking $n = 1, 2, 3$ is evidence; a proof is a certainty. This chapter gives you four tools (deduction, exhaustion, counter-example and contradiction) and teaches you to write them so a reader can follow every step.

## The ideas in plain words
### 1.1 Statements and implication
A statement is something that is either true or false. "$P \Rightarrow Q$" means "if $P$ is true then $Q$ must be true". It does **not** say the reverse: "if it is raining then the ground is wet" is true, but a wet ground does not prove it rained. When both directions hold you write $P \Leftrightarrow Q$ ("if and only if").

### 1.2 Proof by deduction
Start from facts you know and move forwards one justified step at a time until you reach the statement. The trick is to write things in algebra: an even number is $2k$, an odd number is $2k + 1$, consecutive integers are $n$ and $n + 1$, a multiple of 3 is $3k$.

### 1.3 Proof by exhaustion
Split every possible case into a small number of groups and check each group. For example, every integer is either even or odd, so if a statement is true for $2k$ and for $2k + 1$ it is true for all integers.

### 1.4 Disproof by counter-example
To show a statement is **false** you only need one example where it fails. "All primes are odd" is false because $2$ is prime and even. One counter-example is enough; a hundred examples that work prove nothing.

### 1.5 Proof by contradiction
Assume the opposite of what you want, then show this leads to something impossible. Since the assumption caused the impossibility, it must be wrong, so the original statement is true. This is how we prove $\sqrt2$ is irrational and that there are infinitely many primes.

### 1.6 Writing proofs well
Say what you are assuming, define every letter, give a reason for each step, and finish with a clear conclusion sentence that repeats the statement.

## Worked example
> [!example] Prove that the sum of any three consecutive integers is a multiple of 3
> Let the integers be $n$, $n + 1$ and $n + 2$, where $n$ is an integer.
> Their sum is $n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$.
> Since $n + 1$ is an integer, the sum is $3$ times an integer, so it is a multiple of $3$. ∎

> [!example] Disprove: "$n^2 + n + 41$ is prime for every positive integer $n$"
> Try $n = 40$: $40^2 + 40 + 41 = 1681 = 41^2$, which is not prime. So the statement is false.

## How exams test it
- "Prove that…" with odd/even or consecutive integers: set up $2k$, $2k + 1$ and factorise at the end.
- "Show by counter-example that the statement is false": give one specific number and **show the working** that it fails.
- Proof by contradiction of irrationality or of infinitely many primes: learn the structure, examiners mark each stage.
- Marks are lost for a missing conclusion sentence, so always finish with one.

## Quick summary

### Logic (1.1)
- $P \Rightarrow Q$: if $P$ then $Q$. $\Leftrightarrow$: both ways ([[01 Definitions#If and only if|if and only if]]).
- The [[01 Definitions#Converse|converse]] of a true statement can be false.

### Methods of proof (1.2–1.5)
- [[01 Definitions#Proof by deduction|Deduction]]: write numbers algebraically ($2n$, $2n+1$) and simplify.
- [[01 Definitions#Proof by exhaustion|Exhaustion]]: cover all cases (odd/even, remainders mod 3).
- [[01 Definitions#Counter-example|Counter-example]]: one case kills a general claim.
- [[01 Definitions#Proof by contradiction|Contradiction]]: assume the opposite, reach something impossible.

### Common mistakes
- Using examples as a "proof" of a general statement.
- Forgetting the concluding sentence.
- Writing $\Leftrightarrow$ when only $\Rightarrow$ is true.

### Links to related chapters
- [[30 Simple Notes|30 · Induction, series and roots of polynomials]]: proof by induction, the fifth method.
- [[37 Simple Notes|37 · Logic, sets and proof]]: the university version, with quantifiers.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
