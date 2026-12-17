---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "source"
tags: ["oc/ch14", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> **Source** [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Source Notes|◀ 13]] [[15 Source Notes|15 ▶]]

# 14 · Functions and modulus

> [!lede]
> The full notes for chapter 14, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 14 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Pure Mathematics 1 text, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

## Contents
[[#14.1 Functions, domain and range|14.1]] · [[#14.2 Composite functions|14.2]] · [[#14.3 Inverse functions|14.3]] · [[#14.4 Modulus|14.4]]

## 14.1 Functions, domain and range

> [!sec]- Read 14.1
> A **function** assigns exactly one output to each input in its **domain**. The set of outputs is the **range**. A **one-to-one** function sends different inputs to different outputs; a **many-to-one** function does not (e.g. $x^2$ on $\mathbb R$). A mapping that sends one input to two outputs is not a function.


## 14.2 Composite functions

> [!sec]- Read 14.2
> $fg(x) = f(g(x))$: apply $g$ first, then $f$. In general $fg \ne gf$. The range of $g$ must lie within the domain of $f$.
>
> > [!example] $f(x) = 2x + 1$, $g(x) = x^2$
> > $fg(x) = 2x^2 + 1$ but $gf(x) = (2x + 1)^2$.


## 14.3 Inverse functions

> [!sec]- Read 14.3
> Only one-to-one functions have an **inverse** $f^{-1}$, with $ff^{-1}(x) = f^{-1}f(x) = x$. To find it, write $y = f(x)$, swap to make $x$ the subject, then rename. The domain of $f^{-1}$ is the range of $f$, and vice versa. The graph of $f^{-1}$ is the reflection of $f$ in $y = x$. Restrict the domain to make a many-to-one function invertible (e.g. $x^2$ on $x \ge 0$).


## 14.4 Modulus

> [!sec]- Read 14.4
> $|x| = x$ for $x \ge 0$ and $-x$ for $x < 0$. The graph of $y = |f(x)|$ reflects the parts of $y = f(x)$ below the axis upwards. $y = f(|x|)$ reflects the right half into the left. To solve $|f(x)| = g(x)$ solve $f(x) = g(x)$ and $f(x) = -g(x)$ and check each solution; or sketch. $|x - a| < b \iff a - b < x < a + b$.
>
> > [!example] Solve $|2x - 3| = x$
> > $2x - 3 = x \Rightarrow x = 3$; $2x - 3 = -x \Rightarrow x = 1$. Both satisfy $x \ge 0$, so both are valid.

## Key Terms

[[14 Definitions#Function|function]], [[14 Definitions#Domain|domain]], [[14 Definitions#Range|range]], [[14 Definitions#One-to-one function|one-to-one function]], [[14 Definitions#Composite function|composite function]], [[14 Definitions#Inverse function|inverse function]], [[14 Definitions#Modulus|modulus]]

## Summary

A function maps each input to one output; know domain and range, compose and invert functions, and handle the modulus.

---
Worked problems are in [[14 Practice Questions]] and the chapter paper is [[14 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
