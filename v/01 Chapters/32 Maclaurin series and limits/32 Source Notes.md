---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "source"
tags: ["oc/ch32", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> **Source** [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Source Notes|◀ 31]] [[33 Source Notes|33 ▶]]

# 32 · Maclaurin series and limits

> [!lede]
> The full notes for chapter 32, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 32 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and the CLP-2 integral calculus text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 32})
```

## Contents
[[#32.1 Maclaurin series|32.1]] · [[#32.2 Standard series|32.2]] · [[#32.3 Combining series|32.3]] · [[#32.4 Limits|32.4]] · [[#32.5 Improper integrals|32.5]]

## 32.1 Maclaurin series

> [!sec]- Read 32.1
> If $f$ can be differentiated repeatedly at 0, $f(x) = f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \cdots + \frac{f^{(r)}(0)}{r!}x^r + \cdots$, valid for $x$ in some **interval of convergence**. Truncating gives a polynomial approximation near $x = 0$.


## 32.2 Standard series

> [!sec]- Read 32.2
> $e^x = \sum\frac{x^r}{r!}$ (all $x$); $\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots$; $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$ (all $x$); $\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$ ($-1 < x \le 1$); $(1 + x)^n = 1 + nx + \frac{n(n - 1)}{2!}x^2 + \cdots$ ($|x| < 1$).


## 32.3 Combining series

> [!sec]- Read 32.3
> Substitute ($e^{2x}$: replace $x$ by $2x$), multiply series (e.g. $e^x\sin x$), differentiate or integrate term by term. Validity changes with substitution: $\ln(1 + 3x)$ needs $-\frac13 < x \le \frac13$.
>
> > [!example] $e^x\cos x$ up to $x^3$
> > $(1 + x + \frac{x^2}2 + \frac{x^3}6)(1 - \frac{x^2}2) = 1 + x - \frac{x^3}{3} + \cdots$.


## 32.4 Limits

> [!sec]- Read 32.4
> Series turn awkward limits into polynomials: $\frac{\sin x}{x} = 1 - \frac{x^2}{6} + \cdots \to 1$; $\frac{1 - \cos x}{x^2} \to \frac12$. Also know $x^ke^{-x} \to 0$ as $x \to \infty$ and $x^k\ln x \to 0$ as $x \to 0^+$ ($k > 0$).


## 32.5 Improper integrals

> [!sec]- Read 32.5
> An integral with an infinite limit or an unbounded integrand is **improper**; evaluate it as a limit, e.g. $\int_1^\infty\frac{dx}{x^2} = \lim_{t\to\infty}\left(1 - \frac1t\right) = 1$. It **converges** if the limit exists.

## Key Terms

[[32 Definitions#Maclaurin series|maclaurin series]], [[32 Definitions#Interval of convergence|interval of convergence]], [[32 Definitions#Taylor series|taylor series]], [[32 Definitions#Improper integral|improper integral]], [[32 Definitions#Limit|limit]]

## Summary

Approximate functions by polynomials built from their derivatives at 0, combine standard series, and use them to find limits.

---
Worked problems are in [[32 Practice Questions]] and the chapter paper is [[32 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
