---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "simple"
tags: ["oc/ch38", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] **Simple** [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Simple Notes|◀ 37]] [[39 Simple Notes|39 ▶]]

# 38 · Sequences and limits (simple)

> [!lede]
> Short notes for chapter 38: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 38})
```

> [!oneline] In one sentence
> Converge means "for any tolerance, eventually within it"; bound sequences by simpler ones, and use monotone + bounded ⇒ convergent.

## Definition (38.1–38.2)
- [[38 Definitions#Convergent sequence|$\varepsilon$–$N$ definition]]; algebra of limits.

## Tools (38.3–38.5)
- [[38 Definitions#Squeeze theorem|Squeeze]]; monotone convergence from [[38 Definitions#Completeness axiom|completeness]].
- [[38 Definitions#Bolzano–Weierstrass theorem|Bolzano–Weierstrass]]; Cauchy ⇔ convergent in $\mathbb R$.

## Common mistakes
- Letting $N$ depend on $n$ (it may depend only on $\varepsilon$).
- Thinking bounded implies convergent ($(-1)^n$).

## Links to related chapters
- [[39 Simple Notes|39 · Series and convergence]]: sums of sequences.
- [[56 Simple Notes|56 · Metric spaces and topology]]: limits in general spaces.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 38})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
