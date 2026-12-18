---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 21
page: "questions"
tags: ["oc/ch21", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] **Questions** [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Practice Questions|◀ 20]] [[22 Practice Questions|22 ▶]]

# 21 · Practice Questions

> [!lede]
> 21 questions for chapter 21

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 21})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 21-1
> A bag has 5 red and 3 blue balls. Two are taken without replacement. Find the probability they are different colours. [3]
>
> > [!mine]- Mark scheme
> > - $P(RB) = \frac58\cdot\frac37 = \frac{15}{56}$ ✓
> > - $P(BR) = \frac{15}{56}$ ✓
> > - total $\frac{15}{28}$ ✓
>
>
> ### Question 21-2
> Why can't two events with non-zero probability be both independent and mutually exclusive? [2]
>
> > [!mine]- Model answer
> > Mutually exclusive means $P(A\cap B) = 0$; independent means $P(A\cap B) = P(A)P(B) > 0$. Both can't hold.
>
>
> ### Question 21-3
> Why is $P(D\mid +)$ small for a rare disease even with an accurate test? [2]
>
> > [!mine]- Model answer
> > Most people don't have the disease, so the false positives from that large group outnumber the true positives from the small diseased group.
>
>
> ### Question 21-4
> True or false? $P(A\mid B) = P(B\mid A)$ always. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They differ unless $P(A) = P(B)$.
>
>
> ### Question 21-5
> True or false? If $A$ and $B$ are independent so are $A$ and $B'$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $P(A\cap B') = P(A) - P(A)P(B) = P(A)P(B')$.
>
>
> ### Question 21-6
> True or false? Probabilities on a tree's branches from one point add to 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They cover all outcomes.
>
>
> ### Question 21-7
> True or false? Mutually exclusive events are independent. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Unless one has probability 0.
>
>
> ### Question 21-8
> $P(A) = 0.35$, $P(B) = 0.5$ and $P(A \cap B) = 0.18$. Find $P(A \cup B)$. [2]
>
> > [!mine]- Worked answer
> > $P(A\cup B) = P(A) + P(B) - P(A\cap B)$
> > $= 0.67$
> > **Answer: $0.67$**
>
>
> ### Question 21-9
> $A$ and $B$ are independent with $P(A) = 0.4$ and $P(B) = 0.8$. Find the probability that neither of $A$ and $B$ occur. [2]
>
> > [!mine]- Worked answer
> > $P(A')P(B')$
> > $= 0.12$
> > **Answer: $0.12$**
>
>
> ### Question 21-10
> $P(A) = 0.2$, $P(B \mid A) = 0.1$ and $P(B \mid A') = 0.3$. Find $P(A \mid B)$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $P(B) = 0.2(0.1) + 0.8(0.3) = 0.26$
> > $P(A\mid B) = \dfrac{0.02}{0.26} = 0.0769$
> > **Answer: $0.0769$**
>
>
> ### Question 21-11
> A bag holds $5$ red and $8$ blue counters. Two are taken without replacement. Find the probability of getting one of each. [2]
>
> > [!mine]- Worked answer
> > $2\times\dfrac{5}{13}\times\dfrac{8}{12}$
> > $= \frac{20}{39}$
> > **Answer: $\frac{20}{39}$**
>
>
> ### Question 21-12
> Of 96 students, 10 are left-handed and study maths, 9 are left-handed and do not, 39 are right-handed and study maths, and 38 are right-handed and do not. A maths student is chosen at random. Find the probability that they are left-handed. [2]
>
> > [!mine]- Worked answer
> > Maths students: $49$
> > $\dfrac{10}{49} = \frac{10}{49}$
> > **Answer: $\frac{10}{49}$**
>
>
> ### Question 21-13
> $P(A) = 0.6$, $P(B) = 0.2$ and $P(A \cap B) = 0.14$. Find $P(A \cup B)$. [2]
>
> > [!mine]- Worked answer
> > $P(A\cup B) = P(A) + P(B) - P(A\cap B)$
> > $= 0.66$
> > **Answer: $0.66$**
>
>
> ### Question 21-14
> $A$ and $B$ are independent with $P(A) = 0.7$ and $P(B) = 0.8$. Find the probability that both of $A$ and $B$ occur. [2]
>
> > [!mine]- Worked answer
> > $P(A)P(B)$
> > $= 0.56$
> > **Answer: $0.56$**
>
>
> ### Question 21-15
> $P(A) = 0.2$, $P(B \mid A) = 0.1$ and $P(B \mid A') = 0.6$. Find $P(A \mid B)$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $P(B) = 0.2(0.1) + 0.8(0.6) = 0.5$
> > $P(A\mid B) = \dfrac{0.02}{0.5} = 0.04$
> > **Answer: $0.04$**
>
>
> ### Question 21-16
> A bag holds $8$ red and $3$ blue counters. Two are taken without replacement. Find the probability of getting both blue. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{3}{11}\times\dfrac{2}{10}$
> > $= \frac{3}{55}$
> > **Answer: $\frac{3}{55}$**
>
>
> ### Question 21-17
> Of 106 students, 27 are left-handed and study maths, 39 are left-handed and do not, 29 are right-handed and study maths, and 11 are right-handed and do not. A maths student is chosen at random. Find the probability that they are left-handed. [2]
>
> > [!mine]- Worked answer
> > Maths students: $56$
> > $\dfrac{27}{56} = \frac{27}{56}$
> > **Answer: $\frac{27}{56}$**
>
>
> ### Question 21-18
> $P(A) = 0.3$, $P(B) = 0.3$ and $P(A \cap B) = 0.11$. Find $P(A \cup B)$. [2]
>
> > [!mine]- Worked answer
> > $P(A\cup B) = P(A) + P(B) - P(A\cap B)$
> > $= 0.49$
> > **Answer: $0.49$**
>
>
> ### Question 21-19
> $A$ and $B$ are independent with $P(A) = 0.2$ and $P(B) = 0.25$. Find the probability that neither of $A$ and $B$ occur. [2]
>
> > [!mine]- Worked answer
> > $P(A')P(B')$
> > $= 0.6$
> > **Answer: $0.6$**
>
>
> ### Question 21-20
> $P(A) = 0.2$, $P(B \mid A) = 0.9$ and $P(B \mid A') = 0.2$. Find $P(A \mid B)$ to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $P(B) = 0.2(0.9) + 0.8(0.2) = 0.34$
> > $P(A\mid B) = \dfrac{0.18}{0.34} = 0.529$
> > **Answer: $0.529$**
>
>
> ### Question 21-21
> A bag holds $8$ red and $3$ blue counters. Two are taken without replacement. Find the probability of getting both blue. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{3}{11}\times\dfrac{2}{10}$
> > $= \frac{3}{55}$
> > **Answer: $\frac{3}{55}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
