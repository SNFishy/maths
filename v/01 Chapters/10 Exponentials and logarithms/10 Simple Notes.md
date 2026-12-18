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
> Short notes for chapter 10: the key ideas in plain words, then the common mistakes.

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

## Exponentials (10.1)
- $e^x$ is its own gradient; [[10 Definitions#Exponential decay|decay]] has $k < 0$.

## Logarithms (10.2–10.3)
- [[10 Definitions#Logarithm|$\log_a x$]]: the power of $a$ that gives $x$.
- Add logs ⇔ multiply; $k\log x = \log x^k$.
- Reject solutions that make a log's argument $\le 0$.

## Lines from curves (10.4)
- $y = ax^n$: $\log y$ vs $\log x$. $y = kb^x$: $\log y$ vs $x$.

## Common mistakes
- $\log(x + y) = \log x + \log y$ (false).
- $\frac{\ln 8}{\ln 2} = \ln 4$ (it is 3).

## Links to related chapters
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
