---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 5
page: "source"
tags: ["oc/ch05", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> **Source** [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Source Notes|◀ 4]] [[06 Source Notes|6 ▶]]

# 5 · Polynomials and the factor theorem

> [!lede]
> The full notes for chapter 5, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 5 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 7 (algebraic division, factor theorem); Cambridge Pure Mathematics 1, chapter 1.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 5})
```

## Contents
[[#5.1 Polynomials|5.1]] · [[#5.2 Algebraic division|5.2]] · [[#5.3 The factor and remainder theorems|5.3]] · [[#5.4 Sketching polynomials|5.4]]

## 5.1 Polynomials

> [!sec]- Read 5.1
> A **polynomial** is a sum of terms $a_nx^n + \cdots + a_1x + a_0$ with whole-number powers. Its **degree** is the highest power: a cubic has degree 3. Polynomials are added by collecting like terms and multiplied by expanding every term of one bracket with every term of the other.
>
> A polynomial is a sum of non-negative integer powers of $x$ with constant coefficients. Its **degree** is the highest power. A degree-$n$ polynomial has at most $n$ real roots and its graph has at most $n - 1$ turning points. Two polynomials are equal for all $x$ only if all their coefficients match; this "comparing coefficients" is a powerful tool.
>
> > [!example] Find $A$, $B$, $C$ with $x^2 + 5x + 1 \equiv A(x + 2)^2 + B(x + 2) + C$
> > Put $x = -2$: $C = -5$. Compare $x^2$: $A = 1$. Compare $x$: $5 = 4A + B$, so $B = 1$.


## 5.2 Algebraic division

> [!sec]- Read 5.2
> Dividing $f(x)$ by $(x - a)$ gives a **quotient** $q(x)$ and **remainder** $r$: $f(x) = (x - a)q(x) + r$. Use long division, or compare coefficients.
>
> > [!example] Divide $x^3 - 2x^2 - 5x + 6$ by $(x - 1)$
> > $x^3 \div x = x^2$; subtract $x^2(x - 1)$ to get $-x^2 - 5x$; $-x$; subtract to get $-6x + 6$; $-6$; remainder 0. Quotient $x^2 - x - 6$.
>
> Long division (or a grid / synthetic method) divides $f(x)$ by $(x - a)$ to give a quotient $q(x)$ and a remainder: $f(x) = (x - a)q(x) + r$. Keep zero coefficients as placeholders: write $x^3 - 7x + 6$ as $x^3 + 0x^2 - 7x + 6$.
>
> > [!example] Divide $2x^3 - 3x^2 - 11x + 6$ by $(x - 3)$
> > $2x^2$: subtract $2x^3 - 6x^2$, leaves $3x^2 - 11x$. $+3x$: subtract $3x^2 - 9x$, leaves $-2x + 6$. $-2$: subtract $-2x + 6$, leaves $0$. Quotient $2x^2 + 3x - 2 = (2x - 1)(x + 2)$, so $2x^3 - 3x^2 - 11x + 6 = (x - 3)(2x - 1)(x + 2)$.


## 5.3 The factor and remainder theorems

> [!sec]- Read 5.3
> **Remainder theorem**: the remainder when $f(x)$ is divided by $(x - a)$ is $f(a)$. Put $x = a$ in $f(x) = (x - a)q(x) + r$.
>
> **Factor theorem**: $(x - a)$ is a factor of $f(x)$ exactly when $f(a) = 0$. More generally $(ax - b)$ is a factor when $f\!\left(\frac ba\right) = 0$.
>
> > [!example] Fully factorise $f(x) = 2x^3 + x^2 - 13x + 6$
> > Try factors of 6: $f(2) = 16 + 4 - 26 + 6 = 0$, so $(x - 2)$ is a factor. Divide: $2x^2 + 5x - 3 = (2x - 1)(x + 3)$. So $f(x) = (x - 2)(2x - 1)(x + 3)$.
>
> To find an unknown coefficient, set $f(a) = 0$ (factor) or $f(a) = r$ (remainder) and solve.
>
> **Remainder theorem**: dividing $f(x)$ by $(x - a)$ leaves remainder $f(a)$ (put $x = a$ in $f(x) = (x - a)q(x) + r$). **Factor theorem**: $(x - a)$ is a factor exactly when $f(a) = 0$. More generally $(ax - b)$ is a factor when $f\!\left(\frac ba\right) = 0$. To factorise a cubic, try $x = \pm1, \pm2, \dots$ (divisors of the constant term) until $f(a) = 0$, then divide.
>
> > [!example] $f(x) = x^3 + px^2 + qx - 6$ has a factor $(x - 2)$ and leaves remainder $-12$ on division by $(x + 1)$. Find $p$ and $q$
> > $f(2) = 8 + 4p + 2q - 6 = 0 \Rightarrow 2p + q = -1$. $f(-1) = -1 + p - q - 6 = -12 \Rightarrow p - q = -5$. Adding: $3p = -6$, $p = -2$, $q = 3$.


## 5.4 Sketching polynomials

> [!sec]- Read 5.4
> From the factorised form you can read the **roots**. A single root crosses the axis, a squared (repeated) root touches it, a cubed root crosses with a flat point of inflection. The leading coefficient decides the end behaviour: a positive cubic goes from bottom left to top right.
>
> To sketch a factorised polynomial: the roots are the $x$-intercepts; a **repeated** root (squared factor) touches the axis; a cubed factor passes through with a point of inflection. The sign of the leading coefficient fixes the ends: for $x^3$ with positive coefficient, bottom-left to top-right. Find the $y$-intercept by putting $x = 0$.
>
> > [!example] Sketch $y = (x + 1)^2(3 - x)$
> > Touches at $x = -1$, crosses at $x = 3$, $y$-intercept $3$. Leading term $-x^3$, so it starts top-left and ends bottom-right.

## Key Terms

[[05 Definitions#Polynomial|polynomial]], [[05 Definitions#Degree|degree]], [[05 Definitions#Quotient|quotient]], [[05 Definitions#Remainder theorem|remainder theorem]], [[05 Definitions#Factor theorem|factor theorem]], [[05 Definitions#Repeated root|repeated root]]

## Summary

Polynomials are expanded, divided and factorised; the factor theorem says $(x - a)$ is a factor exactly when $f(a) = 0$.

---
Worked problems are in [[05 Practice Questions]] and the chapter paper is [[05 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 5})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
