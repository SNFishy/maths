---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 51
page: "questions"
tags: ["oc/ch51", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 51"]]})
```

> [!tabs]
> [[51 Source Notes|Source]] [[51 Simple Notes|Simple]] [[51 Derivations|Proofs]] [[51 Flashcards|Flashcards]] **Questions** [[51 Exam Paper|Paper]] [[51 Definitions|Defs]] [[51 Equations|Eqns]] [[50 Practice Questions|◀ 50]] [[52 Practice Questions|52 ▶]]

# 51 · Practice Questions

> [!lede]
> 21 questions for chapter 51

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 51})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 51-1
> Find the inverse of 17 modulo 43. [3]
>
> > [!mine]- Mark scheme
> > - $43 = 2\cdot17 + 9$, $17 = 9 + 8$, $9 = 8 + 1$ ✓
> > - back-substitute: $1 = 2\cdot9 - 17 = 2\cdot43 - 5\cdot17$ ✓
> > - inverse $-5 \equiv 38$ ✓
>
>
> ### Question 51-2
> Why is a field always an integral domain? [2]
>
> > [!mine]- Model answer
> > If $ab = 0$ with $a \ne 0$, multiply by $a^{-1}$ to get $b = 0$, so there are no zero divisors.
>
>
> ### Question 51-3
> Why is $\mathbb Z_n$ not a field when $n$ is composite? [2]
>
> > [!mine]- Model answer
> > If $n = ab$ with $1 < a, b < n$ then $ab = 0$ in $\mathbb Z_n$, so $a$ is a zero divisor and can't be a unit.
>
>
> ### Question 51-4
> True or false? Every ideal is a subring containing 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** An ideal containing 1 is the whole ring.
>
>
> ### Question 51-5
> True or false? $\mathbb Z$ is a principal ideal domain. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Every ideal is $n\mathbb Z$.
>
>
> ### Question 51-6
> True or false? A finite integral domain is a field. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Multiplication by $a \ne 0$ is injective hence surjective.
>
>
> ### Question 51-7
> True or false? $M_2(\mathbb R)$ is an integral domain. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is non-commutative and has zero divisors.
>
>
> ### Question 51-8
> Solve $8x \equiv 8 \pmod{13}$, giving $x$ with $0 \le x < 13$. [2]
>
> > [!mine]- Worked answer
> > $8^{-1} \equiv 5 \pmod{13}$
> > $x \equiv 5\times8 \equiv 1$
> > **Answer: $1$**
>
>
> ### Question 51-9
> Find the smallest non-negative $x$ with $x \equiv 1 \pmod{5}$ and $x \equiv 5 \pmod{11}$. [3]
>
> > [!mine]- Worked answer
> > The moduli are coprime, so there is a unique solution mod 55.
> > $x = 16$
> > **Answer: $16$**
>
>
> ### Question 51-10
> Find the monic gcd of $x^{3} - 6 x^{2} + 11 x - 6$ and $x^{3} - 2 x^{2} - x + 2$ in $\mathbb Q[x]$. [3]
>
> > [!mine]- Worked answer
> > Euclidean algorithm for polynomials (or factorise).
> > $= x^{2} - 3 x + 2$
> > **Answer: $x^{2} - 3 x + 2$**
>
>
> ### Question 51-11
> How many non-zero zero divisors does $\mathbb Z_{14}$ have? [2]
>
> > [!mine]- Worked answer
> > Units: $\varphi(14) = 6$
> > Every non-zero non-unit in $\mathbb Z_n$ is a zero divisor.
> > $= 7$
> > **Answer: $7$**
>
>
> ### Question 51-12
> Is $x^{2} + x$ irreducible over $\mathbb F_{3}$? [2]
>
> > [!mine]- Worked answer
> > A quadratic is reducible iff it has a root. Roots in $\mathbb F_{3}$: 0, 2
> > So it is reducible.
> > **Answer: $\text{reducible}$**
>
>
> ### Question 51-13
> Solve $14x \equiv 11 \pmod{15}$, giving $x$ with $0 \le x < 15$. [2]
>
> > [!mine]- Worked answer
> > $14^{-1} \equiv 14 \pmod{15}$
> > $x \equiv 14\times11 \equiv 4$
> > **Answer: $4$**
>
>
> ### Question 51-14
> Find the smallest non-negative $x$ with $x \equiv 1 \pmod{3}$ and $x \equiv 4 \pmod{8}$. [3]
>
> > [!mine]- Worked answer
> > The moduli are coprime, so there is a unique solution mod 24.
> > $x = 4$
> > **Answer: $4$**
>
>
> ### Question 51-15
> Find the monic gcd of $x^{3} + 5 x^{2} + 4 x$ and $x^{3} + x^{2} - 16 x - 16$ in $\mathbb Q[x]$. [3]
>
> > [!mine]- Worked answer
> > Euclidean algorithm for polynomials (or factorise).
> > $= x^{2} + 5 x + 4$
> > **Answer: $x^{2} + 5 x + 4$**
>
>
> ### Question 51-16
> How many non-zero zero divisors does $\mathbb Z_{33}$ have? [2]
>
> > [!mine]- Worked answer
> > Units: $\varphi(33) = 20$
> > Every non-zero non-unit in $\mathbb Z_n$ is a zero divisor.
> > $= 12$
> > **Answer: $12$**
>
>
> ### Question 51-17
> An irreducible polynomial of degree $1$ over $\mathbb F_{2}$ defines a field $\mathbb F_{2}[x]/(f)$. How many elements does it have? [1]
>
> > [!mine]- Worked answer
> > $p^k = 2^{1} = 2$
> > **Answer: $2$**
>
>
> ### Question 51-18
> Solve $13x \equiv 11 \pmod{15}$, giving $x$ with $0 \le x < 15$. [2]
>
> > [!mine]- Worked answer
> > $13^{-1} \equiv 7 \pmod{15}$
> > $x \equiv 7\times11 \equiv 2$
> > **Answer: $2$**
>
>
> ### Question 51-19
> Find the smallest non-negative $x$ with $x \equiv 3 \pmod{7}$ and $x \equiv 7 \pmod{9}$. [3]
>
> > [!mine]- Worked answer
> > The moduli are coprime, so there is a unique solution mod 63.
> > $x = 52$
> > **Answer: $52$**
>
>
> ### Question 51-20
> Find the monic gcd of $x^{3} - 2 x^{2} - x + 2$ and $x^{3} - 4 x^{2} - x + 4$ in $\mathbb Q[x]$. [3]
>
> > [!mine]- Worked answer
> > Euclidean algorithm for polynomials (or factorise).
> > $= x^{2} - 1$
> > **Answer: $x^{2} - 1$**
>
>
> ### Question 51-21
> How many non-zero zero divisors does $\mathbb Z_{35}$ have? [2]
>
> > [!mine]- Worked answer
> > Units: $\varphi(35) = 24$
> > Every non-zero non-unit in $\mathbb Z_n$ is a zero divisor.
> > $= 10$
> > **Answer: $10$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
