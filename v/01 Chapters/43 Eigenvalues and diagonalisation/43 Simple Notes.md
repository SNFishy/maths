---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 43
page: "simple"
tags: ["oc/ch43", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] **Simple** [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Simple Notes|◀ 42]] [[44 Simple Notes|44 ▶]]

# 43 · Eigenvalues and diagonalisation (simple)

> [!lede]
> Short notes for chapter 43: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 43})
```

> [!oneline] In one sentence
> Solve $\det(A - \lambda I) = 0$ for eigenvalues, solve $(A - \lambda I)\mathbf v = \mathbf 0$ for eigenvectors, then $A = PDP^{-1}$ makes powers easy.

## Finding them (43.1–43.2)
- [[43 Definitions#Characteristic equation|Characteristic equation]]; trace = sum, det = product.

## Diagonalising (43.3–43.4)
- [[43 Definitions#Diagonalisable|Diagonalisable]] iff $n$ independent eigenvectors.
- Symmetric ⇒ orthogonal diagonalisation.

## Uses (43.5)
- [[43 Definitions#Cayley–Hamilton theorem|Cayley–Hamilton]]; $A^k = PD^kP^{-1}$.

## Common mistakes
- Allowing $\mathbf v = \mathbf 0$ as an eigenvector.
- Putting eigenvectors in $P$ in a different order from eigenvalues in $D$.

## Links to related chapters
- [[29 Simple Notes|29 · Matrices]]: determinants and inverses.
- [[62 Simple Notes|62 · Markov chains and stochastic processes]]: stationary distributions as eigenvectors.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 43})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 43, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
