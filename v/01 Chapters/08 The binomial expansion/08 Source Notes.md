---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 8
page: "source"
tags: ["oc/ch08", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> **Source** [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Source Notes|◀ 7]] [[09 Source Notes|9 ▶]]

# 8 · The binomial expansion

> [!lede]
> The full notes for chapter 8, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 8 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 8; Cambridge Pure Mathematics 1, chapter 3 (the binomial expansion); Siklos, the STEP problems on binomial coefficients.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 8})
```

## Contents
[[#8.1 Pascal's triangle and $\binom nr$|8.1]] · [[#8.2 The binomial theorem|8.2]] · [[#8.3 Using expansions|8.3]]

## 8.1 Pascal's triangle and $\binom nr$

> [!sec]- Read 8.1
> Expanding $(a + b)^n$ gives coefficients from **Pascal's triangle**, where each entry is the sum of the two above. The $r$th entry of row $n$ (counting from 0) is the **binomial coefficient**
> $$\binom nr = {}^nC_r = \frac{n!}{r!\,(n - r)!},$$
> where $n! = n(n-1)\cdots 2 \cdot 1$ and $0! = 1$. $\binom nr$ also counts the ways to choose $r$ objects from $n$.
>
> $\binom nr = \frac{n!}{r!(n - r)!}$ counts the ways to choose $r$ objects from $n$. Pascal's triangle builds them by $\binom{n}{r} + \binom{n}{r + 1} = \binom{n + 1}{r + 1}$ (each entry is the sum of the two above). The symmetry $\binom nr = \binom n{n - r}$ says choosing $r$ to take is the same as choosing $n - r$ to leave.


## 8.2 The binomial theorem

> [!sec]- Read 8.2
> For a positive integer $n$:
> $$(a + b)^n = a^n + \binom n1a^{n-1}b + \binom n2a^{n-2}b^2 + \cdots + b^n.$$
> The **general term** is $\binom nr a^{n-r}b^r$. Powers of $a$ go down, powers of $b$ go up, and each term's powers add to $n$.
>
> > [!example] Coefficient of $x^3$ in $(2 - 3x)^5$
> > Term with $r = 3$: $\binom53 2^2(-3x)^3 = 10 \times 4 \times (-27)x^3 = -1080x^3$.
>
> Keep the sign and the coefficient of $x$ inside the bracket: $(-3x)^3 = -27x^3$, not $-3x^3$.
>
> $(a + b)^n = \sum_{r=0}^{n}\binom nr a^{n-r}b^r$. Each term picks $b$ from $r$ of the $n$ brackets and $a$ from the rest, and there are $\binom nr$ ways to choose which. The general term is the most useful piece: you rarely need the whole expansion.
>
> > [!example] Find the coefficient of $x^4$ in $(3 - 2x)^7$
> > Term with $r = 4$: $\binom74 3^3(-2x)^4 = 35 \times 27 \times 16x^4 = 15120x^4$. Keep the sign inside the bracket: $(-2)^4$ is positive.
>
> > [!example] Find the term independent of $x$ in $\left(x^2 - \dfrac{2}{x}\right)^{9}$
> > General term $\binom9r(x^2)^{9-r}\left(-\frac2x\right)^r = \binom9r(-2)^rx^{18 - 3r}$. Need $18 - 3r = 0$, $r = 6$: $\binom96 \times 64 = 84 \times 64 = 5376$.


## 8.3 Using expansions

> [!sec]- Read 8.3
> - **Approximations**: $(1 + x)^n \approx 1 + nx + \binom n2x^2$ for small $x$, e.g. $1.02^{10}$ with $x = 0.02$.
> - **Products**: to find a coefficient in $(1 + 2x)(1 - x)^6$, combine the terms of each bracket that multiply to the wanted power.
>
> Expansions give quick approximations: if $x$ is small, high powers are negligible. Choose $x$ so the bracket matches the number you want.
>
> > [!example] Use the first three terms of $(1 + 2x)^{8}$ to estimate $1.02^8$
> > $(1 + 2x)^8 \approx 1 + 16x + 112x^2$. With $x = 0.01$: $1 + 0.16 + 0.0112 = 1.1712$ (true value $1.17166\ldots$).
>
> > [!example] In $(1 + kx)^n$ the coefficients of $x$ and $x^2$ are $12$ and $60$. Find $k$ and $n$
> > $nk = 12$ and $\binom n2k^2 = \frac{n(n - 1)}2k^2 = 60$. Then $\frac{(nk)^2(n - 1)}{2n} = 60 \Rightarrow \frac{144(n - 1)}{2n} = 60 \Rightarrow 72n - 72 = 60n \Rightarrow n = 6$, $k = 2$.

## Key Terms

[[08 Definitions#Factorial|factorial]], [[08 Definitions#Binomial coefficient|binomial coefficient]], [[08 Definitions#Pascal's triangle|pascal's triangle]], [[08 Definitions#General term|general term]]

## Summary

$(a + b)^n = \sum \binom nr a^{n-r}b^r$, with coefficients from Pascal's triangle or $\binom nr = \frac{n!}{r!(n-r)!}$.

---
Worked problems are in [[08 Practice Questions]] and the chapter paper is [[08 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 8})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 8, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
