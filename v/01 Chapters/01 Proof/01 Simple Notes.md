---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 1
page: "simple"
tags: ["oc/ch01", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 1"]]})
```

> [!tabs]
> [[01 Source Notes|Source]] **Simple** [[01 Derivations|Proofs]] [[01 Flashcards|Flashcards]] [[01 Practice Questions|Questions]] [[01 Exam Paper|Paper]] [[01 Definitions|Defs]] [[01 Equations|Eqns]] [[02 Simple Notes|2 ▶]]

# 1 · Proof (simple)

> [!lede]
> Short notes for chapter 1: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 1})
```

> [!oneline] In one sentence
> Prove a general statement with algebra (deduction), by checking every case (exhaustion) or by assuming it is false and reaching a contradiction; disprove one with a single counter-example.

## Logic (1.1)
- $P \Rightarrow Q$: if $P$ then $Q$. $\Leftrightarrow$: both ways ([[01 Definitions#If and only if|if and only if]]).
- The [[01 Definitions#Converse|converse]] of a true statement can be false.

## Methods of proof (1.2–1.5)
- [[01 Definitions#Proof by deduction|Deduction]]: write numbers algebraically ($2n$, $2n+1$) and simplify.
- [[01 Definitions#Proof by exhaustion|Exhaustion]]: cover all cases (odd/even, remainders mod 3).
- [[01 Definitions#Counter-example|Counter-example]]: one case kills a general claim.
- [[01 Definitions#Proof by contradiction|Contradiction]]: assume the opposite, reach something impossible.

## Common mistakes
- Using examples as a "proof" of a general statement.
- Forgetting the concluding sentence.
- Writing $\Leftrightarrow$ when only $\Rightarrow$ is true.

## Links to related chapters
- [[30 Simple Notes|30 · Induction, series and roots of polynomials]]: proof by induction, the fifth method.
- [[37 Simple Notes|37 · Logic, sets and proof]]: the university version, with quantifiers.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 1})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 1, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
