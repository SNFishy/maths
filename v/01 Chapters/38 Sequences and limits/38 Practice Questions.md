---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 38
page: "questions"
tags: ["oc/ch38", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] **Questions** [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Practice Questions|◀ 37]] [[39 Practice Questions|39 ▶]]

# 38 · Practice Questions

> [!lede]
> 19 questions for chapter 38

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 38})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 38-1
> Prove from the definition that $\frac{2n}{n + 1} \to 2$. [4]
>
> > [!mine]- Mark scheme
> > - $\left|\frac{2n}{n + 1} - 2\right| = \frac{2}{n + 1}$ ✓
> > - $< \frac2n$ ✓
> > - given $\varepsilon$, choose $N > \frac2\varepsilon$ ✓
> > - then $n > N \Rightarrow |a_n - 2| < \varepsilon$ ✓
>
>
> ### Question 38-2
> Why must a convergent sequence be bounded? [2]
>
> > [!mine]- Model answer
> > Beyond some $N$ all terms lie within 1 of $L$; the finitely many earlier terms have a maximum size, so all terms are bounded.
>
>
> ### Question 38-3
> Why does completeness matter for monotone convergence? [2]
>
> > [!mine]- Model answer
> > In $\mathbb Q$ an increasing bounded sequence like decimal approximations to $\sqrt2$ has no rational limit; completeness guarantees a real limit, the supremum.
>
>
> ### Question 38-4
> True or false? Every bounded sequence converges. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $(-1)^n$ is bounded but diverges.
>
>
> ### Question 38-5
> True or false? A sequence can have two different limits. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Limits are unique.
>
>
> ### Question 38-6
> True or false? Every Cauchy sequence of reals converges. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\mathbb R$ is complete.
>
>
> ### Question 38-7
> True or false? If $a_n \to 0$ then $\sum a_n$ converges. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The harmonic series diverges.
>
>
> ### Question 38-8
> Find $\displaystyle\lim_{n\to\infty} \frac{4 - 5 n^{2}}{- 4 n^{2} - 5 n}$. [2]
>
> > [!mine]- Worked answer
> > Divide top and bottom by the highest power of $n$.
> > $= \frac{5}{4}$
> > **Answer: $\frac{5}{4}$**
>
>
> ### Question 38-9
> Find $\displaystyle\lim_{n\to\infty} 2^{- n} n^{5}$. [2]
>
> > [!mine]- Worked answer
> > Exponentials beat powers.
> > $= 0$
> > **Answer: $0$**
>
>
> ### Question 38-10
> For $a_n = \dfrac{3}{n}$, find the smallest $N$ such that $|a_n - 0| < 0.001$ for all $n \ge N$. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{3}{n} < 0.001 \iff n > 3000$
> > $N = 3001$
> > **Answer: $3001$**
>
>
> ### Question 38-11
> $a_1 = 1$ and $a_{n+1} = \dfrac12\left(a_n + \dfrac{5}{a_n}\right)$. Find the limit. [3]
>
> > [!mine]- Worked answer
> > $\ell = \tfrac12(\ell + 5/\ell)$ gives $\ell^2 = 5$
> > $\ell = \sqrt{5}$
> > **Answer: $\sqrt{5}$**
>
>
> ### Question 38-12
> Find $\displaystyle\lim_{n\to\infty} \frac{- 3 n^{2} - 7}{3 n^{2}}$. [2]
>
> > [!mine]- Worked answer
> > Divide top and bottom by the highest power of $n$.
> > $= -1$
> > **Answer: $-1$**
>
>
> ### Question 38-13
> Find $\displaystyle\lim_{n\to\infty} \left(1 + \frac{4}{n}\right)^{n}$. [2]
>
> > [!mine]- Worked answer
> > $\left(1 + \frac{a}{n}\right)^n \to e^a$
> > $= e^{4}$
> > **Answer: $e^{4}$**
>
>
> ### Question 38-14
> For $a_n = \dfrac{6}{n}$, find the smallest $N$ such that $|a_n - 0| < 0.05$ for all $n \ge N$. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{6}{n} < 0.05 \iff n > 120$
> > $N = 121$
> > **Answer: $121$**
>
>
> ### Question 38-15
> $a_1 = 1$ and $a_{n+1} = \dfrac12\left(a_n + \dfrac{12}{a_n}\right)$. Find the limit. [3]
>
> > [!mine]- Worked answer
> > $\ell = \tfrac12(\ell + 12/\ell)$ gives $\ell^2 = 12$
> > $\ell = 2 \sqrt{3}$
> > **Answer: $2 \sqrt{3}$**
>
>
> ### Question 38-16
> Find $\displaystyle\lim_{n\to\infty} \frac{n^{2} - 8}{- 3 n^{2} - 6 n}$. [2]
>
> > [!mine]- Worked answer
> > Divide top and bottom by the highest power of $n$.
> > $= - \frac{1}{3}$
> > **Answer: $- \frac{1}{3}$**
>
>
> ### Question 38-17
> Find $\displaystyle\lim_{n\to\infty} \left(1 + \frac{3}{n}\right)^{n}$. [2]
>
> > [!mine]- Worked answer
> > $\left(1 + \frac{a}{n}\right)^n \to e^a$
> > $= e^{3}$
> > **Answer: $e^{3}$**
>
>
> ### Question 38-18
> For $a_n = \dfrac{1}{n}$, find the smallest $N$ such that $|a_n - 0| < 0.01$ for all $n \ge N$. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{1}{n} < 0.01 \iff n > 100$
> > $N = 101$
> > **Answer: $101$**
>
>
> ### Question 38-19
> $a_1 = 1$ and $a_{n+1} = \dfrac12\left(a_n + \dfrac{6}{a_n}\right)$. Find the limit. [3]
>
> > [!mine]- Worked answer
> > $\ell = \tfrac12(\ell + 6/\ell)$ gives $\ell^2 = 6$
> > $\ell = \sqrt{6}$
> > **Answer: $\sqrt{6}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
