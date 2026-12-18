---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 39
page: "source"
tags: ["oc/ch39", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 39"]]})
```

> [!tabs]
> **Source** [[39 Simple Notes|Simple]] [[39 Derivations|Proofs]] [[39 Flashcards|Flashcards]] [[39 Practice Questions|Questions]] [[39 Exam Paper|Paper]] [[39 Definitions|Defs]] [[39 Equations|Eqns]] [[38 Source Notes|◀ 38]] [[40 Source Notes|40 ▶]]

# 39 · Series and convergence

> [!lede]
> The full notes for chapter 39, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 39 · Source Notes
> Written for this site from the CLP-2 integral calculus text, the Open University M103 text and standard first-year analysis courses, with worked examples and exam links.
>
> **Read alongside:** CLP-2, sections 3.2–3.5 (series, convergence tests, absolute and conditional convergence, power series).; OpenStax *Calculus Volume 2*, sections 5.3–5.6 (divergence, integral, comparison, alternating, ratio and root tests)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 39})
```

## Contents
[[#39.1 Partial sums|39.1]] · [[#39.2 Positive series|39.2]] · [[#39.3 Ratio and root tests|39.3]] · [[#39.4 Alternating series and absolute convergence|39.4]] · [[#39.5 Power series|39.5]] · [[#39.6 Choosing a convergence test (after OpenStax 5.6)|39.6]]

## 39.1 Partial sums

> [!sec]- Read 39.1
> $\sum_{n=1}^\infty a_n$ **converges** to $S$ if the partial sums $S_N = \sum_{n=1}^N a_n \to S$. **Divergence test** (nth term test): if $a_n \not\to 0$ the series diverges. The converse is false: the **harmonic series** $\sum\frac1n$ diverges though $\frac1n \to 0$.
>
> $\sum a_n$ converges if its partial sums $S_N$ converge. **Divergence test**: if $a_n \not\to 0$ the series diverges; but $a_n \to 0$ does not guarantee convergence.
>
> > [!example] The harmonic series diverges
> > Group the terms: $1 + \frac12 + (\frac13 + \frac14) + (\frac15 + \cdots + \frac18) + \cdots \ge 1 + \frac12 + \frac12 + \frac12 + \cdots$, since each bracket is at least $\frac12$. So $S_{2^k} \ge 1 + \frac k2 \to \infty$. In fact $S_N \approx \ln N + 0.5772$.


## 39.2 Positive series

> [!sec]- Read 39.2
> - **$p$-series**: $\sum\frac{1}{n^p}$ converges iff $p > 1$.
> - **Comparison**: if $0 \le a_n \le b_n$ and $\sum b_n$ converges, so does $\sum a_n$.
> - **Limit comparison**: if $\frac{a_n}{b_n} \to L \in (0, \infty)$, they converge or diverge together.
> - **Integral test**: for decreasing positive $f$, $\sum f(n)$ and $\int_1^\infty f$ behave alike.
>
> For positive terms: **comparison** ($0 \le a_n \le b_n$ and $\sum b_n$ converges ⇒ $\sum a_n$ converges), **limit comparison** ($\frac{a_n}{b_n} \to$ a positive finite limit ⇒ same behaviour), **integral test** ($f$ positive decreasing: $\sum f(n)$ and $\int_1^\infty f$ converge together). The $p$-series $\sum n^{-p}$ converges iff $p > 1$.
>
> > [!example] $\sum\dfrac{n + 1}{n^3 + 2}$ and $\sum\dfrac{1}{n\ln n}$
> > First: compare with $\frac1{n^2}$; the ratio tends to $1$, so it converges. Second: $\int_2^\infty\frac{dx}{x\ln x} = [\ln\ln x]_2^\infty = \infty$, so it diverges, though very slowly.


## 39.3 Ratio and root tests

> [!sec]- Read 39.3
> If $\left|\frac{a_{n+1}}{a_n}\right| \to L$: $L < 1$ converges absolutely, $L > 1$ diverges, $L = 1$ inconclusive. The root test uses $|a_n|^{1/n} \to L$ the same way. Ratio test suits factorials and powers.
>
> > [!example] $\sum\frac{2^n}{n!}$
> > $\frac{a_{n+1}}{a_n} = \frac{2}{n + 1} \to 0 < 1$: converges (to $e^2 - 1$).
>
> Ratio test: if $\left|\frac{a_{n+1}}{a_n}\right| \to L$ then $L < 1$ converges absolutely, $L > 1$ diverges, $L = 1$ tells you nothing (both $\sum\frac1n$ and $\sum\frac1{n^2}$ give $L = 1$). Best for factorials and exponentials. The root test uses $|a_n|^{1/n}$ and is best for $n$th powers.
>
> > [!example] $\sum\dfrac{n!}{n^n}$
> > $\frac{a_{n+1}}{a_n} = \frac{(n + 1)!}{(n + 1)^{n+1}}\cdot\frac{n^n}{n!} = \left(\frac{n}{n + 1}\right)^n \to \frac1e < 1$: converges.


## 39.4 Alternating series and absolute convergence

> [!sec]- Read 39.4
> **Alternating series test**: if $b_n$ decreases to 0 then $\sum(-1)^nb_n$ converges. $\sum a_n$ is **absolutely convergent** if $\sum|a_n|$ converges (this implies convergence); **conditionally convergent** if it converges but not absolutely, like $\sum\frac{(-1)^{n+1}}{n} = \ln2$. Rearranging a conditionally convergent series can change its sum (Riemann).
>
> **Alternating series test**: if $b_n$ decreases to $0$ then $\sum(-1)^nb_n$ converges, and the error after $N$ terms is at most $b_{N+1}$. A series that converges but not absolutely (e.g. $\sum\frac{(-1)^{n+1}}{n} = \ln2$) is **conditionally convergent**, and by Riemann's rearrangement theorem it can be reordered to sum to anything.
>
> > [!example] How many terms of $\sum\frac{(-1)^n}{n!}$ give $e^{-1}$ to 6 d.p.?
> > Need $\frac{1}{(N + 1)!} < 5\times10^{-7}$: $10! = 3628800$, so $N + 1 = 10$, i.e. terms up to $n = 9$.


## 39.5 Power series

> [!sec]- Read 39.5
> $\sum c_n(x - a)^n$ converges for $|x - a| < R$ and diverges for $|x - a| > R$, where the **radius of convergence** $R = \lim\left|\frac{c_n}{c_{n+1}}\right|$ when it exists. Check endpoints separately. Inside $R$ you can differentiate and integrate term by term.
>
> A power series $\sum c_nx^n$ converges for $|x| < R$ and diverges for $|x| > R$; test the endpoints separately. Find $R$ with the ratio test: $R = \lim\left|\frac{c_n}{c_{n+1}}\right|$ when that exists. Inside the radius you can differentiate and integrate term by term.
>
> > [!example] Interval of convergence of $\sum\dfrac{(x - 2)^n}{n3^n}$
> > Ratio gives $\frac{|x - 2|}{3} < 1$, so $-1 < x < 5$. At $x = 5$: $\sum\frac1n$, diverges. At $x = -1$: $\sum\frac{(-1)^n}{n}$, converges. Interval $[-1, 5)$.
>
> > [!example] Sum $\sum_{n\ge1}nx^n$
> > Differentiate $\sum x^n = \frac{1}{1 - x}$: $\sum nx^{n-1} = \frac1{(1 - x)^2}$, so $\sum nx^n = \frac{x}{(1 - x)^2}$ for $|x| < 1$. With $x = \frac12$: $\sum\frac{n}{2^n} = 2$.


## 39.6 Choosing a convergence test (after OpenStax 5.6)

> [!sec]- Read 39.6
> OpenStax ends its series chapter with a strategy. Ask in this order:
>
> 1. Do the terms tend to $0$? If not, the series **diverges** (the divergence test). If they do, you learn nothing yet.
> 2. Is it a known type? Geometric $\sum r^n$ converges when $|r| < 1$; a $p$-series $\sum \frac{1}{n^p}$ when $p > 1$.
> 3. Does it look like a known type? Use **comparison** or **limit comparison**.
> 4. Factorials or $n$th powers? Use the **ratio test**: $L = \lim \left|\frac{a_{n+1}}{a_n}\right|$; $L < 1$ converges, $L > 1$ diverges, $L = 1$ tells you nothing.
> 5. Signs alternate? Use the **alternating series test**.
>
> > [!example] Two ratio tests
> > $\sum \dfrac{n}{2^n}$: $\dfrac{a_{n+1}}{a_n} = \dfrac{n + 1}{2n} \to \dfrac12 < 1$, so it converges (its sum is in fact $2$).
> > $\sum \dfrac{n!}{n^n}$: $\dfrac{a_{n+1}}{a_n} = \left(\dfrac{n}{n + 1}\right)^n \to \dfrac1e < 1$, so it converges too.

## Key Terms

[[39 Definitions#Convergent series|convergent series]], [[39 Definitions#Harmonic series|harmonic series]], [[39 Definitions#p-series|p-series]], [[39 Definitions#Ratio test|ratio test]], [[39 Definitions#Absolute convergence|absolute convergence]], [[39 Definitions#Conditional convergence|conditional convergence]], [[39 Definitions#Radius of convergence|radius of convergence]]

## Summary

An infinite series converges if its partial sums do; test with comparison, ratio, root, integral and alternating series tests, and find radii of convergence.

---
Worked problems are in [[39 Practice Questions]] and the chapter paper is [[39 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 39})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 39, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
