---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 34
page: "simple"
tags: ["oc/ch34", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] **Simple** [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] [[34 Practice Questions|Questions]] [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Simple Notes|◀ 33]] [[35 Simple Notes|35 ▶]]

# 34 · Hyperbolic functions (simple)

> [!lede]
> Short notes for chapter 34: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 34})
```

> [!oneline] In one sentence
> Write hyperbolic functions in exponentials when stuck; their identities are trig identities with a sign change on $\sinh^2$, and their inverses are logs.

## Definitions and identities (34.1–34.2)
- [[34 Definitions#Hyperbolic cosine|$\cosh$]] even, min 1; $\cosh^2 - \sinh^2 = 1$.
- [[34 Definitions#Osborn's rule|Osborn's rule]] converts trig identities.

## Inverses and calculus (34.3–34.4)
- Inverses are logs.
- $\sinh' = \cosh$, $\cosh' = \sinh$.
- $\int\frac{1}{\sqrt{x^2 + a^2}} = \operatorname{arsinh}\frac xa$.

## Common mistakes
- $\frac{d}{dx}\cosh x = -\sinh x$.
- Missing the negative solution of $\cosh x = k$.

## Links to related chapters
- [[28 Simple Notes|28 · Complex numbers]]: $\cosh ix = \cos x$.
- [[35 Simple Notes|35 · Further calculus]]: integrals giving inverse hyperbolics.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 34})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 34, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
