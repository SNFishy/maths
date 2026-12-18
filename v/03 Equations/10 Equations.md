---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 10
page: "eqns"
tags: ["oc/ch10", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] **Eqns** [[09 Equations|◀ 9]] [[11 Equations|11 ▶]]

# 10 · Equations

> [!hero] Chapter 10: Exponentials and logarithms

> [!lede]
> Chapter 10: Exponentials and logarithms

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Definition of a logarithm
$$ \log_a x = y \iff a^y = x $$
where $a > 0$, $a \ne 1$, $x > 0$.
Use it to switch between log and index form.

### Laws of logarithms
$$ \log_a xy = \log_a x + \log_a y, \quad \log_a\frac xy = \log_a x - \log_a y, \quad \log_a x^k = k\log_a x $$
where $x, y > 0$.
Use them to combine or split logs and to bring powers down.

### Exponential model
$$ y = Ae^{kt} $$
where $A$ is the initial value and $k$ the growth rate constant.
Use it for growth ($k > 0$) and decay ($k < 0$).

### Log-linear forms
$$ y = ax^n \Rightarrow \log y = \log a + n\log x; \qquad y = kb^x \Rightarrow \log y = \log k + x\log b $$
where $a, n, k, b$ are constants.
Use them to find constants from a straight-line graph.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
