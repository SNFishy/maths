---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "simple"
tags: ["oc/ch30", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> [[30 Source Notes|Source]] **Simple** [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Simple Notes|◀ 29]] [[31 Simple Notes|31 ▶]]

# 30 · Induction, series and roots of polynomials (simple)

> [!lede]
> Chapter 30 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 30})
```

> [!oneline] In one sentence
> Induction: base case, assume $k$, prove $k + 1$, conclude; sums: standard formulae or telescoping; roots: read sums and products off the coefficients.

## What this chapter is about
Three Further Pure tools. **Induction** proves a statement for every positive integer. **Standard sums** and the **method of differences** add up long series quickly. **Roots and coefficients** connect a polynomial's roots to its coefficients without solving it.

## The ideas in plain words
### 30.1 Proof by induction
Like dominoes: show the first one falls (the base case), and that any one falling knocks over the next (if true for $n = k$, then true for $n = k + 1$). Then it is true for all $n$. Finish with the standard conclusion sentence.

### 30.2 Standard sums
$\sum r = \frac12n(n + 1)$, $\sum r^2 = \frac16n(n + 1)(2n + 1)$, $\sum r^3 = \frac14n^2(n + 1)^2$. Split a sum like $\sum(r^2 + 3r)$ into standard pieces, then factorise the result.

### 30.3 Method of differences
If each term can be written as $f(r) - f(r + 1)$, almost everything cancels when you add them, leaving the first and last pieces. Partial fractions are usually needed first.

### 30.4 Roots and coefficients
For $ax^2 + bx + c = 0$ with roots $\alpha, \beta$: $\alpha + \beta = -\frac ba$, $\alpha\beta = \frac ca$. For a cubic: $\sum\alpha = -\frac ba$, $\sum\alpha\beta = \frac ca$, $\alpha\beta\gamma = -\frac da$. Then e.g. $\alpha^2 + \beta^2 = (\alpha + \beta)^2 - 2\alpha\beta$.

### 30.5 Transformed roots
To find an equation whose roots are, say, $2\alpha$, $2\beta$, $2\gamma$, substitute $w = 2x$, i.e. $x = \frac w2$, into the original equation.

## Worked example
> [!example] Find $\displaystyle\sum_{r=1}^{n}\frac{1}{r(r + 1)}$
> $\frac{1}{r(r + 1)} = \frac1r - \frac{1}{r + 1}$. Adding: $\left(1 - \frac12\right) + \left(\frac12 - \frac13\right) + \dots + \left(\frac1n - \frac{1}{n + 1}\right) = 1 - \frac{1}{n + 1} = \frac{n}{n + 1}$.

> [!example] $x^2 - 3x + 5 = 0$ has roots $\alpha, \beta$. Find $\alpha^2 + \beta^2$.
> $\alpha + \beta = 3$, $\alpha\beta = 5$, so $\alpha^2 + \beta^2 = 9 - 10 = -1$. (Negative, so the roots are not real.)

## How exams test it
- Induction for sums, divisibility (e.g. $7^n - 1$ divisible by $6$) and matrix powers.
- Sums like $\sum_{r=n+1}^{2n}$, found as $S_{2n} - S_n$.
- New equations from transformed roots.

## Quick summary

### Induction (30.1)
- Four parts: basis, assumption, [[30 Definitions#Inductive step|step]], conclusion.

### Sums (30.2–30.3)
- $\sum r$, $\sum r^2$, $\sum r^3$; [[30 Definitions#Method of differences|differences]] telescope.

### Roots (30.4–30.5)
- $\sum\alpha = -\frac ba$, $\alpha\beta\gamma = -\frac da$.
- Substitute to transform roots.

### Common mistakes
- Not writing the conclusion of an induction proof.
- Sign of $\alpha\beta\gamma$ for a cubic.

### Links to related chapters
- [[01 Simple Notes|01 · Proof]]: other proof methods.
- [[39 Simple Notes|39 · Series and convergence]]: infinite sums.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 30})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
