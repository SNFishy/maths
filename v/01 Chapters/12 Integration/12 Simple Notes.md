---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "simple"
tags: ["oc/ch12", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] **Simple** [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Simple Notes|◀ 11]] [[13 Simple Notes|13 ▶]]

# 12 · Integration (simple)

> [!lede]
> Short notes for chapter 12: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 12})
```

> [!oneline] In one sentence
> Raise the power, divide by the new power, add $+c$; for a definite integral subtract top limit minus bottom limit.

## Indefinite (12.1–12.2)
- $x^n \to \frac{x^{n+1}}{n+1}$, $n \ne -1$; always $+c$.
- Use a known point to find [[12 Definitions#Constant of integration|$c$]].

## Definite and area (12.3–12.4)
- $[F]_a^b = F(b) - F(a)$.
- Area under the axis is negative; split at roots.
- Between curves: top minus bottom.

## Common mistakes
- Forgetting $+c$.
- Adding signed areas so they cancel.

## Links to related chapters
- [[11 Simple Notes|11 · Differentiation]]: the reverse process.
- [[18 Simple Notes|18 · Further integration]]: substitution, parts, partial fractions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
