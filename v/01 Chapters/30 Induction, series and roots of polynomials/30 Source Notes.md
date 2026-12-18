---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 30
page: "source"
tags: ["oc/ch30", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 30"]]})
```

> [!tabs]
> **Source** [[30 Simple Notes|Simple]] [[30 Derivations|Proofs]] [[30 Flashcards|Flashcards]] [[30 Practice Questions|Questions]] [[30 Exam Paper|Paper]] [[30 Definitions|Defs]] [[30 Equations|Eqns]] [[29 Source Notes|◀ 29]] [[31 Source Notes|31 ▶]]

# 30 · Induction, series and roots of polynomials

> [!lede]
> The full notes for chapter 30, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 30 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and the Siklos advanced problems collection, with worked examples and exam links.
>
> **Read alongside:** Siklos, *Advanced Problems in Mathematics*, the STEP problems on induction, sums and roots of polynomials.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 30})
```

## Contents
[[#30.1 Proof by induction|30.1]] · [[#30.2 Standard sums|30.2]] · [[#30.3 Method of differences|30.3]] · [[#30.4 Roots and coefficients|30.4]] · [[#30.5 Transformed roots|30.5]]

## 30.1 Proof by induction

> [!sec]- Read 30.1
> To prove $P(n)$ for all $n \ge 1$: **basis** – show $P(1)$; **inductive step** – assume $P(k)$ and deduce $P(k + 1)$; **conclusion** – since $P(1)$ is true and $P(k) \Rightarrow P(k + 1)$, $P(n)$ is true for all $n \ge 1$. Used for sums, divisibility, matrix powers and recurrences.
>
> > [!example] $6^n - 1$ is divisible by 5
> > $n = 1$: 5. Assume $6^k - 1 = 5m$. Then $6^{k+1} - 1 = 6(5m + 1) - 1 = 30m + 5 = 5(6m + 1)$.
>
> Induction works like dominoes: the basis knocks over the first, and the inductive step shows each one knocks over the next. In the inductive step you must **use** the assumption $P(k)$; write down clearly what you are assuming and what you are aiming for.
>
> > [!example] Divisibility: $7^n - 3^n$ is divisible by $4$
> > $n = 1$: $4$. ✓ Assume $7^k - 3^k = 4m$. Then $7^{k+1} - 3^{k+1} = 7\cdot7^k - 3\cdot3^k = 7(7^k - 3^k) + 4\cdot3^k = 28m + 4\cdot3^k$, a multiple of $4$. ∎
>
> > [!example] Matrices: $\begin{pmatrix}1 & 1\\0 & 1\end{pmatrix}^n = \begin{pmatrix}1 & n\\0 & 1\end{pmatrix}$
> > True for $n = 1$. If true for $k$, multiply by the matrix once more: $\begin{pmatrix}1 & k\\0 & 1\end{pmatrix}\begin{pmatrix}1 & 1\\0 & 1\end{pmatrix} = \begin{pmatrix}1 & k + 1\\0 & 1\end{pmatrix}$. ∎


## 30.2 Standard sums

> [!sec]- Read 30.2
> $\sum_{r=1}^n r = \frac12n(n + 1)$, $\sum r^2 = \frac16n(n + 1)(2n + 1)$, $\sum r^3 = \frac14n^2(n + 1)^2$. Use linearity: $\sum(ar^2 + br) = a\sum r^2 + b\sum r$. For $\sum_{r=k}^n$ subtract $\sum_{r=1}^{k-1}$.
>
> > [!example] $\displaystyle\sum_{r=1}^n r(r + 2)$
> > $\sum r^2 + 2\sum r = \frac16n(n + 1)(2n + 1) + n(n + 1) = \frac16n(n + 1)(2n + 7)$. Check with $n = 1$: $3$ ✓.
>
> > [!example] Sums not starting at $1$
> > $\sum_{r=n+1}^{2n} r^2 = \sum_1^{2n} - \sum_1^{n} = \frac{2n(2n + 1)(4n + 1)}{6} - \frac{n(n + 1)(2n + 1)}{6} = \frac{n(2n + 1)(7n + 1)}{6}$.


## 30.3 Method of differences

> [!sec]- Read 30.3
> If $u_r = f(r) - f(r + 1)$ then $\sum_{r=1}^n u_r = f(1) - f(n + 1)$: the middle terms cancel (**telescoping**). Partial fractions often produce this form: $\frac{1}{r(r + 1)} = \frac1r - \frac1{r + 1}$, so $\sum_{r=1}^n\frac{1}{r(r + 1)} = 1 - \frac1{n + 1}$.
>
> > [!example] $\displaystyle\sum_{r=1}^n\frac{1}{r(r + 2)}$
> > $\frac{1}{r(r + 2)} = \frac12\left(\frac1r - \frac1{r + 2}\right)$. Writing out the terms, everything cancels except $\frac12\left(1 + \frac12 - \frac{1}{n + 1} - \frac{1}{n + 2}\right)$. As $n \to \infty$ the sum tends to $\frac34$. When the gap is $2$, **two** terms survive at each end.


## 30.4 Roots and coefficients

> [!sec]- Read 30.4
> For $ax^2 + bx + c$ with roots $\alpha, \beta$: $\alpha + \beta = -\frac ba$, $\alpha\beta = \frac ca$. For a cubic $ax^3 + bx^2 + cx + d$: $\sum\alpha = -\frac ba$, $\sum\alpha\beta = \frac ca$, $\alpha\beta\gamma = -\frac da$. For a quartic the products alternate in sign similarly. Useful: $\alpha^2 + \beta^2 + \gamma^2 = (\sum\alpha)^2 - 2\sum\alpha\beta$.
>
> For a cubic $ax^3 + bx^2 + cx + d$: $\alpha + \beta + \gamma = -\frac ba$, $\alpha\beta + \beta\gamma + \gamma\alpha = \frac ca$, $\alpha\beta\gamma = -\frac da$. For a quartic the signs alternate the same way. Symmetric expressions are written in terms of these: $\alpha^2 + \beta^2 + \gamma^2 = (\sum\alpha)^2 - 2\sum\alpha\beta$; $\frac1\alpha + \frac1\beta + \frac1\gamma = \frac{\sum\alpha\beta}{\alpha\beta\gamma}$.
>
> > [!example] Roots in arithmetic progression
> > The roots of $x^3 - 12x^2 + 39x + k = 0$ are in AP: $a - d, a, a + d$. Sum $3a = 12$, $a = 4$. Pair sum $3a^2 - d^2 = 39 \Rightarrow d^2 = 9$. Roots $1, 4, 7$; product $28 = -k$, $k = -28$.


## 30.5 Transformed roots

> [!sec]- Read 30.5
> To find an equation with roots $2\alpha, 2\beta, \ldots$ substitute $x = \frac u2$; for roots $\alpha + 1$ substitute $x = u - 1$; for $\alpha^2$ substitute $x = \sqrt u$ and square to remove roots.
>
> > [!example] Equation with roots $\alpha^2, \beta^2, \gamma^2$
> > If $\alpha, \beta, \gamma$ are roots of $x^3 + 2x - 5 = 0$, put $u = x^2$, $x = \sqrt u$: $u\sqrt u + 2\sqrt u = 5 \Rightarrow \sqrt u(u + 2) = 5$. Square: $u(u + 2)^2 = 25$, i.e. $u^3 + 4u^2 + 4u - 25 = 0$.

## Key Terms

[[30 Definitions#Proof by induction|proof by induction]], [[30 Definitions#Basis case|basis case]], [[30 Definitions#Inductive step|inductive step]], [[30 Definitions#Method of differences|method of differences]], [[30 Definitions#Telescoping sum|telescoping sum]], [[30 Definitions#Symmetric function of roots|symmetric function of roots]]

## Summary

Prove statements for all $n$ by induction, sum series with standard results and the method of differences, and link roots to coefficients.

---
Worked problems are in [[30 Practice Questions]] and the chapter paper is [[30 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 30})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 30, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
