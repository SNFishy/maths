---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 57
page: "questions"
tags: ["oc/ch57", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 57"]]})
```

> [!tabs]
> [[57 Source Notes|Source]] [[57 Simple Notes|Simple]] [[57 Derivations|Proofs]] [[57 Flashcards|Flashcards]] **Questions** [[57 Exam Paper|Paper]] [[57 Definitions|Defs]] [[57 Equations|Eqns]] [[56 Practice Questions|◀ 56]] [[58 Practice Questions|58 ▶]]

# 57 · Practice Questions

> [!lede]
> 21 questions for chapter 57

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 57})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 57-1
> Use the dominated convergence theorem to find $\lim_{n\to\infty}\int_0^1\frac{\sin(nx)}{n}\cdot\frac{1}{\sqrt x}\,dx$. [3]
>
> > [!mine]- Mark scheme
> > - integrand $\to 0$ pointwise ✓
> > - $\left|\frac{\sin nx}{n\sqrt x}\right| \le \frac{1}{\sqrt x}$, integrable on $(0, 1)$ ✓
> > - by DCT the limit is 0 ✓
>
>
> ### Question 57-2
> Why does every countable set have Lebesgue measure 0? [2]
>
> > [!mine]- Model answer
> > Cover the $n$th point by an interval of length $\frac{\varepsilon}{2^n}$; the total length is at most $\varepsilon$, and $\varepsilon$ is arbitrary.
>
>
> ### Question 57-3
> Why do we need a dominating function in the DCT? [2]
>
> > [!mine]- Model answer
> > Without it mass can escape: $f_n = n\mathbb 1_{(0, 1/n)} \to 0$ pointwise but $\int f_n = 1$ for all $n$.
>
>
> ### Question 57-4
> True or false? Every Riemann integrable function on $[a, b]$ is Lebesgue integrable with the same integral. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The Lebesgue integral extends Riemann's.
>
>
> ### Question 57-5
> True or false? An uncountable set must have positive measure. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The Cantor set.
>
>
> ### Question 57-6
> True or false? $L^2(0, 1) \subseteq L^1(0, 1)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** By Cauchy–Schwarz on a finite measure space.
>
>
> ### Question 57-7
> True or false? Fatou's lemma gives equality. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is an inequality.
>
>
> ### Question 57-8
> Find the Lebesgue measure of $[-7, -2] \cup (-1, 2)$. [2]
>
> > [!mine]- Worked answer
> > Disjoint intervals: add lengths
> > $\lambda = 5 + 3 = 8$
> > **Answer: $8$**
>
>
> ### Question 57-9
> After $4$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains? [2]
>
> > [!mine]- Worked answer
> > Each step keeps $\frac{2}{3}$ of the length
> > $\left(\frac{2}{3}\right)^{4} = \frac{16}{81}$
> > **Answer: $\frac{16}{81}$**
>
>
> ### Question 57-10
> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 1\,\mathbf 1_{[0, 3)} - 2\,\mathbf 1_{[3, 5)} + 3\,\mathbf 1_{[5, 9)}$. [2]
>
> > [!mine]- Worked answer
> > $\int \sum a_i \mathbf 1_{A_i} = \sum a_i \lambda(A_i)$
> > $= 11$
> > **Answer: $11$**
>
>
> ### Question 57-11
> Find $\displaystyle\lim_{n \to \infty} \int_0^1 \frac{n x}{1 + n x}\,dx$. [3]
>
> > [!mine]- Worked answer
> > Pointwise limit: integrand $\to 1$ a.e., dominated by $1$
> > Limit $= 1$
> > **Answer: $1$**
>
>
> ### Question 57-12
> Find $\|f\|_{1}$ on $[0, 1]$ for $f(x) = x^{5}$. [2]
>
> > [!mine]- Worked answer
> > $\|f\|_1^1 = \int_0^1 x^{5}\,dx = \frac{1}{6}$
> > $\|f\|_{1} = \frac{1}{6}$
> > **Answer: $\frac{1}{6}$**
>
>
> ### Question 57-13
> Find the Lebesgue measure of $[-5, -4] \cup (0, 5) \setminus \mathbb Q$. [2]
>
> > [!mine]- Worked answer
> > Countable sets have measure $0$
> > $\lambda = 1 + 5 = 6$
> > **Answer: $6$**
>
>
> ### Question 57-14
> After $3$ steps of the middle-thirds Cantor construction on $[0, 1]$, how many closed intervals remain? [1]
>
> > [!mine]- Worked answer
> > Each interval splits into 2
> > $2^{3} = 8$
> > **Answer: $8$**
>
>
> ### Question 57-15
> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 3\,\mathbf 1_{[0, 1)} + 2\,\mathbf 1_{[1, 5)}$. [2]
>
> > [!mine]- Worked answer
> > $\int \sum a_i \mathbf 1_{A_i} = \sum a_i \lambda(A_i)$
> > $= 11$
> > **Answer: $11$**
>
>
> ### Question 57-16
> Find $\displaystyle\lim_{n \to \infty} \int_0^\infty e^{-x}\cos(x/n)\,dx$. [3]
>
> > [!mine]- Worked answer
> > Pointwise limit: integrand $\to e^{-x}$, dominated by $e^{-x}$
> > Limit $= 1$
> > **Answer: $1$**
>
>
> ### Question 57-17
> Find $\|f\|_{1}$ on $[0, 1]$ for $f(x) = x^{3}$. [2]
>
> > [!mine]- Worked answer
> > $\|f\|_1^1 = \int_0^1 x^{3}\,dx = \frac{1}{4}$
> > $\|f\|_{1} = \frac{1}{4}$
> > **Answer: $\frac{1}{4}$**
>
>
> ### Question 57-18
> Find the Lebesgue measure of $[-2, 5] \cup (6, 7)$. [2]
>
> > [!mine]- Worked answer
> > Disjoint intervals: add lengths
> > $\lambda = 7 + 1 = 8$
> > **Answer: $8$**
>
>
> ### Question 57-19
> After $3$ steps of the middle-thirds Cantor construction on $[0, 1]$, what total length remains? [2]
>
> > [!mine]- Worked answer
> > Each step keeps $\frac{2}{3}$ of the length
> > $\left(\frac{2}{3}\right)^{3} = \frac{8}{27}$
> > **Answer: $\frac{8}{27}$**
>
>
> ### Question 57-20
> Find $\displaystyle\int \phi\,d\lambda$ for the simple function $\phi = 3\,\mathbf 1_{[0, 2)} - 3\,\mathbf 1_{[2, 7)} + 1\,\mathbf 1_{[7, 8)}$. [2]
>
> > [!mine]- Worked answer
> > $\int \sum a_i \mathbf 1_{A_i} = \sum a_i \lambda(A_i)$
> > $= -8$
> > **Answer: $-8$**
>
>
> ### Question 57-21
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
