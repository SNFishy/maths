---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "simple"
tags: ["oc/ch15", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] **Simple** [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Simple Notes|◀ 14]] [[16 Simple Notes|16 ▶]]

# 15 · Sequences and series (simple)

> [!lede]
> Chapter 15 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

> [!oneline] In one sentence
> Arithmetic: $a + (n-1)d$ and $\frac n2(2a + (n-1)d)$; geometric: $ar^{n-1}$ and $\frac{a(1 - r^n)}{1 - r}$, with $\frac a{1-r}$ when $|r| < 1$.

## What this chapter is about
A sequence is a list of numbers that follows a rule; a series is what you get when you add them up. Arithmetic and geometric sequences are the two main types, and they model regular savings, loan repayments, bouncing balls and more.

## The ideas in plain words
### 15.1 Sequences
A sequence can be given by a formula for the $n$th term ($u_n = 3n + 1$) or by a recurrence ($u_{n+1} = 2u_n - 1$, $u_1 = 3$). A sequence is **increasing**, **decreasing** or **periodic** (it repeats).

### 15.2 Arithmetic sequences
Add the same amount $d$ each time: $u_n = a + (n - 1)d$. The sum of the first $n$ terms is $S_n = \frac n2(2a + (n - 1)d)$, which is "number of terms × average of first and last".

### 15.3 Geometric sequences
Multiply by the same ratio $r$ each time: $u_n = ar^{n-1}$. The sum is $S_n = \frac{a(1 - r^n)}{1 - r}$. If $|r| < 1$ the terms shrink and the sum to infinity exists: $S_\infty = \frac{a}{1 - r}$.

### 15.4 Sigma notation
$\sum_{r=1}^{n} u_r$ means "add up $u_r$ from $r = 1$ to $n$". Work out the first and last terms and the number of terms, then use the arithmetic or geometric sum formula.

### 15.5 Modelling
Savings with interest are geometric; a fixed weekly increase is arithmetic. Always check what "year 1" means, and think about whether the model stays realistic for large $n$.

## Worked example
> [!example] An arithmetic series has first term $7$ and common difference $3$. Find the sum of the first $20$ terms.
> $S_{20} = \frac{20}{2}(14 + 19 \times 3) = 10 \times 71 = 710$.

> [!example] A ball dropped from $2$ m bounces to $\frac34$ of its previous height each time. Total distance travelled?
> Down $2$, then up and down $2 \times \frac34 \times 2 + \dots$: total $= 2 + 2 \times \frac{1.5}{1 - 0.75} = 2 + 12 = 14$ m.

## How exams test it
- Find $a$ and $d$ (or $a$ and $r$) from two given terms.
- "Find the least $n$ such that $S_n > \dots$": set up an inequality, solved with logs for geometric series.
- Sum to infinity, including the condition $|r| < 1$ for it to exist.

## Quick summary

### Types (15.1)
- Formula for $u_n$ or [[15 Definitions#Recurrence relation|recurrence]]; increasing, decreasing, periodic.

### Arithmetic and geometric (15.2–15.3)
- [[15 Definitions#Arithmetic sequence|AP]]: add $d$. [[15 Definitions#Geometric sequence|GP]]: multiply by $r$.
- [[15 Definitions#Sum to infinity|Sum to infinity]] only if $|r| < 1$.

### Sigma and models (15.4–15.5)
- Count terms: $\sum_{r=a}^b$ has $b - a + 1$ terms.
- "When does it first exceed" means logs and round up.

### Common mistakes
- Using $ar^n$ for the $n$th term.
- Using $S_\infty$ when $|r| \ge 1$.

### Links to related chapters
- [[08 Simple Notes|08 · The binomial expansion]]: another series.
- [[39 Simple Notes|39 · Series and convergence]]: convergence in general.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
