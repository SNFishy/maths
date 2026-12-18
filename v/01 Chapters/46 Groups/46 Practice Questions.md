---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 46
page: "questions"
tags: ["oc/ch46", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] **Questions** [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Practice Questions|◀ 45]] [[47 Practice Questions|47 ▶]]

# 46 · Practice Questions

> [!lede]
> 21 questions for chapter 46

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 46})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 46-1
> Show that the set of $2\times2$ real matrices with determinant 1 is a group under multiplication. [4]
>
> > [!mine]- Mark scheme
> > - closed: $\det(AB) = \det A\det B = 1$ ✓
> > - associative as matrix multiplication ✓
> > - identity $I$ has det 1 ✓
> > - inverse exists with $\det A^{-1} = 1$ ✓
>
>
> ### Question 46-2
> Why does every element's order divide $|G|$? [2]
>
> > [!mine]- Model answer
> > The element generates a cyclic subgroup whose size equals its order, and by Lagrange that size divides $|G|$.
>
>
> ### Question 46-3
> Why are cosets all the same size? [2]
>
> > [!mine]- Model answer
> > The map $h \mapsto gh$ is a bijection from $H$ to $gH$ (left cancellation), so $|gH| = |H|$.
>
>
> ### Question 46-4
> True or false? Every cyclic group is abelian. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Powers of $g$ commute.
>
>
> ### Question 46-5
> True or false? Every abelian group is cyclic. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\mathbb Z_2\times\mathbb Z_2$.
>
>
> ### Question 46-6
> True or false? The identity of a group is unique. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** If $e$, $e'$ are identities then $e = ee' = e'$.
>
>
> ### Question 46-7
> True or false? $S_3$ is abelian. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $(1\,2)(1\,3) \ne (1\,3)(1\,2)$.
>
>
> ### Question 46-8
> Find the order of $3$ in the group $(\mathbb Z_{11}, +)$. [2]
>
> > [!mine]- Worked answer
> > Order $= \dfrac{n}{\gcd(a, n)} = \dfrac{11}{1}$
> > $= 11$
> > **Answer: $11$**
>
>
> ### Question 46-9
> Find the order of the permutation $\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 \\ 6 & 9 & 7 & 4 & 2 & 5 & 3 & 1 & 8 \end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > Cycles: (1 6 5 2 9 8) (3 7)
> > Order = lcm of cycle lengths $= 6$
> > **Answer: $6$**
>
>
> ### Question 46-10
> Find the sign ($+1$ or $-1$) of the permutation sending $1, \ldots, 8$ to $7, 2, 1, 8, 6, 3, 4, 5$. [2]
>
> > [!mine]- Worked answer
> > Number of inversions $= 14$
> > sign $= (-1)^{14} = 1$
> > **Answer: $1$**
>
>
> ### Question 46-11
> List every possible order of a subgroup of a group of order $30$. [2]
>
> > [!mine]- Worked answer
> > Lagrange: the order of a subgroup divides the order of the group.
> > Divisors of $30$: 1, 2, 3, 5, 6, 10, 15, 30
> > **Answer: $1, 2, 3, 5, 6, 10, 15, 30$**
>
>
> ### Question 46-12
> How many elements generate the cyclic group $\mathbb Z_{30}$? [2]
>
> > [!mine]- Worked answer
> > $a$ generates iff $\gcd(a, n) = 1$
> > $\varphi(30) = 8$
> > **Answer: $8$**
>
>
> ### Question 46-13
> Find the order of $5$ in the multiplicative group $U(8) = (\mathbb Z_{8}^\times, \times)$. [2]
>
> > [!mine]- Worked answer
> > Powers of $5$ mod $8$: 5, 1
> > Order $= 2$
> > **Answer: $2$**
>
>
> ### Question 46-14
> Find the order of $13$ in the group $(\mathbb Z_{21}, +)$. [2]
>
> > [!mine]- Worked answer
> > Order $= \dfrac{n}{\gcd(a, n)} = \dfrac{21}{1}$
> > $= 21$
> > **Answer: $21$**
>
>
> ### Question 46-15
> Find the order of the permutation $\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 \\ 1 & 2 & 6 & 5 & 3 & 4 & 7 \end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > Cycles: (3 6 4 5)
> > Order = lcm of cycle lengths $= 4$
> > **Answer: $4$**
>
>
> ### Question 46-16
> Find the sign ($+1$ or $-1$) of the permutation sending $1, \ldots, 7$ to $5, 7, 6, 1, 2, 4, 3$. [2]
>
> > [!mine]- Worked answer
> > Number of inversions $= 14$
> > sign $= (-1)^{14} = 1$
> > **Answer: $1$**
>
>
> ### Question 46-17
> List every possible order of a subgroup of a group of order $6$. [2]
>
> > [!mine]- Worked answer
> > Lagrange: the order of a subgroup divides the order of the group.
> > Divisors of $6$: 1, 2, 3, 6
> > **Answer: $1, 2, 3, 6$**
>
>
> ### Question 46-18
> How many elements generate the cyclic group $\mathbb Z_{36}$? [2]
>
> > [!mine]- Worked answer
> > $a$ generates iff $\gcd(a, n) = 1$
> > $\varphi(36) = 12$
> > **Answer: $12$**
>
>
> ### Question 46-19
> Find the order of $8$ in the multiplicative group $U(15) = (\mathbb Z_{15}^\times, \times)$. [2]
>
> > [!mine]- Worked answer
> > Powers of $8$ mod $15$: 8, 4, 2, 1
> > Order $= 4$
> > **Answer: $4$**
>
>
> ### Question 46-20
> Find the order of $6$ in the group $(\mathbb Z_{8}, +)$. [2]
>
> > [!mine]- Worked answer
> > Order $= \dfrac{n}{\gcd(a, n)} = \dfrac{8}{2}$
> > $= 4$
> > **Answer: $4$**
>
>
> ### Question 46-21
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
