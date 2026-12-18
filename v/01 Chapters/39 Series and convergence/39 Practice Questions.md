---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 39
page: "questions"
tags: ["oc/ch39", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] **Questions** [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Practice Questions|◀ 38]] [[40 Practice Questions|40 ▶]]

# 39 · Practice Questions

> [!lede]
> 19 questions for chapter 39

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 39})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 39-1
> Use the ratio test to decide whether $\sum\frac{n^2}{2^n}$ converges. [3]
>
> > [!mine]- Mark scheme
> > - $\frac{a_{n+1}}{a_n} = \frac{(n + 1)^2}{2n^2}$ ✓
> > - $\to \frac12$ ✓
> > - $< 1$ so converges ✓
>
>
> ### Question 39-2
> Why does the harmonic series diverge? [2]
>
> > [!mine]- Model answer
> > Group terms: $\frac12 + (\frac13 + \frac14) + (\frac15 + \cdots + \frac18) + \cdots$; each group is at least $\frac12$, so the sum exceeds any bound.
>
>
> ### Question 39-3
> Why does absolute convergence imply convergence? [2]
>
> > [!mine]- Model answer
> > $0 \le a_n + |a_n| \le 2|a_n|$, so $\sum(a_n + |a_n|)$ converges by comparison, and subtracting $\sum|a_n|$ leaves $\sum a_n$ convergent.
>
>
> ### Question 39-4
> True or false? If $a_n \to 0$ the series converges. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The harmonic series is a counterexample.
>
>
> ### Question 39-5
> True or false? A convergent geometric series has $|r| < 1$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Otherwise terms don't shrink.
>
>
> ### Question 39-6
> True or false? The ratio test decides $\sum\frac1{n^2}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $L = 1$, inconclusive.
>
>
> ### Question 39-7
> True or false? Rearranging an absolutely convergent series doesn't change its sum. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Only conditional convergence is fragile.
>
>
> ### Question 39-8
> Find $\displaystyle\sum_{n=1}^{\infty} \dfrac{1}{(2n-1)(2n+1)}$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{1}{(2n-1)(2n+1)} = \tfrac12\left(\dfrac{1}{2n-1} - \dfrac{1}{2n+1}\right)$
> > $= \tfrac12$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 39-9
> Does $\sum \frac{n!}{n^n}$ (from $n = 2$) converge or diverge? [2]
>
> > [!mine]- Worked answer
> > Ratio test: limit $1/e < 1$.
> > It converges.
> > **Answer: $\text{converges}$**
>
>
> ### Question 39-10
> Find the radius of convergence of $\displaystyle\sum_{n\ge1} \dfrac{x^n}{\frac{1}{2}^n}$. [3]
>
> > [!mine]- Worked answer
> > Ratio test: $\lim\left|\dfrac{a_{n+1}}{a_n}\right| < 1$
> > $R = \frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 39-11
> Find the partial sum $S_{6} = \displaystyle\sum_{n=1}^{6} \frac{1}{n^{2}}$ as a fraction. [2]
>
> > [!mine]- Worked answer
> > Add the first 6 terms.
> > $= \frac{5369}{3600}$
> > **Answer: $\frac{5369}{3600}$**
>
>
> ### Question 39-12
> Find $\displaystyle\sum_{n=1}^{\infty} \dfrac{1}{(2n-1)(2n+1)}$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{1}{(2n-1)(2n+1)} = \tfrac12\left(\dfrac{1}{2n-1} - \dfrac{1}{2n+1}\right)$
> > $= \tfrac12$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 39-13
> Does $\sum \frac{1}{\sqrt n}$ (from $n = 2$) converge or diverge? [2]
>
> > [!mine]- Worked answer
> > p-series with $p = \tfrac12 \le 1$.
> > It diverges.
> > **Answer: $\text{diverges}$**
>
>
> ### Question 39-14
> Find the radius of convergence of $\displaystyle\sum \dfrac{x^n}{n!}$. [2]
>
> > [!mine]- Worked answer
> > Ratio test: $\left|\dfrac{x}{n+1}\right| \to 0$ for every $x$.
> > $R = \infty$
> > **Answer: $\infty$**
>
>
> ### Question 39-15
> Find the partial sum $S_{6} = \displaystyle\sum_{n=1}^{6} \frac{1}{n!}$ as a fraction. [2]
>
> > [!mine]- Worked answer
> > Add the first 6 terms.
> > $= \frac{1237}{720}$
> > **Answer: $\frac{1237}{720}$**
>
>
> ### Question 39-16
> Find $\displaystyle\sum_{n=2}^{\infty} \left(\frac{1}{4}\right)^n$. [2]
>
> > [!mine]- Worked answer
> > Geometric, first term $\frac{1}{16}$, ratio $\frac{1}{4}$
> > $= \frac{1}{12}$
> > **Answer: $\frac{1}{12}$**
>
>
> ### Question 39-17
> Does $\sum \frac{3^n}{n!}$ (from $n = 2$) converge or diverge? [2]
>
> > [!mine]- Worked answer
> > Ratio test: limit 0.
> > It converges.
> > **Answer: $\text{converges}$**
>
>
> ### Question 39-18
> Find the radius of convergence of $\displaystyle\sum \dfrac{x^n}{n!}$. [2]
>
> > [!mine]- Worked answer
> > Ratio test: $\left|\dfrac{x}{n+1}\right| \to 0$ for every $x$.
> > $R = \infty$
> > **Answer: $\infty$**
>
>
> ### Question 39-19
> Find the partial sum $S_{6} = \displaystyle\sum_{n=1}^{6} 2^{- n}$ as a fraction. [2]
>
> > [!mine]- Worked answer
> > Add the first 6 terms.
> > $= \frac{63}{64}$
> > **Answer: $\frac{63}{64}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
