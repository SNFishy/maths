---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "source"
tags: ["oc/ch39", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> **Source** [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Source Notes|◀ 38]] [[40 Source Notes|40 ▶]]

# 39 · Series and convergence

> [!lede]
> The full notes for chapter 39, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 39 · Source Notes
> Written for this site from the CLP-2 integral calculus text, the Open University M103 text and standard first-year analysis courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 39})
```

## Contents
[[#39.1 Partial sums|39.1]] · [[#39.2 Positive series|39.2]] · [[#39.3 Ratio and root tests|39.3]] · [[#39.4 Alternating series and absolute convergence|39.4]] · [[#39.5 Power series|39.5]]

## 39.1 Partial sums

> [!sec]- Read 39.1
> $\sum_{n=1}^\infty a_n$ **converges** to $S$ if the partial sums $S_N = \sum_{n=1}^N a_n \to S$. **Divergence test** (nth term test): if $a_n \not\to 0$ the series diverges. The converse is false: the **harmonic series** $\sum\frac1n$ diverges though $\frac1n \to 0$.


## 39.2 Positive series

> [!sec]- Read 39.2
> - **$p$-series**: $\sum\frac{1}{n^p}$ converges iff $p > 1$.
> - **Comparison**: if $0 \le a_n \le b_n$ and $\sum b_n$ converges, so does $\sum a_n$.
> - **Limit comparison**: if $\frac{a_n}{b_n} \to L \in (0, \infty)$, they converge or diverge together.
> - **Integral test**: for decreasing positive $f$, $\sum f(n)$ and $\int_1^\infty f$ behave alike.


## 39.3 Ratio and root tests

> [!sec]- Read 39.3
> If $\left|\frac{a_{n+1}}{a_n}\right| \to L$: $L < 1$ converges absolutely, $L > 1$ diverges, $L = 1$ inconclusive. The root test uses $|a_n|^{1/n} \to L$ the same way. Ratio test suits factorials and powers.
>
> > [!example] $\sum\frac{2^n}{n!}$
> > $\frac{a_{n+1}}{a_n} = \frac{2}{n + 1} \to 0 < 1$: converges (to $e^2 - 1$).


## 39.4 Alternating series and absolute convergence

> [!sec]- Read 39.4
> **Alternating series test**: if $b_n$ decreases to 0 then $\sum(-1)^nb_n$ converges. $\sum a_n$ is **absolutely convergent** if $\sum|a_n|$ converges (this implies convergence); **conditionally convergent** if it converges but not absolutely, like $\sum\frac{(-1)^{n+1}}{n} = \ln2$. Rearranging a conditionally convergent series can change its sum (Riemann).


## 39.5 Power series

> [!sec]- Read 39.5
> $\sum c_n(x - a)^n$ converges for $|x - a| < R$ and diverges for $|x - a| > R$, where the **radius of convergence** $R = \lim\left|\frac{c_n}{c_{n+1}}\right|$ when it exists. Check endpoints separately. Inside $R$ you can differentiate and integrate term by term.

## Key Terms

[[39 Definitions#Convergent series|convergent series]], [[39 Definitions#Harmonic series|harmonic series]], [[39 Definitions#p-series|p-series]], [[39 Definitions#Ratio test|ratio test]], [[39 Definitions#Absolute convergence|absolute convergence]], [[39 Definitions#Conditional convergence|conditional convergence]], [[39 Definitions#Radius of convergence|radius of convergence]]

## Summary

An infinite series converges if its partial sums do; test with comparison, ratio, root, integral and alternating series tests, and find radii of convergence.

---
Worked problems are in [[39 Practice Questions]] and the chapter paper is [[39 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 39})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
