---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "simple"
tags: ["oc/ch08", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] **Simple** [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Simple Notes|◀ 7]] [[09 Simple Notes|9 ▶]]

# 8 · The binomial expansion (simple)

> [!lede]
> Chapter 8 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 8})
```

> [!oneline] In one sentence
> The $r$th term of $(a + b)^n$ is $\binom nr a^{n-r}b^r$: pick $r$ for the power you want and keep signs inside the bracket.

## What this chapter is about
The binomial expansion is a fast way of expanding $(a + b)^n$ without multiplying out brackets one at a time. For whole-number $n$ it gives a finite list of terms; it is also the basis for approximations like $(1.01)^{10}$.

## The ideas in plain words
### 8.1 Pascal's triangle and $\binom nr$
The coefficients in $(a + b)^n$ are the numbers in row $n$ of Pascal's triangle, where each number is the sum of the two above it. For big $n$ use the formula $\binom nr = \dfrac{n!}{r!(n - r)!}$, which counts the ways of choosing $r$ things from $n$.

### 8.2 The binomial theorem
$(a + b)^n = a^n + \binom n1 a^{n-1}b + \binom n2 a^{n-2}b^2 + \dots + b^n$. Each term has powers that add up to $n$: the power of $a$ goes down as the power of $b$ goes up. The general term is $\binom nr a^{n-r}b^r$.

### 8.3 Using expansions
To find one particular term, use the general term and choose $r$ so the power of $x$ is right. For approximations, put a small number into the expansion: $(1 + 0.01)^{10} \approx 1 + 10(0.01) + 45(0.01)^2 = 1.1045$.

## Worked example
> [!example] Expand $(2 + x)^4$
> Row 4: $1, 4, 6, 4, 1$. $(2 + x)^4 = 16 + 4(8)x + 6(4)x^2 + 4(2)x^3 + x^4 = 16 + 32x + 24x^2 + 8x^3 + x^4$.

> [!example] Coefficient of $x^3$ in $(1 - 2x)^7$
> General term $\binom 7r(-2x)^r$; take $r = 3$: $\binom73(-2)^3 = 35 \times (-8) = -280$.

## How exams test it
- First three or four terms in ascending powers of $x$, keeping signs and powers inside brackets.
- Use the expansion to estimate a value, then comment on accuracy.
- Find an unknown $k$ given a coefficient.
- Watch negative signs: $(-2x)^3$ is $-8x^3$, not $-2x^3$.

## Quick summary

### Coefficients (8.1)
- [[08 Definitions#Binomial coefficient|$\binom nr$]] $= \frac{n!}{r!(n-r)!}$ = Pascal's triangle.

### The theorem (8.2–8.3)
- [[08 Definitions#General term|General term]] $\binom nr a^{n-r}b^r$.
- Approximate with the first few terms when $x$ is small.

### Common mistakes
- Forgetting to raise the coefficient: $(2x)^3 = 8x^3$.
- Dropping negative signs.

### Links to related chapters
- [[15 Simple Notes|15 · Sequences and series]]: the expansion for any rational $n$.
- [[22 Simple Notes|22 · The binomial distribution and hypothesis testing]]: $\binom nr$ in probability.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 8})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
