---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "source"
tags: ["oc/ch38", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> **Source** [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Source Notes|◀ 37]] [[39 Source Notes|39 ▶]]

# 38 · Sequences and limits

> [!lede]
> The full notes for chapter 38, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 38 · Source Notes
> Written for this site from the Open University M103 text, the Siklos advanced problems collection and standard first-year analysis courses, with worked examples and exam links.
>
> **Read alongside:** CLP-2, section 3.1 (sequences); Siklos, the STEP problems on limits and inequalities.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 38})
```

## Contents
[[#38.1 Convergence|38.1]] · [[#38.2 Algebra of limits|38.2]] · [[#38.3 Squeeze theorem|38.3]] · [[#38.4 Monotone sequences and completeness|38.4]] · [[#38.5 Subsequences and Cauchy sequences|38.5]] · [[#38.6 Standard limits|38.6]]

## 38.1 Convergence

> [!sec]- Read 38.1
> $a_n \to L$ means: for every $\varepsilon > 0$ there is $N$ such that $|a_n - L| < \varepsilon$ for all $n > N$. Eventually every term lies within $\varepsilon$ of $L$, however small $\varepsilon$ is. Limits are unique.
>
> > [!example] $\frac1n \to 0$
> > Given $\varepsilon$, choose $N > \frac1\varepsilon$. Then $n > N \Rightarrow \frac1n < \varepsilon$.
>
> **Proving a limit from the definition** means: given $\varepsilon$, produce an $N$. Work backwards in rough to find $N$, then write the proof forwards.
>
> > [!example] $\dfrac{3n + 1}{n + 2} \to 3$
> > $\left|\frac{3n + 1}{n + 2} - 3\right| = \frac{5}{n + 2} < \frac5n$. Given $\varepsilon > 0$ choose $N > \frac5\varepsilon$; then for $n > N$, $\frac5n < \varepsilon$. ∎
>
> A convergent sequence is **bounded**, and its limit is **unique** (if $a_n \to L$ and $a_n \to M$ then $|L - M| \le |L - a_n| + |a_n - M| < 2\varepsilon$ for every $\varepsilon$).


## 38.2 Algebra of limits

> [!sec]- Read 38.2
> If $a_n \to a$ and $b_n \to b$ then $a_n + b_n \to a + b$, $a_nb_n \to ab$, and $\frac{a_n}{b_n} \to \frac ab$ if $b \ne 0$. Convergent sequences are **bounded**.
>
> The algebra of limits (sums, products, quotients with non-zero limit) lets you avoid $\varepsilon$ in practice: divide top and bottom by the dominant term.
>
> > [!example] $\displaystyle\lim\frac{2n^2 - 3n}{5n^2 + 1}$ and $\lim(\sqrt{n^2 + n} - n)$
> > First: divide by $n^2$: $\frac{2 - 3/n}{5 + 1/n^2} \to \frac25$. Second: multiply by the conjugate, $\frac{n}{\sqrt{n^2 + n} + n} = \frac{1}{\sqrt{1 + 1/n} + 1} \to \frac12$.


## 38.3 Squeeze theorem

> [!sec]- Read 38.3
> If $a_n \le b_n \le c_n$ and $a_n, c_n \to L$ then $b_n \to L$. E.g. $\frac{\sin n}{n} \to 0$.
>
> > [!example] $\dfrac{\sin n}{n} \to 0$ and $\sqrt[n]{n} \to 1$
> > $-\frac1n \le \frac{\sin n}{n} \le \frac1n$ and both bounds tend to $0$.
> > For $\sqrt[n]n$, write $\sqrt[n]n = 1 + h_n$ with $h_n \ge 0$. Then $n = (1 + h_n)^n \ge \binom n2h_n^2$, so $0 \le h_n \le \sqrt{\frac{2}{n - 1}} \to 0$. ∎


## 38.4 Monotone sequences and completeness

> [!sec]- Read 38.4
> The **completeness axiom**: every non-empty set of reals bounded above has a least upper bound (**supremum**). Consequence: every increasing sequence bounded above converges (to its supremum). E.g. $\left(1 + \frac1n\right)^n$ is increasing and bounded, so converges (to $e$).
>
> The **monotone convergence theorem** (a bounded increasing sequence converges, to its supremum) is equivalent to the completeness of $\mathbb R$. It is the standard tool for recursively defined sequences.
>
> > [!example] $a_1 = 1$, $a_{n+1} = \sqrt{2 + a_n}$
> > By induction $a_n < 2$ (if $a_n < 2$ then $a_{n+1} < \sqrt4 = 2$) and $a_n$ is increasing (as $a_{n+1}^2 - a_n^2 = 2 + a_n - a_n^2 = (2 - a_n)(1 + a_n) > 0$). So $a_n \to L$, and $L = \sqrt{2 + L}$ gives $L = 2$.


## 38.5 Subsequences and Cauchy sequences

> [!sec]- Read 38.5
> Every bounded sequence has a convergent subsequence (**Bolzano–Weierstrass**). A **Cauchy sequence** has terms eventually close to each other: $\forall\varepsilon\,\exists N: m, n > N \Rightarrow |a_m - a_n| < \varepsilon$. In $\mathbb R$, Cauchy ⇔ convergent.
>
> **Bolzano–Weierstrass**: every bounded sequence has a convergent subsequence. Consequence: in $\mathbb R$, a sequence converges iff it is **Cauchy** ($|a_m - a_n| < \varepsilon$ for all $m, n > N$), which lets you prove convergence without knowing the limit.
>
> > [!example] $(-1)^n$ diverges
> > The subsequences of even and odd terms converge to $1$ and $-1$. If the sequence converged, every subsequence would have the same limit.


## 38.6 Standard limits

> [!sec]- Read 38.6
> $x^n \to 0$ for $|x| < 1$; $n^{1/n} \to 1$; $\frac{n^k}{c^n} \to 0$ ($c > 1$); $\frac{c^n}{n!} \to 0$. A sequence **diverges to infinity** if for every $M$ eventually $a_n > M$.
>
> Hierarchy as $n \to \infty$: $\ln n \ll n^a \ll b^n \ll n! \ll n^n$ (for $a > 0$, $b > 1$), meaning each ratio tends to $0$. Also $\left(1 + \frac xn\right)^n \to e^x$ and $x^n \to 0$ for $|x| < 1$.
>
> > [!example] $\dfrac{n^{10}}{2^n} \to 0$
> > The ratio of consecutive terms is $\frac{(n + 1)^{10}}{2n^{10}} \to \frac12 < 1$, so eventually each term is less than $0.6$ times the one before, and the terms go to $0$ geometrically.

## Key Terms

[[38 Definitions#Convergent sequence|convergent sequence]], [[38 Definitions#Bounded sequence|bounded sequence]], [[38 Definitions#Monotone sequence|monotone sequence]], [[38 Definitions#Supremum|supremum]], [[38 Definitions#Completeness axiom|completeness axiom]], [[38 Definitions#Squeeze theorem|squeeze theorem]], [[38 Definitions#Bolzano–Weierstrass theorem|bolzano–weierstrass theorem]], [[38 Definitions#Cauchy sequence|cauchy sequence]]

## Summary

The $\varepsilon$–$N$ definition makes "tends to" precise; use algebra of limits, the squeeze theorem, monotone convergence and completeness.

---
Worked problems are in [[38 Practice Questions]] and the chapter paper is [[38 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 38})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
