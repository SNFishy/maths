---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 17
page: "simple"
tags: ["oc/ch17", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] **Simple** [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] [[17 Practice Questions|Questions]] [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Simple Notes|◀ 16]] [[18 Simple Notes|18 ▶]]

# 17 · Further differentiation (simple)

> [!lede]
> Short notes for chapter 17: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 17})
```

> [!oneline] In one sentence
> Spot the structure: composite uses the chain rule, a product the product rule, a fraction the quotient rule, and implicit equations differentiate every term.

## Standard results (17.1)
- $e^{kx} \to ke^{kx}$, $\ln x \to \frac1x$, $\sin kx \to k\cos kx$.

## Rules (17.2–17.3)
- [[17 Definitions#Chain rule|Chain]]: outside derivative × inside derivative.
- [[17 Definitions#Product rule|Product]]: $u'v + uv'$. [[17 Definitions#Quotient rule|Quotient]]: $\frac{u'v - uv'}{v^2}$.

## Implicit and rates (17.4–17.5)
- $\frac{d}{dx}y^n = ny^{n-1}\frac{dy}{dx}$.
- Connected rates multiply.
- [[17 Definitions#Convex|Convex]] $f'' > 0$.

## Common mistakes
- Forgetting the inner derivative.
- Getting the quotient rule numerator in the wrong order.

## Links to related chapters
- [[11 Simple Notes|11 · Differentiation]]: the power rule.
- [[19 Simple Notes|19 · Parametric equations and numerical methods]]: parametric derivatives.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 17})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 17, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
