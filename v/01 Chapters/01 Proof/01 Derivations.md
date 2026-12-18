---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "derivations"
tags: ["oc/ch01", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] [[01 Simple Notes|Simple]] **Proofs** [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Derivations|2 ▶]]

# 1 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 1, step by step. Practise putting the steps in order in [[Build the Proof]].

## $\sqrt 2$ is irrational

> [!given] Start
> Suppose $\sqrt 2$ is rational.

1. Write $\sqrt 2 = \frac ab$ with integers $a, b$ with no common factor.
2. Square: $a^2 = 2b^2$, so $a^2$ is even and hence $a$ is even.
3. Write $a = 2c$; then $4c^2 = 2b^2$, so $b^2 = 2c^2$.
4. So $b^2$ is even and $b$ is even.
5. Both $a$ and $b$ are even: they have a common factor 2, a contradiction.

> [!result] Result
> $\sqrt 2$ is irrational.

## Infinitely many primes

> [!given] Start
> Suppose there are only finitely many primes $p_1, \ldots, p_k$.

1. Let $N = p_1p_2\cdots p_k + 1$.
2. Each $p_i$ divides $N - 1$, so dividing $N$ by $p_i$ leaves remainder 1.
3. So no $p_i$ divides $N$.
4. But $N > 1$ has at least one prime factor, which is not in the list.
5. This contradicts the list containing every prime.

> [!result] Result
> There are infinitely many primes.

## $n^3 - n$ is divisible by 6

> [!given] Start
> Let $n$ be any integer.

1. Factorise: $n^3 - n = n(n^2 - 1) = (n-1)n(n+1)$.
2. This is a product of three consecutive integers.
3. One of any two consecutive integers is even, so 2 divides it.
4. One of any three consecutive integers is a multiple of 3, so 3 divides it.
5. 2 and 3 are coprime, so 6 divides the product.

> [!result] Result
> $6 \mid n^3 - n$ for every integer $n$.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
