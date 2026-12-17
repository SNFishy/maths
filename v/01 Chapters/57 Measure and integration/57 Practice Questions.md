---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 57
page: "questions"
tags: ["oc/ch57", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> [[57 Source Notes|Source]] [[57 Simple Notes|Simple]] [[57 Derivations|Proofs]] [[57 Flashcards|Flashcards]] **Questions** [[57 Exam Paper|Paper]] [[57 Definitions|Defs]] [[57 Equations|Eqns]] [[56 Practice Questions|◀ 56]] [[58 Practice Questions|58 ▶]]

# 57 · Practice Questions

> [!lede]
> 14 questions for chapter 57

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 57})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 57-1
> Find the Lebesgue measure of $[-7, -2] \cup (-1, 2)$. [2]
>
> > [!mine]- Worked answer
> > Disjoint intervals: add lengths
> > $\lambda = 5 + 3 = 8$
> > **Answer: $8$**
>
>
> ### Question 57-2
> After $4$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains? [2]
>
> > [!mine]- Worked answer
> > Each step keeps $\frac{2}{3}$ of the length
> > $\left(\frac{2}{3}\right)^{4} = \frac{16}{81}$
> > **Answer: $\frac{16}{81}$**
>
>
> ### Question 57-3
> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 1\,\mathbf 1_{[0, 3)} - 2\,\mathbf 1_{[3, 5)} + 3\,\mathbf 1_{[5, 9)}$. [2]
>
> > [!mine]- Worked answer
> > $\int \sum a_i \mathbf 1_{A_i} = \sum a_i \lambda(A_i)$
> > $= 11$
> > **Answer: $11$**
>
>
> ### Question 57-4
> Find $\displaystyle\lim_{n \to \infty} \int_0^1 \frac{n x}{1 + n x}\,dx$. [3]
>
> > [!mine]- Worked answer
> > Pointwise limit: integrand $\to 1$ a.e., dominated by $1$
> > Limit $= 1$
> > **Answer: $1$**
>
>
> ### Question 57-5
> Find $\|f\|_{1}$ on $[0, 1]$ for $f(x) = x^{5}$. [2]
>
> > [!mine]- Worked answer
> > $\|f\|_1^1 = \int_0^1 x^{5}\,dx = \frac{1}{6}$
> > $\|f\|_{1} = \frac{1}{6}$
> > **Answer: $\frac{1}{6}$**
>
>
> ### Question 57-6
> Find the Lebesgue measure of $[-5, -4] \cup (0, 5) \setminus \mathbb Q$. [2]
>
> > [!mine]- Worked answer
> > Countable sets have measure $0$
> > $\lambda = 1 + 5 = 6$
> > **Answer: $6$**
>
>
> ### Question 57-7
> After $3$ steps of the middle-thirds Cantor construction on $[0, 1]$, how many closed intervals remain? [1]
>
> > [!mine]- Worked answer
> > Each interval splits into 2
> > $2^{3} = 8$
> > **Answer: $8$**
>
>
> ### Question 57-8
> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 3\,\mathbf 1_{[0, 1)} + 2\,\mathbf 1_{[1, 5)}$. [2]
>
> > [!mine]- Worked answer
> > $\int \sum a_i \mathbf 1_{A_i} = \sum a_i \lambda(A_i)$
> > $= 11$
> > **Answer: $11$**
>
>
> ### Question 57-9
> Find $\displaystyle\lim_{n \to \infty} \int_0^\infty e^{-x}\cos(x/n)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Pointwise limit: integrand $\to e^{-x}$, dominated by $e^{-x}$
> > Limit $= 1$
> > **Answer: $1$**
>
>
> ### Question 57-10
> Find $\|f\|_{1}$ on $[0, 1]$ for $f(x) = x^{3}$. [2]
>
> > [!mine]- Worked answer
> > $\|f\|_1^1 = \int_0^1 x^{3}\,dx = \frac{1}{4}$
> > $\|f\|_{1} = \frac{1}{4}$
> > **Answer: $\frac{1}{4}$**
>
>
> ### Question 57-11
> Find the Lebesgue measure of $[-2, 5] \cup (6, 7)$. [2]
>
> > [!mine]- Worked answer
> > Disjoint intervals: add lengths
> > $\lambda = 7 + 1 = 8$
> > **Answer: $8$**
>
>
> ### Question 57-12
> After $3$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains? [2]
>
> > [!mine]- Worked answer
> > Each step keeps $\frac{2}{3}$ of the length
> > $\left(\frac{2}{3}\right)^{3} = \frac{8}{27}$
> > **Answer: $\frac{8}{27}$**
>
>
> ### Question 57-13
> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 3\,\mathbf 1_{[0, 2)} - 3\,\mathbf 1_{[2, 7)} + 1\,\mathbf 1_{[7, 8)}$. [2]
>
> > [!mine]- Worked answer
> > $\int \sum a_i \mathbf 1_{A_i} = \sum a_i \lambda(A_i)$
> > $= -8$
> > **Answer: $-8$**
>
>
> ### Question 57-14
> Find $\displaystyle\lim_{n \to \infty} \int_0^1 \frac{n x}{1 + n x}\,dx$. [3]
>
> > [!mine]- Worked answer
> > Pointwise limit: integrand $\to 1$ a.e., dominated by $1$
> > Limit $= 1$
> > **Answer: $1$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
