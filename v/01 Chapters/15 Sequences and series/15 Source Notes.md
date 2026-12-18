---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "source"
tags: ["oc/ch15", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> **Source** [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Source Notes|◀ 14]] [[16 Source Notes|16 ▶]]

# 15 · Sequences and series

> [!lede]
> The full notes for chapter 15, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 15 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Pure Mathematics 1 text, with worked examples and exam links.
>
> **Read alongside:** Cambridge Pure Mathematics 1, chapter 3 (sequences and series); Siklos, the STEP problems on sums and recurrences.; OpenStax *Calculus Volume 2*, sections 5.1–5.2; *Active Calculus*, section 8.3 (geometric series)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

## Contents
[[#15.1 Sequences|15.1]] · [[#15.2 Arithmetic sequences|15.2]] · [[#15.3 Geometric sequences|15.3]] · [[#15.4 Sigma notation|15.4]] · [[#15.5 Modelling|15.5]] · [[#15.6 When does an infinite sum make sense? (after OpenStax)|15.6]]

## 15.1 Sequences

> [!sec]- Read 15.1
> A **sequence** is an ordered list $u_1, u_2, \ldots$ given by a formula for $u_n$ or by a **recurrence relation** $u_{n+1} = f(u_n)$ with a first term. A sequence is **increasing** if $u_{n+1} > u_n$ for all $n$, **decreasing** if $u_{n+1} < u_n$, and **periodic** if it repeats with period $k$: $u_{n+k} = u_n$.
>
> A recurrence can converge to a **limit** $L$: if $u_{n+1} = f(u_n)$ and $u_n \to L$, then $L = f(L)$. A periodic sequence repeats with period $k$: $u_{n+k} = u_n$.
>
> > [!example] $u_{n+1} = \frac{1}{1 - u_n}$, $u_1 = 2$
> > $u_2 = -1$, $u_3 = \frac12$, $u_4 = 2$: period $3$. So $u_{100} = u_1 = 2$ (as $100 = 3\times33 + 1$), and $\sum_{n=1}^{99}u_n = 33(2 - 1 + \frac12) = 49.5$.


## 15.2 Arithmetic sequences

> [!sec]- Read 15.2
> An **arithmetic sequence** has common difference $d$: $u_n = a + (n - 1)d$. The sum of the first $n$ terms is $S_n = \frac n2(2a + (n - 1)d) = \frac n2(a + l)$ where $l$ is the last term. In particular $1 + 2 + \cdots + n = \frac12n(n + 1)$.
>
> **Why $S_n$ works** (Gauss's trick): write the sum forwards and backwards and add. Each pair of terms adds to $a + l$ and there are $n$ pairs, so $2S_n = n(a + l)$.
>
> > [!example] The 5th term of an arithmetic series is $23$ and the sum of the first $10$ terms is $235$. Find $a$ and $d$
> > $a + 4d = 23$ and $5(2a + 9d) = 235 \Rightarrow 2a + 9d = 47$. Subtracting $2\times$ the first: $d = 1$, $a = 19$.
>
> > [!example] Sum of the multiples of $7$ between $100$ and $500$
> > First $105 = 7\times15$, last $497 = 7\times71$: $57$ terms. $S = \frac{57}{2}(105 + 497) = 17157$.


## 15.3 Geometric sequences

> [!sec]- Read 15.3
> A **geometric sequence** has common ratio $r$: $u_n = ar^{n-1}$, and $S_n = \frac{a(1 - r^n)}{1 - r}$ ($r \ne 1$). If $|r| < 1$ the series **converges** and its **sum to infinity** is $S_\infty = \frac{a}{1 - r}$.
>
> > [!example] $8 + 4 + 2 + \cdots$
> > $a = 8$, $r = \frac12$: $S_\infty = \frac{8}{1/2} = 16$.
>
> **Why $S_n$ works**: $S_n - rS_n = a - ar^n$ (everything else cancels). The sum to infinity exists only if $|r| < 1$, because then $r^n \to 0$.
>
> > [!example] Recurring decimals
> > $0.\overline{36} = 0.36 + 0.0036 + \cdots$, $a = 0.36$, $r = 0.01$: $S_\infty = \frac{0.36}{0.99} = \frac4{11}$.
>
> > [!example] A geometric series has $S_\infty = 27$ and second term $6$. Find $r$
> > $\frac{a}{1 - r} = 27$ and $ar = 6 \Rightarrow \frac{6}{r(1 - r)} = 27 \Rightarrow 27r^2 - 27r + 6 = 0 \Rightarrow 9r^2 - 9r + 2 = 0$, $r = \frac13$ or $\frac23$. Both have $|r| < 1$, so both are valid ($a = 18$ or $9$).


## 15.4 Sigma notation

> [!sec]- Read 15.4
> $\sum_{r=1}^{n} u_r = u_1 + u_2 + \cdots + u_n$. Count terms carefully: $\sum_{r=3}^{10}$ has 8 terms. Use $\sum_{r=1}^n 1 = n$ and $\sum_{r=1}^n r = \frac12n(n+1)$.
>
> > [!example] Evaluate $\displaystyle\sum_{r=1}^{20}(3r - 2)$ and $\sum_{r=11}^{20} r$
> > $3\cdot\frac{20\cdot21}2 - 2\cdot20 = 630 - 40 = 590$. $\sum_{11}^{20}r = \sum_1^{20} - \sum_1^{10} = 210 - 55 = 155$.


## 15.5 Modelling

> [!sec]- Read 15.5
> Arithmetic models: steady increases (savings with a fixed deposit). Geometric models: percentage growth and decay (interest, depreciation). To find when a geometric quantity passes a value, solve $ar^{n-1} > k$ using logarithms and round up.
>
> > [!example] When does a savings account pass £10 000?
> > £5000 is invested at 4% per year. After $n$ years it is $5000 \times 1.04^n > 10000 \Rightarrow n > \frac{\ln 2}{\ln 1.04} = 17.67$, so after $18$ years. In a modelling question also state the assumptions (constant rate, no withdrawals).


## 15.6 When does an infinite sum make sense? (after OpenStax)

> [!sec]- Read 15.6
> OpenStax defines an infinite series $\sum a_n$ through its **partial sums** $S_N = a_1 + \dots + a_N$. The series **converges** to $S$ if $S_N \to S$; otherwise it **diverges**. For a geometric series with first term $a$ and ratio $r$,
> $$S_N = a\,\frac{1 - r^N}{1 - r} \to \frac{a}{1 - r} \quad\text{exactly when } |r| < 1,$$
> because $r^N \to 0$ only then. If $|r| \ge 1$ the terms do not shrink to zero and the sum cannot settle.
>
> *Active Calculus* uses this to explain recurring decimals and drug doses: a repeated dose with a fixed fraction remaining each time is a geometric series, and the long-run level is its sum to infinity.
>
> > [!example] Recurring decimal as a geometric series
> > $0.\overline{36} = 0.36 + 0.0036 + \dots$, so $a = 0.36$, $r = 0.01$: sum $= \dfrac{0.36}{0.99} = \dfrac{4}{11}$.
>
> > [!example] Repeated doses
> > A patient takes $100$ mg every day and $25\%$ of the drug in the body remains after each day. Just after the $n$th dose the amount is $100(1 + 0.25 + \dots + 0.25^{n-1})$. In the long run this tends to $\dfrac{100}{1 - 0.25} = 133\tfrac13$ mg.

## Key Terms

[[15 Definitions#Sequence|sequence]], [[15 Definitions#Recurrence relation|recurrence relation]], [[15 Definitions#Arithmetic sequence|arithmetic sequence]], [[15 Definitions#Geometric sequence|geometric sequence]], [[15 Definitions#Series|series]], [[15 Definitions#Sum to infinity|sum to infinity]], [[15 Definitions#Periodic sequence|periodic sequence]]

## Summary

Arithmetic sequences add a constant, geometric ones multiply by a constant; sigma notation and sum formulas add them up.

---
Worked problems are in [[15 Practice Questions]] and the chapter paper is [[15 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
