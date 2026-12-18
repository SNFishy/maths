---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 54
page: "simple"
tags: ["oc/ch54", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] **Simple** [[54 Derivations|Proofs]] [[54 Flashcards|Flashcards]] [[54 Practice Questions|Questions]] [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Simple Notes|◀ 53]] [[55 Simple Notes|55 ▶]]

# 54 · Fourier series and PDEs (simple)

> [!lede]
> Short notes for chapter 54: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 54, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 54})
```

> [!oneline] In one sentence
> Project onto sines and cosines to get Fourier coefficients, then separate variables in a PDE so each Fourier mode evolves independently.

## Fourier series (54.1–54.2)
- [[54 Definitions#Fourier coefficients|Coefficients]] by orthogonality; even ⇒ cosines, odd ⇒ sines.
- Jumps converge to the midpoint; [[54 Definitions#Gibbs phenomenon|Gibbs]] overshoot.

## PDEs (54.3–54.5)
- [[54 Definitions#Separation of variables|Separation of variables]] → eigenvalue problem.
- Heat: modes decay like $e^{-kn^2t}$. Wave: modes oscillate. Laplace: sin × sinh.

## Common mistakes
- Forgetting $\frac{a_0}{2}$.
- Using cosine modes with zero Dirichlet boundary conditions.

## Links to related chapters
- [[50 Simple Notes|50 · Inner product spaces]]: orthogonality behind Fourier.
- [[48 Simple Notes|48 · Vector calculus]]: the Laplacian.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 54})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 54, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
