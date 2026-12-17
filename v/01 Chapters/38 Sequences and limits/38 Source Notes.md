---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "source"
tags: ["oc/ch38", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> **Source** [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Source Notes|◀ 37]] [[39 Source Notes|39 ▶]]

# 38 · Sequences and limits

> [!lede]
> The full notes for chapter 38, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 38 · Source Notes
> Written for this site from the Open University M103 text, the Siklos advanced problems collection and standard first-year analysis courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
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


## 38.2 Algebra of limits

> [!sec]- Read 38.2
> If $a_n \to a$ and $b_n \to b$ then $a_n + b_n \to a + b$, $a_nb_n \to ab$, and $\frac{a_n}{b_n} \to \frac ab$ if $b \ne 0$. Convergent sequences are **bounded**.


## 38.3 Squeeze theorem

> [!sec]- Read 38.3
> If $a_n \le b_n \le c_n$ and $a_n, c_n \to L$ then $b_n \to L$. E.g. $\frac{\sin n}{n} \to 0$.


## 38.4 Monotone sequences and completeness

> [!sec]- Read 38.4
> The **completeness axiom**: every non-empty set of reals bounded above has a least upper bound (**supremum**). Consequence: every increasing sequence bounded above converges (to its supremum). E.g. $\left(1 + \frac1n\right)^n$ is increasing and bounded, so converges (to $e$).


## 38.5 Subsequences and Cauchy sequences

> [!sec]- Read 38.5
> Every bounded sequence has a convergent subsequence (**Bolzano–Weierstrass**). A **Cauchy sequence** has terms eventually close to each other: $\forall\varepsilon\,\exists N: m, n > N \Rightarrow |a_m - a_n| < \varepsilon$. In $\mathbb R$, Cauchy ⇔ convergent.


## 38.6 Standard limits

> [!sec]- Read 38.6
> $x^n \to 0$ for $|x| < 1$; $n^{1/n} \to 1$; $\frac{n^k}{c^n} \to 0$ ($c > 1$); $\frac{c^n}{n!} \to 0$. A sequence **diverges to infinity** if for every $M$ eventually $a_n > M$.

## Key Terms

[[38 Definitions#Convergent sequence|convergent sequence]], [[38 Definitions#Bounded sequence|bounded sequence]], [[38 Definitions#Monotone sequence|monotone sequence]], [[38 Definitions#Supremum|supremum]], [[38 Definitions#Completeness axiom|completeness axiom]], [[38 Definitions#Squeeze theorem|squeeze theorem]], [[38 Definitions#Bolzano–Weierstrass theorem|bolzano–weierstrass theorem]], [[38 Definitions#Cauchy sequence|cauchy sequence]]

## Summary

The $\varepsilon$–$N$ definition makes "tends to" precise; use algebra of limits, the squeeze theorem, monotone convergence and completeness.

---
Worked problems are in [[38 Practice Questions]] and the chapter paper is [[38 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 38})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
