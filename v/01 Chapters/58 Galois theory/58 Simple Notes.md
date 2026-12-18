---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 58
page: "simple"
tags: ["oc/ch58", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 58"]]})
```

> [!tabs]
> [[58 Source Notes|Source]] **Simple** [[58 Derivations|Proofs]] [[58 Flashcards|Flashcards]] [[58 Practice Questions|Questions]] [[58 Exam Paper|Paper]] [[58 Definitions|Defs]] [[58 Equations|Eqns]] [[57 Simple Notes|◀ 57]] [[59 Simple Notes|59 ▶]]

# 58 · Galois theory (simple)

> [!lede]
> Chapter 58 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 58, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 58})
```

> [!oneline] In one sentence
> Degrees multiply in towers, the Galois group permutes roots, and subgroups match intermediate fields; solvable group ⇔ solvable by radicals.

## What this chapter is about
Galois theory connects polynomial equations with group theory. It explains exactly which equations can be solved with a formula using roots ($+, -, \times, \div, \sqrt[n]{\ }$), and proves that the general quintic cannot.

## The ideas in plain words
### 58.1 Field extensions
$L/K$ is a field extension if $K \subseteq L$. The **degree** $[L : K]$ is the dimension of $L$ as a vector space over $K$. Degrees multiply in towers: $[M : K] = [M : L][L : K]$. If $\alpha$ is a root of an irreducible polynomial of degree $n$, then $[K(\alpha) : K] = n$.

### 58.2 Irreducibility tests
Rational root test for degree $2$ and $3$. **Eisenstein**: if a prime $p$ divides every coefficient except the leading one, and $p^2$ does not divide the constant, the polynomial is irreducible. Also reduce mod $p$.

### 58.3 Splitting fields and automorphisms
The splitting field is the smallest field containing all the roots. The **Galois group** is the set of automorphisms of the splitting field that fix $K$; each one permutes the roots.

### 58.4 The fundamental theorem
For a Galois extension there is a one-to-one, order-reversing correspondence between subgroups of the Galois group and intermediate fields. Big subgroups match small fields.

### 58.5 Consequences
A polynomial is solvable by radicals exactly when its Galois group is **solvable**. $S_5$ is not solvable, so there is no general formula for quintics. The same ideas show you cannot trisect an angle or double a cube with ruler and compass.

## Worked example
> [!example] Find $[\mathbb Q(\sqrt2, \sqrt3) : \mathbb Q]$
> $[\mathbb Q(\sqrt2) : \mathbb Q] = 2$, and $\sqrt3 \notin \mathbb Q(\sqrt2)$, so the next step also has degree $2$. Total $4$. The Galois group is $\{e, a, b, ab\} \cong C_2 \times C_2$, where $a$ flips $\sqrt2$ and $b$ flips $\sqrt3$.

> [!example] Is $x^4 + 10x + 5$ irreducible over $\mathbb Q$?
> Eisenstein with $p = 5$: $5 \mid 10$, $5 \mid 5$, $25 \nmid 5$. Yes.

## How exams test it
- Degrees of extensions and minimal polynomials.
- Galois groups of small polynomials and the subgroup–field correspondence.
- Explain why a construction or a formula is impossible.

## Quick summary

### Extensions (58.1–58.2)
- [[58 Definitions#Degree of an extension|Degree]]; [[58 Definitions#Tower law|tower law]]; [[58 Definitions#Minimal polynomial|minimal polynomial]].
- Eisenstein for irreducibility.

### Galois groups (58.3–58.4)
- [[58 Definitions#Galois group|Galois group]] size = degree for Galois extensions.
- Fundamental theorem: subgroups ↔ intermediate fields.

### Applications (58.5)
- Finite fields, cyclotomic fields, quintic, constructions.

### Common mistakes
- Forgetting to check irreducibility before reading off a degree.
- Reversing the inclusion in the correspondence.

### Links to related chapters
- [[51 Simple Notes|51 · Rings and fields]]: quotient rings make fields.
- [[46 Simple Notes|46 · Groups]]: subgroups, normality and $S_n$.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 58})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 58, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
