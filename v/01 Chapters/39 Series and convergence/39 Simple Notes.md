---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "simple"
tags: ["oc/ch39", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> [[39 Source Notes|Source]] **Simple** [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Simple Notes|◀ 38]] [[40 Simple Notes|40 ▶]]

# 39 · Series and convergence (simple)

> [!lede]
> Chapter 39 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 39})
```

> [!oneline] In one sentence
> Check $a_n \to 0$ first, then choose a test: comparison or $p$-series for powers, ratio for factorials, alternating test for sign changes.

## What this chapter is about
An infinite series $\sum a_n$ has a sum only if its partial sums settle down to a limit. This chapter gives the tests that decide whether a series converges, and introduces power series, which are infinite polynomials.

## The ideas in plain words
### 39.1 Partial sums
$S_N = a_1 + \dots + a_N$. The series converges if $S_N$ tends to a limit. If $a_n \not\to 0$ the series **diverges**, but $a_n \to 0$ is not enough: $\sum\frac1n$ diverges.

### 39.2 Positive series
For positive terms, use **comparison** with a known series: $\sum\frac{1}{n^p}$ converges exactly when $p > 1$, $\sum r^n$ when $|r| < 1$. The **integral test** compares with $\int f(x)\,dx$.

### 39.3 Ratio and root tests
$L = \lim\left|\frac{a_{n+1}}{a_n}\right|$ (or $\lim|a_n|^{1/n}$): $L < 1$ converges, $L > 1$ diverges, $L = 1$ tells you nothing. Best for factorials and powers.

### 39.4 Alternating series and absolute convergence
If the terms alternate in sign and decrease to $0$, the series converges (Leibniz test). A series is **absolutely convergent** if $\sum|a_n|$ converges; that implies convergence. $\sum\frac{(-1)^n}{n}$ converges but not absolutely.

### 39.5 Power series
$\sum c_nx^n$ converges for $|x| < R$, the **radius of convergence**, found with the ratio test. Check the endpoints $x = \pm R$ separately.

## Worked example
> [!example] Does $\sum\dfrac{n^2}{3^n}$ converge?
> Ratio: $\frac{(n + 1)^2}{3n^2} \to \frac13 < 1$. Yes.

> [!example] Radius of convergence of $\sum\dfrac{x^n}{n2^n}$
> $\left|\frac{a_{n+1}}{a_n}\right| = \frac{n}{2(n + 1)}|x| \to \frac{|x|}{2}$, so $R = 2$. At $x = 2$ it is $\sum\frac1n$ (diverges); at $x = -2$ it is alternating (converges).

## How exams test it
- Decide convergence, naming and justifying the test.
- Absolute versus conditional convergence.
- Radius and interval of convergence of a power series.

## Quick summary

### Basics (39.1–39.2)
- [[39 Definitions#Convergent series|Converges]] means partial sums converge.
- [[39 Definitions#p-series|$p$-series]] converges iff $p > 1$.

### Tests (39.3–39.4)
- [[39 Definitions#Ratio test|Ratio]] $< 1$ converges; $= 1$ says nothing.
- [[39 Definitions#Absolute convergence|Absolute]] ⇒ convergent.

### Power series (39.5)
- [[39 Definitions#Radius of convergence|Radius]] from the ratio test; check endpoints.

### Common mistakes
- Concluding convergence from $a_n \to 0$.
- Using the ratio test when $L = 1$.

### Links to related chapters
- [[32 Simple Notes|32 · Maclaurin series and limits]]: power series of functions.
- [[54 Simple Notes|54 · Fourier series and PDEs]]: series of sines and cosines.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 39})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
