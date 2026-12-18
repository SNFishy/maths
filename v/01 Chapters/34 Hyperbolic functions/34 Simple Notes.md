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
> Chapter 34 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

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

## What this chapter is about
Hyperbolic functions, $\sinh x$ and $\cosh x$, are built from $e^x$ and $e^{-x}$. They behave a lot like $\sin$ and $\cos$ (with some sign changes), describe the shape of a hanging chain, and give new standard integrals.

## The ideas in plain words
### 34.1 Definitions
$\sinh x = \frac{e^x - e^{-x}}{2}$, $\cosh x = \frac{e^x + e^{-x}}{2}$, $\tanh x = \frac{\sinh x}{\cosh x}$. $\cosh x \ge 1$ and is even; $\sinh x$ is odd; $\tanh x$ lies between $-1$ and $1$.

### 34.2 Identities
$\cosh^2 x - \sinh^2 x = 1$. **Osborn's rule**: take a trig identity, swap to hyperbolic functions, and change the sign of any product of two sines. So $\cos2x = 1 - 2\sin^2 x$ becomes $\cosh2x = 1 + 2\sinh^2 x$. Prove identities from the exponential definitions.

### 34.3 Inverse functions
$\text{arsinh}\,x = \ln(x + \sqrt{x^2 + 1})$, $\text{arcosh}\,x = \ln(x + \sqrt{x^2 - 1})$ for $x \ge 1$, $\text{artanh}\,x = \frac12\ln\frac{1 + x}{1 - x}$. They come from solving a quadratic in $e^y$.

### 34.4 Calculus
$\frac{d}{dx}\sinh x = \cosh x$ and $\frac{d}{dx}\cosh x = \sinh x$ (no minus sign!). Also $\int\frac{1}{\sqrt{x^2 + a^2}}dx = \text{arsinh}\frac xa$ and $\int\frac{1}{\sqrt{x^2 - a^2}}dx = \text{arcosh}\frac xa$.

### 34.5 Equations
Equations like $3\cosh x + \sinh x = 5$ are solved by writing in exponentials, multiplying by $e^x$, and solving a quadratic in $e^x$. Equations in $\cosh2x$ and $\sinh x$ use the identities first.

## Worked example
> [!example] Solve $\cosh x = 2$
> $x = \pm\,\text{arcosh}\,2 = \pm\ln(2 + \sqrt3) = \pm1.317$.

> [!example] Solve $2\cosh x - \sinh x = 2$
> $(e^x + e^{-x}) - \frac12(e^x - e^{-x}) = 2$, so $\frac12e^x + \frac32e^{-x} = 2$. Multiply by $2e^x$: $e^{2x} - 4e^x + 3 = 0$, giving $e^x = 1$ or $3$, so $x = 0$ or $x = \ln3$.

## How exams test it
- Prove an identity from the definitions.
- Solve an equation, giving exact answers as logarithms.
- Integrals needing a substitution like $x = 2\sinh u$.

## Quick summary

### Definitions and identities (34.1–34.2)
- [[34 Definitions#Hyperbolic cosine|$\cosh$]] even, min 1; $\cosh^2 - \sinh^2 = 1$.
- [[34 Definitions#Osborn's rule|Osborn's rule]] converts trig identities.

### Inverses and calculus (34.3–34.4)
- Inverses are logs.
- $\sinh' = \cosh$, $\cosh' = \sinh$.
- $\int\frac{1}{\sqrt{x^2 + a^2}} = \operatorname{arsinh}\frac xa$.

### Common mistakes
- $\frac{d}{dx}\cosh x = -\sinh x$.
- Missing the negative solution of $\cosh x = k$.

### Links to related chapters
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
