---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 14
page: "source"
tags: ["oc/ch14", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 14"]]})
```

> [!tabs]
> **Source** [[14 Simple Notes|Simple]] [[14 Derivations|Proofs]] [[14 Flashcards|Flashcards]] [[14 Practice Questions|Questions]] [[14 Exam Paper|Paper]] [[14 Definitions|Defs]] [[14 Equations|Eqns]] [[13 Source Notes|◀ 13]] [[15 Source Notes|15 ▶]]

# 14 · Functions and modulus

> [!lede]
> The full notes for chapter 14, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 14 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Cambridge Pure Mathematics 1 text, with worked examples and exam links.
>
> **Read alongside:** Cambridge Pure Mathematics 1, chapter 4 (functions); Edexcel Pure Year 1, chapter 4 (graphs).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 14})
```

## Contents
[[#14.1 Functions, domain and range|14.1]] · [[#14.2 Composite functions|14.2]] · [[#14.3 Inverse functions|14.3]] · [[#14.4 Modulus|14.4]]

## 14.1 Functions, domain and range

> [!sec]- Read 14.1
> A **function** assigns exactly one output to each input in its **domain**. The set of outputs is the **range**. A **one-to-one** function sends different inputs to different outputs; a **many-to-one** function does not (e.g. $x^2$ on $\mathbb R$). A mapping that sends one input to two outputs is not a function.
>
> To find a range, sketch the graph over the given domain and read off the $y$-values; completing the square is the quickest way for quadratics. A function needs both a rule **and** a domain: $f(x) = x^2$ on $x \ge 0$ is one-to-one, on $\mathbb R$ it is not.
>
> > [!example] Find the range of $f(x) = x^2 - 4x + 7$, $x \in \mathbb R$, and of $g(x) = \frac{3}{x - 1}$, $x > 1$
> > $f(x) = (x - 2)^2 + 3 \ge 3$, range $f(x) \ge 3$. $g$ decreases from $+\infty$ towards $0$ as $x$ increases, so range $g(x) > 0$.


## 14.2 Composite functions

> [!sec]- Read 14.2
> $fg(x) = f(g(x))$: apply $g$ first, then $f$. In general $fg \ne gf$. The range of $g$ must lie within the domain of $f$.
>
> > [!example] $f(x) = 2x + 1$, $g(x) = x^2$
> > $fg(x) = 2x^2 + 1$ but $gf(x) = (2x + 1)^2$.
>
> > [!example] $f(x) = \frac{1}{x + 2}$, $x \ne -2$; $g(x) = 3x - 1$. Solve $fg(x) = \frac14$
> > $fg(x) = \frac{1}{3x + 1}$. $\frac{1}{3x + 1} = \frac14 \Rightarrow 3x + 1 = 4 \Rightarrow x = 1$.


## 14.3 Inverse functions

> [!sec]- Read 14.3
> Only one-to-one functions have an **inverse** $f^{-1}$, with $ff^{-1}(x) = f^{-1}f(x) = x$. To find it, write $y = f(x)$, swap to make $x$ the subject, then rename. The domain of $f^{-1}$ is the range of $f$, and vice versa. The graph of $f^{-1}$ is the reflection of $f$ in $y = x$. Restrict the domain to make a many-to-one function invertible (e.g. $x^2$ on $x \ge 0$).
>
> > [!example] Find $f^{-1}$ for $f(x) = \dfrac{2x + 3}{x - 1}$, $x \ne 1$
> > $y(x - 1) = 2x + 3 \Rightarrow yx - 2x = y + 3 \Rightarrow x = \frac{y + 3}{y - 2}$. So $f^{-1}(x) = \frac{x + 3}{x - 2}$, $x \ne 2$ (the range of $f$ excludes $2$, the horizontal asymptote).
>
> > [!example] Restricting a domain so an inverse exists
> > $f(x) = (x - 3)^2 + 1$ is one-to-one on $x \ge 3$. Then $f^{-1}(x) = 3 + \sqrt{x - 1}$, $x \ge 1$. Choosing $x \le 3$ instead would give $3 - \sqrt{x - 1}$.
>
> Points where $f(x) = f^{-1}(x)$ for an increasing function lie on $y = x$, so solving $f(x) = x$ is a quick way to find them.


## 14.4 Modulus

> [!sec]- Read 14.4
> $|x| = x$ for $x \ge 0$ and $-x$ for $x < 0$. The graph of $y = |f(x)|$ reflects the parts of $y = f(x)$ below the axis upwards. $y = f(|x|)$ reflects the right half into the left. To solve $|f(x)| = g(x)$ solve $f(x) = g(x)$ and $f(x) = -g(x)$ and check each solution; or sketch. $|x - a| < b \iff a - b < x < a + b$.
>
> > [!example] Solve $|2x - 3| = x$
> > $2x - 3 = x \Rightarrow x = 3$; $2x - 3 = -x \Rightarrow x = 1$. Both satisfy $x \ge 0$, so both are valid.
>
> For inequalities with modulus, sketch both sides: $|f(x)| < k$ means $-k < f(x) < k$. For $|f(x)| < |g(x)|$ you may square both sides (both are non-negative).
>
> > [!example] Solve $|x - 2| > |2x + 1|$
> > Square: $x^2 - 4x + 4 > 4x^2 + 4x + 1 \Rightarrow 3x^2 + 8x - 3 < 0 \Rightarrow (3x - 1)(x + 3) < 0$, so $-3 < x < \frac13$.

## Key Terms

[[14 Definitions#Function|function]], [[14 Definitions#Domain|domain]], [[14 Definitions#Range|range]], [[14 Definitions#One-to-one function|one-to-one function]], [[14 Definitions#Composite function|composite function]], [[14 Definitions#Inverse function|inverse function]], [[14 Definitions#Modulus|modulus]]

## Summary

A function maps each input to one output; know domain and range, compose and invert functions, and handle the modulus.

---
Worked problems are in [[14 Practice Questions]] and the chapter paper is [[14 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 14})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 14, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
