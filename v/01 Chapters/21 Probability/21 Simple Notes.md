---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "simple"
tags: ["oc/ch21", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] **Simple** [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Simple Notes|◀ 20]] [[22 Simple Notes|22 ▶]]

# 21 · Probability (simple)

> [!lede]
> Short notes for chapter 21: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 21})
```

> [!oneline] In one sentence
> Add for "or" (minus the overlap), multiply for "and" (using conditional probabilities), and divide by the given event for "given".

## Rules (21.1–21.2)
- [[21 Definitions#Mutually exclusive|Mutually exclusive]]: no overlap. [[21 Definitions#Independent events|Independent]]: $P(A\cap B) = P(A)P(B)$.

## Conditional (21.3–21.5)
- [[21 Definitions#Conditional probability|$P(A\mid B)$]] $= \frac{P(A\cap B)}{P(B)}$.
- Trees: multiply along, add across.
- Bayes reverses the condition.

## Common mistakes
- Confusing independent with mutually exclusive.
- Mixing up $P(A\mid B)$ and $P(B\mid A)$.

## Links to related chapters
- [[22 Simple Notes|22 · The binomial distribution and hypothesis testing]]: repeated independent trials.
- [[45 Simple Notes|45 · Probability and random variables]]: axioms and random variables.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 21})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
