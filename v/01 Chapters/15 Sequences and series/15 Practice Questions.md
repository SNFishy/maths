---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 15
page: "questions"
tags: ["oc/ch15", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] **Questions** [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Practice Questions|◀ 14]] [[16 Practice Questions|16 ▶]]

# 15 · Practice Questions

> [!lede]
> 14 questions for chapter 15

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 15})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 15-1
> Find the sum of the first $37$ terms of the arithmetic series $28 + 34 + 40 + \cdots$ [2]
>
> > [!mine]- Worked answer
> > $S_n = \dfrac{n}{2}[2a + (n-1)d]$
> > $= \dfrac{37}{2}[56 + 36(6)] = 5032$
> > **Answer: $5032$**
>
>
> ### Question 15-2
> Find the sum of the first $6$ terms of the geometric series with first term $2$ and common ratio $3$. Give the exact value. [2]
>
> > [!mine]- Worked answer
> > $S_n = \dfrac{a(1 - r^n)}{1 - r}$
> > $= \dfrac{2(1 - (3)^{6})}{1 - 3}$
> > $= 728$
> > **Answer: $728$**
>
>
> ### Question 15-3
> A geometric series has first term $38$ and common ratio $\frac{1}{2}$. Find its sum to infinity. [2]
>
> > [!mine]- Worked answer
> > $|r| < 1$, so $S_\infty = \dfrac{a}{1 - r}$
> > $= \dfrac{38}{1 - (\frac{1}{2})} = 76$
> > **Answer: $76$**
>
>
> ### Question 15-4
> A sequence is defined by $u_{n+1} = 2u_n  + 4$, $u_1 = 6$. Find $u_4$. [2]
>
> > [!mine]- Worked answer
> > $u_2 = 16$
> > $u_3 = 36$
> > $u_4 = 76$
> > **Answer: $76$**
>
>
> ### Question 15-5
> Evaluate $\displaystyle\sum_{r=1}^{27} (5 r + 3)$. [2]
>
> > [!mine]- Worked answer
> > Arithmetic: first term $8$, last term $138$
> > $S = \dfrac{27}{2}(8 + 138) = 1971$
> > **Answer: $1971$**
>
>
> ### Question 15-6
> A geometric sequence has first term $3$ and common ratio $1.5$. Find the first term that exceeds $6415$, giving its position $n$. [3]
>
> > [!mine]- Worked answer
> > $3(1.5)^{n-1} > 6415$
> > $n - 1 > \dfrac{\ln(6415/3)}{\ln 1.5} = 18.911$
> > $n = 20$
> > **Answer: $20$**
>
>
> ### Question 15-7
> An arithmetic sequence has first term $6$ and common difference $7$. Find the $26$th term. [2]
>
> > [!mine]- Worked answer
> > $u_n = a + (n-1)d$
> > $= 6 + 25(7) = 181$
> > **Answer: $181$**
>
>
> ### Question 15-8
> Find the sum of the first $12$ terms of the geometric series with first term $12$ and common ratio $\frac{1}{3}$. Give the exact value. [2]
>
> > [!mine]- Worked answer
> > $S_n = \dfrac{a(1 - r^n)}{1 - r}$
> > $= \dfrac{12(1 - (\frac{1}{3})^{12})}{1 - \frac{1}{3}}$
> > $= \frac{1062880}{59049}$
> > **Answer: $\frac{1062880}{59049}$**
>
>
> ### Question 15-9
> A geometric series has first term $38$ and common ratio $- \frac{1}{2}$. Find its sum to infinity. [2]
>
> > [!mine]- Worked answer
> > $|r| < 1$, so $S_\infty = \dfrac{a}{1 - r}$
> > $= \dfrac{38}{1 - (- \frac{1}{2})} = \frac{76}{3}$
> > **Answer: $\frac{76}{3}$**
>
>
> ### Question 15-10
> A sequence is defined by $u_{n+1} = -2u_n  - 1$, $u_1 = -2$. Find $u_4$. [2]
>
> > [!mine]- Worked answer
> > $u_2 = 3$
> > $u_3 = -7$
> > $u_4 = 13$
> > **Answer: $13$**
>
>
> ### Question 15-11
> Evaluate $\displaystyle\sum_{r=1}^{17} (6 r - 3)$. [2]
>
> > [!mine]- Worked answer
> > Arithmetic: first term $3$, last term $99$
> > $S = \dfrac{17}{2}(3 + 99) = 867$
> > **Answer: $867$**
>
>
> ### Question 15-12
> A geometric sequence has first term $2$ and common ratio $1.1$. Find the first term that exceeds $5.088$, giving its position $n$. [3]
>
> > [!mine]- Worked answer
> > $2(1.1)^{n-1} > 5.088$
> > $n - 1 > \dfrac{\ln(5.088/2)}{\ln 1.1} = 9.796$
> > $n = 11$
> > **Answer: $11$**
>
>
> ### Question 15-13
> An arithmetic sequence has first term $24$ and common difference $2$. Find the $21$th term. [2]
>
> > [!mine]- Worked answer
> > $u_n = a + (n-1)d$
> > $= 24 + 20(2) = 64$
> > **Answer: $64$**
>
>
> ### Question 15-14
> Find the sum of the first $6$ terms of the geometric series with first term $8$ and common ratio $3$. Give the exact value. [2]
>
> > [!mine]- Worked answer
> > $S_n = \dfrac{a(1 - r^n)}{1 - r}$
> > $= \dfrac{8(1 - (3)^{6})}{1 - 3}$
> > $= 2912$
> > **Answer: $2912$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
