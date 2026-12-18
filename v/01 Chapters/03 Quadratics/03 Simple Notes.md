---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "simple"
tags: ["oc/ch03", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] **Simple** [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Simple Notes|◀ 2]] [[04 Simple Notes|4 ▶]]

# 3 · Quadratics (simple)

> [!lede]
> Short notes for chapter 3: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 3})
```

> [!oneline] In one sentence
> Solve by factorising, completing the square or the formula; $b^2 - 4ac$ tells you how many real roots, and $a(x-p)^2 + q$ gives the vertex $(p, q)$.

## Solving (3.1–3.3)
- Factorise when you can; otherwise use the [[03 Definitions#Quadratic formula|formula]].
- [[03 Definitions#Completing the square|Completing the square]]: $a(x - p)^2 + q$.

## Discriminant and graphs (3.3–3.4)
- [[03 Definitions#Discriminant|Discriminant]] $b^2 - 4ac$: $>0$ two roots, $=0$ one, $<0$ none.
- [[03 Definitions#Vertex|Vertex]] $(p, q)$; ∪ if $a > 0$.

## Disguised quadratics (3.5)
- Substitute $u = x^2$ or $u = a^x$, solve, then reject impossible $u$.

## Common mistakes
- Forgetting to divide the whole of $-b \pm \sqrt{\Delta}$ by $2a$.
- Losing the factor $a$ when completing the square.

## Links to related chapters
- [[04 Simple Notes|04 · Equations and inequalities]]: quadratic inequalities and simultaneous equations.
- [[28 Simple Notes|28 · Complex numbers]]: what happens when $\Delta < 0$.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 3})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
