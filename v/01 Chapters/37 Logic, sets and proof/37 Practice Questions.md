---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 37
page: "questions"
tags: ["oc/ch37", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] **Questions** [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Practice Questions|◀ 36]] [[38 Practice Questions|38 ▶]]

# 37 · Practice Questions

> [!lede]
> 21 questions for chapter 37

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 37})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 37-1
> Prove that $f: \mathbb R \to \mathbb R$, $f(x) = 3x - 7$ is a bijection. [4]
>
> > [!mine]- Mark scheme
> > - injective: $3a - 7 = 3b - 7 \Rightarrow a = b$ ✓
> > - surjective: for $y$, take $x = \frac{y + 7}{3}$ ✓
> > - then $f(x) = y$ ✓
> > - so bijective ✓
>
>
> ### Question 37-2
> Why is a statement equivalent to its contrapositive? [2]
>
> > [!mine]- Model answer
> > Both are false in exactly the same case: $P$ true and $Q$ false.
>
>
> ### Question 37-3
> Why is $\mathbb R$ uncountable? [2]
>
> > [!mine]- Model answer
> > Any list of reals in $(0, 1)$ misses the number whose $n$th decimal digit differs from the $n$th digit of the $n$th number (Cantor's diagonal argument).
>
>
> ### Question 37-4
> True or false? $P \Rightarrow Q$ is true whenever $P$ is false. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A false hypothesis makes the implication vacuously true.
>
>
> ### Question 37-5
> True or false? $\forall x\,\exists y$ and $\exists y\,\forall x$ mean the same. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Order matters.
>
>
> ### Question 37-6
> True or false? A bijection has an inverse function. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each output has exactly one input.
>
>
> ### Question 37-7
> True or false? $\emptyset \subseteq A$ for every set $A$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Vacuously.
>
>
> ### Question 37-8
> $|A| = 33$, $|B| = 74$ and $|A \cap B| = 7$. Find $|A \setminus B|$. [1]
>
> > [!mine]- Worked answer
> > $|A\setminus B| = |A| - |A\cap B|$
> > $= 26$
> > **Answer: $26$**
>
>
> ### Question 37-9
> How many relations are there on a set of size $5$? [1]
>
> > [!mine]- Worked answer
> > Subsets of $A\times A$: $2^{m^2}$
> > $= 33554432$
> > **Answer: $33554432$**
>
>
> ### Question 37-10
> Use Euclid's algorithm to find $\gcd(161, 851)$. [2]
>
> > [!mine]- Worked answer
> > Repeatedly replace the larger number by its remainder on division by the smaller.
> > $\gcd = 23$
> > **Answer: $23$**
>
>
> ### Question 37-11
> Find the inverse of $7$ modulo $13$ (an integer from $1$ to $12$). [2]
>
> > [!mine]- Worked answer
> > Use the extended Euclidean algorithm (or trial).
> > $7\times 2 = 14 \equiv 1 \pmod{13}$
> > **Answer: $2$**
>
>
> ### Question 37-12
> In how many of the four rows of its truth table is $P \Leftrightarrow Q$ true? [1]
>
> > [!mine]- Worked answer
> > Work through the rows TT, TF, FT, FF.
> > $= 2$
> > **Answer: $2$**
>
>
> ### Question 37-13
> $|A| = 77$, $|B| = 59$ and $|A \cap B| = 11$. Find $|A \setminus B|$. [1]
>
> > [!mine]- Worked answer
> > $|A\setminus B| = |A| - |A\cap B|$
> > $= 66$
> > **Answer: $66$**
>
>
> ### Question 37-14
> How many subsets does a set with $2$ elements have? [1]
>
> > [!mine]- Worked answer
> > $|\mathcal P(A)| = 2^{|A|}$
> > $= 4$
> > **Answer: $4$**
>
>
> ### Question 37-15
> Use Euclid's algorithm to find $\gcd(240, 96)$. [2]
>
> > [!mine]- Worked answer
> > Repeatedly replace the larger number by its remainder on division by the smaller.
> > $\gcd = 48$
> > **Answer: $48$**
>
>
> ### Question 37-16
> Find the inverse of $3$ modulo $13$ (an integer from $1$ to $12$). [2]
>
> > [!mine]- Worked answer
> > Use the extended Euclidean algorithm (or trial).
> > $3\times 9 = 27 \equiv 1 \pmod{13}$
> > **Answer: $9$**
>
>
> ### Question 37-17
> In how many of the four rows of its truth table is $\neg(P \vee Q)$ true? [1]
>
> > [!mine]- Worked answer
> > Work through the rows TT, TF, FT, FF.
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 37-18
> $|A| = 73$, $|B| = 30$ and $|A \cap B| = 12$. Find $|A \setminus B|$. [1]
>
> > [!mine]- Worked answer
> > $|A\setminus B| = |A| - |A\cap B|$
> > $= 61$
> > **Answer: $61$**
>
>
> ### Question 37-19
> How many subsets does a set with $4$ elements have? [1]
>
> > [!mine]- Worked answer
> > $|\mathcal P(A)| = 2^{|A|}$
> > $= 16$
> > **Answer: $16$**
>
>
> ### Question 37-20
> Use Euclid's algorithm to find $\gcd(475, 570)$. [2]
>
> > [!mine]- Worked answer
> > Repeatedly replace the larger number by its remainder on division by the smaller.
> > $\gcd = 95$
> > **Answer: $95$**
>
>
> ### Question 37-21
> Find the inverse of $12$ modulo $29$ (an integer from $1$ to $28$). [2]
>
> > [!mine]- Worked answer
> > Use the extended Euclidean algorithm (or trial).
> > $12\times 17 = 204 \equiv 1 \pmod{29}$
> > **Answer: $17$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
