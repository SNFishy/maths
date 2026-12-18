---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "simple"
tags: ["oc/ch10", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] **Simple** [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Simple Notes|◀ 9]] [[11 Simple Notes|11 ▶]]

# 10 · Exponentials and logarithms (simple)

> [!lede]
> Chapter 10 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 10})
```

> [!oneline] In one sentence
> Logs are powers: use the three log laws to combine terms, take logs to bring a power down, and plot logs to turn curves into lines.

## What this chapter is about
Exponentials model things that grow or shrink by the same **percentage** each step: populations, money, radioactive decay. Logarithms are the inverse: they answer "what power do I need?" and let you solve equations where the unknown is in the power.

## The ideas in plain words
### 10.1 Exponential functions
$y = a^x$ (with $a > 0$) always passes through $(0, 1)$, is always positive and has the $x$-axis as an asymptote. The special base $e \approx 2.718$ is the one where the gradient of $e^x$ equals its value. That is why $e^{kx}$ is used for growth at a rate proportional to the amount.

### 10.2 Logarithms
$\log_a b = c$ means $a^c = b$. The log laws mirror the index laws: $\log(xy) = \log x + \log y$, $\log\frac xy = \log x - \log y$, $\log x^n = n\log x$. The natural log $\ln$ is $\log_e$, so $\ln$ and $e$ undo each other.

### 10.3 Solving equations
To bring an unknown down from a power, take logs of both sides: $3^x = 20$ gives $x\ln3 = \ln20$. For equations with logs, combine them into one log first, then "exponentiate".

### 10.4 Logs and straight lines
If $y = ax^n$ then $\log y = \log a + n\log x$, a straight line in $\log y$ against $\log x$. If $y = ab^x$ then $\log y = \log a + x\log b$, a straight line in $\log y$ against $x$. Reading the gradient and intercept of such a line gives the constants.

## Worked example
> [!example] Solve $5^{2x - 1} = 12$
> $(2x - 1)\ln5 = \ln12$, so $2x - 1 = \frac{\ln12}{\ln5} = 1.544$, and $x = 1.272$ (3 d.p.).

> [!example] A car worth £$20\,000$ loses $15\%$ a year. When is it first worth under £$8000$?
> $20000(0.85)^t < 8000$ gives $0.85^t < 0.4$, so $t > \frac{\ln0.4}{\ln0.85} = 5.64$. It is worth under £$8000$ during the 6th year.

## How exams test it
- Modelling with $e^{kt}$: find $k$ from data, then predict and comment on whether the model is realistic.
- Log graphs: given a line on log axes, find $a$ and $n$ (or $a$ and $b$).
- Remember that dividing by a negative log (like $\ln0.85$) flips an inequality.

## Quick summary

### Exponentials (10.1)
- $e^x$ is its own gradient; [[10 Definitions#Exponential decay|decay]] has $k < 0$.

### Logarithms (10.2–10.3)
- [[10 Definitions#Logarithm|$\log_a x$]]: the power of $a$ that gives $x$.
- Add logs ⇔ multiply; $k\log x = \log x^k$.
- Reject solutions that make a log's argument $\le 0$.

### Lines from curves (10.4)
- $y = ax^n$: $\log y$ vs $\log x$. $y = kb^x$: $\log y$ vs $x$.

### Common mistakes
- $\log(x + y) = \log x + \log y$ (false).
- $\frac{\ln 8}{\ln 2} = \ln 4$ (it is 3).

### Links to related chapters
- [[17 Simple Notes|17 · Further differentiation]]: derivatives of $e^x$, $\ln x$, $a^x$.
- [[36 Simple Notes|36 · Differential equations]]: why growth is exponential.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 10})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
