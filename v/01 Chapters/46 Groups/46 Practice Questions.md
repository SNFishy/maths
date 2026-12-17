---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 46
page: "questions"
tags: ["oc/ch46", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] **Questions** [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Practice Questions|◀ 45]] [[47 Practice Questions|47 ▶]]

# 46 · Practice Questions

> [!lede]
> 14 questions for chapter 46

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 46})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 46-1
> Find the order of $3$ in the group $(\mathbb Z_{11}, +)$. [2]
>
> > [!mine]- Worked answer
> > Order $= \dfrac{n}{\gcd(a, n)} = \dfrac{11}{1}$
> > $= 11$
> > **Answer: $11$**
>
>
> ### Question 46-2
> Find the order of the permutation $\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 \\ 6 & 9 & 7 & 4 & 2 & 5 & 3 & 1 & 8 \end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > Cycles: (1 6 5 2 9 8) (3 7)
> > Order = lcm of cycle lengths $= 6$
> > **Answer: $6$**
>
>
> ### Question 46-3
> Find the sign ($+1$ or $-1$) of the permutation sending $1, \ldots, 8$ to $7, 2, 1, 8, 6, 3, 4, 5$. [2]
>
> > [!mine]- Worked answer
> > Number of inversions $= 14$
> > sign $= (-1)^{14} = 1$
> > **Answer: $1$**
>
>
> ### Question 46-4
> List every possible order of a subgroup of a group of order $30$. [2]
>
> > [!mine]- Worked answer
> > Lagrange: the order of a subgroup divides the order of the group.
> > Divisors of $30$: 1, 2, 3, 5, 6, 10, 15, 30
> > **Answer: $1, 2, 3, 5, 6, 10, 15, 30$**
>
>
> ### Question 46-5
> How many elements generate the cyclic group $\mathbb Z_{30}$? [2]
>
> > [!mine]- Worked answer
> > $a$ generates iff $\gcd(a, n) = 1$
> > $\varphi(30) = 8$
> > **Answer: $8$**
>
>
> ### Question 46-6
> Find the order of $5$ in the multiplicative group $U(8) = (\mathbb Z_{8}^\times, \times)$. [2]
>
> > [!mine]- Worked answer
> > Powers of $5$ mod $8$: 5, 1
> > Order $= 2$
> > **Answer: $2$**
>
>
> ### Question 46-7
> Find the order of $13$ in the group $(\mathbb Z_{21}, +)$. [2]
>
> > [!mine]- Worked answer
> > Order $= \dfrac{n}{\gcd(a, n)} = \dfrac{21}{1}$
> > $= 21$
> > **Answer: $21$**
>
>
> ### Question 46-8
> Find the order of the permutation $\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 \\ 1 & 2 & 6 & 5 & 3 & 4 & 7 \end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > Cycles: (3 6 4 5)
> > Order = lcm of cycle lengths $= 4$
> > **Answer: $4$**
>
>
> ### Question 46-9
> Find the sign ($+1$ or $-1$) of the permutation sending $1, \ldots, 7$ to $5, 7, 6, 1, 2, 4, 3$. [2]
>
> > [!mine]- Worked answer
> > Number of inversions $= 14$
> > sign $= (-1)^{14} = 1$
> > **Answer: $1$**
>
>
> ### Question 46-10
> List every possible order of a subgroup of a group of order $6$. [2]
>
> > [!mine]- Worked answer
> > Lagrange: the order of a subgroup divides the order of the group.
> > Divisors of $6$: 1, 2, 3, 6
> > **Answer: $1, 2, 3, 6$**
>
>
> ### Question 46-11
> How many elements generate the cyclic group $\mathbb Z_{36}$? [2]
>
> > [!mine]- Worked answer
> > $a$ generates iff $\gcd(a, n) = 1$
> > $\varphi(36) = 12$
> > **Answer: $12$**
>
>
> ### Question 46-12
> Find the order of $8$ in the multiplicative group $U(15) = (\mathbb Z_{15}^\times, \times)$. [2]
>
> > [!mine]- Worked answer
> > Powers of $8$ mod $15$: 8, 4, 2, 1
> > Order $= 4$
> > **Answer: $4$**
>
>
> ### Question 46-13
> Find the order of $6$ in the group $(\mathbb Z_{8}, +)$. [2]
>
> > [!mine]- Worked answer
> > Order $= \dfrac{n}{\gcd(a, n)} = \dfrac{8}{2}$
> > $= 4$
> > **Answer: $4$**
>
>
> ### Question 46-14
> Find the order of the permutation $\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 \\ 3 & 5 & 9 & 6 & 8 & 1 & 7 & 2 & 4 \end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > Cycles: (1 3 9 4 6) (2 5 8)
> > Order = lcm of cycle lengths $= 15$
> > **Answer: $15$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
