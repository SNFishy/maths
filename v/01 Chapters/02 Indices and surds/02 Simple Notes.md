---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "simple"
tags: ["oc/ch02", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] **Simple** [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Simple Notes|◀ 1]] [[03 Simple Notes|3 ▶]]

# 2 · Indices and surds (simple)

> [!lede]
> Chapter 2 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 2})
```

> [!oneline] In one sentence
> Same base: add powers to multiply, subtract to divide, multiply for a power of a power; negative means reciprocal, fraction means root; simplify surds by square factors and rationalise with the conjugate.

## What this chapter is about
Indices are a shorthand for repeated multiplication, and surds are roots that cannot be simplified to whole numbers, like $\sqrt2$. Both come up everywhere later (differentiation, integration, exponentials), so fast, accurate manipulation here saves marks for the rest of the course.

## The ideas in plain words
### 2.1 The laws of indices
When you multiply powers of the same base you **add** the powers: $a^m \times a^n = a^{m+n}$. When you divide you **subtract**: $a^m \div a^n = a^{m-n}$. A power of a power **multiplies**: $(a^m)^n = a^{mn}$. These only work when the base is the same.

### 2.2 Zero, negative and fractional indices
The laws force some new meanings. $a^0 = 1$ (anything except $0$ to the power $0$). A negative power means "one over": $a^{-n} = \frac{1}{a^n}$. A fractional power means a root: $a^{1/n} = \sqrt[n]{a}$, and $a^{m/n} = (\sqrt[n]{a})^m$. Do the root first, it keeps the numbers small: $8^{2/3} = (\sqrt[3]{8})^2 = 4$.

### 2.3 Surds
Simplify a surd by pulling out the largest square factor: $\sqrt{72} = \sqrt{36 \times 2} = 6\sqrt2$. Use $\sqrt{ab} = \sqrt a\sqrt b$, but remember $\sqrt{a + b}$ is **not** $\sqrt a + \sqrt b$.

### 2.4 Rationalising the denominator
Exam answers should not have a surd on the bottom. For $\frac{1}{\sqrt a}$ multiply top and bottom by $\sqrt a$. For $\frac{1}{a + \sqrt b}$ multiply by the "conjugate" $a - \sqrt b$; the bottom becomes $a^2 - b$, a whole number, because of the difference of two squares.

## Worked example
> [!example] Simplify $\dfrac{4^{3/2} \times 2^{-1}}{8^{1/3}}$
> $4^{3/2} = (\sqrt4)^3 = 8$, $2^{-1} = \frac12$, $8^{1/3} = 2$. So the answer is $\dfrac{8 \times \frac12}{2} = 2$.

> [!example] Rationalise $\dfrac{5}{3 - \sqrt2}$
> Multiply top and bottom by $3 + \sqrt2$: $\dfrac{5(3 + \sqrt2)}{9 - 2} = \dfrac{15 + 5\sqrt2}{7}$.

## How exams test it
- "Write in the form $2^k$" or "$a + b\sqrt c$": rewrite everything with the same base first.
- Non-calculator questions where you must simplify surds exactly.
- Solving equations like $9^x = 27$: write both sides as powers of $3$, so $3^{2x} = 3^3$ and $x = \frac32$.

## Quick summary

### Laws of indices (2.1–2.2)
- $a^ma^n = a^{m+n}$, $a^m/a^n = a^{m-n}$, $(a^m)^n = a^{mn}$.
- $a^0 = 1$, $a^{-n} = 1/a^n$, $a^{m/n} = (\sqrt[n]a)^m$ ([[02 Definitions#Fractional index|fractional index]]).

### Surds (2.3–2.4)
- $\sqrt{ab} = \sqrt a\sqrt b$; simplify by the largest square factor ([[02 Definitions#Surd|surd]]).
- [[02 Definitions#Rationalising the denominator|Rationalise]]: multiply by $\sqrt b$ or by the [[02 Definitions#Conjugate|conjugate]].

### Common mistakes
- $\sqrt{a+b} = \sqrt a + \sqrt b$ (false).
- $2^3 \times 3^2 = 6^5$ (bases differ).
- $a^{-2} = -a^2$ (it is $1/a^2$).

### Links to related chapters
- [[10 Simple Notes|10 · Exponentials and logarithms]]: solving $a^x = b$ when the bases can't match.
- [[03 Simple Notes|03 · Quadratics]]: exact surd answers from the quadratic formula.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
