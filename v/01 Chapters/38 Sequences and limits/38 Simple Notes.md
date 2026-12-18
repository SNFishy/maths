---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "simple"
tags: ["oc/ch38", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] **Simple** [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Simple Notes|◀ 37]] [[39 Simple Notes|39 ▶]]

# 38 · Sequences and limits (simple)

> [!lede]
> Chapter 38 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 38})
```

> [!oneline] In one sentence
> Converge means "for any tolerance, eventually within it"; bound sequences by simpler ones, and use monotone + bounded ⇒ convergent.

## What this chapter is about
This is the start of **analysis**: making "the sequence gets closer and closer to $L$" precise. The $\varepsilon$–$N$ definition turns that vague idea into something you can prove, and it underpins all of calculus.

## The ideas in plain words
### 38.1 Convergence
$a_n \to L$ means: for every $\varepsilon > 0$ there is an $N$ such that $|a_n - L| < \varepsilon$ whenever $n > N$. In words: however small a tolerance you choose, eventually **every** term stays within it. To prove it, start from $|a_n - L| < \varepsilon$ and work out how big $n$ must be.

### 38.2 Algebra of limits
If $a_n \to a$ and $b_n \to b$ then $a_n + b_n \to a + b$, $a_nb_n \to ab$, and $\frac{a_n}{b_n} \to \frac ab$ if $b \ne 0$. These let you find most limits without going back to $\varepsilon$.

### 38.3 Squeeze theorem
If $a_n \le b_n \le c_n$ and $a_n, c_n$ both tend to $L$, then so does $b_n$. Useful for things like $\frac{\sin n}{n}$, squeezed between $-\frac1n$ and $\frac1n$.

### 38.4 Monotone sequences and completeness
An increasing sequence that is bounded above converges (to its least upper bound). This depends on the **completeness** of the real numbers: every non-empty set bounded above has a supremum.

### 38.5 Subsequences and Cauchy sequences
Every bounded sequence has a convergent subsequence (Bolzano–Weierstrass). A sequence is **Cauchy** if its terms get close to **each other**; in $\mathbb R$, Cauchy and convergent mean the same thing.

### 38.6 Standard limits
$\frac1{n^p} \to 0$ for $p > 0$; $r^n \to 0$ for $|r| < 1$; $n^{1/n} \to 1$; $\left(1 + \frac xn\right)^n \to e^x$; and $\frac{n^k}{a^n} \to 0$ for $a > 1$ (exponentials beat powers).

## Worked example
> [!example] Prove $\dfrac{2n + 1}{n} \to 2$
> $\left|\frac{2n + 1}{n} - 2\right| = \frac1n$. Given $\varepsilon > 0$, choose $N > \frac1\varepsilon$. Then for $n > N$, $\frac1n < \frac1N < \varepsilon$. ∎

> [!example] Find $\displaystyle\lim\frac{3n^2 - n}{n^2 + 5}$
> Divide top and bottom by $n^2$: $\frac{3 - 1/n}{1 + 5/n^2} \to 3$.

## How exams test it
- $\varepsilon$–$N$ proofs for simple sequences.
- Show a recursive sequence is monotone and bounded, then find its limit.
- Prove that a sequence diverges (e.g. $(-1)^n$, using two subsequences).

## Quick summary

### Definition (38.1–38.2)
- [[38 Definitions#Convergent sequence|$\varepsilon$–$N$ definition]]; algebra of limits.

### Tools (38.3–38.5)
- [[38 Definitions#Squeeze theorem|Squeeze]]; monotone convergence from [[38 Definitions#Completeness axiom|completeness]].
- [[38 Definitions#Bolzano–Weierstrass theorem|Bolzano–Weierstrass]]; Cauchy ⇔ convergent in $\mathbb R$.

### Common mistakes
- Letting $N$ depend on $n$ (it may depend only on $\varepsilon$).
- Thinking bounded implies convergent ($(-1)^n$).

### Links to related chapters
- [[39 Simple Notes|39 · Series and convergence]]: sums of sequences.
- [[56 Simple Notes|56 · Metric spaces and topology]]: limits in general spaces.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 38})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
