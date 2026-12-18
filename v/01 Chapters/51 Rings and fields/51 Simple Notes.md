---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 51
page: "simple"
tags: ["oc/ch51", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 51"]]})
```

> [!tabs]
> [[51 Source Notes|Source]] **Simple** [[51 Derivations|Proofs]] [[51 Flashcards|Flashcards]] [[51 Practice Questions|Questions]] [[51 Exam Paper|Paper]] [[51 Definitions|Defs]] [[51 Equations|Eqns]] [[50 Simple Notes|◀ 50]] [[52 Simple Notes|52 ▶]]

# 51 · Rings and fields (simple)

> [!lede]
> Chapter 51 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 51, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 51})
```

> [!oneline] In one sentence
> Rings add and multiply; fields also divide; quotient by a maximal ideal to build a field, like $\mathbb R[x]/(x^2 + 1) = \mathbb C$.

## What this chapter is about
Rings and fields are number systems with both addition and multiplication. This chapter asks which familiar facts about integers (division with remainder, unique factorisation) hold in other settings like polynomials or Gaussian integers.

## The ideas in plain words
### 51.1 Rings
A ring is an abelian group under $+$ with an associative multiplication that distributes over $+$. Examples: $\mathbb Z$, $\mathbb Z_n$, polynomials, $n \times n$ matrices (non-commutative).

### 51.2 Integral domains and fields
An **integral domain** is a commutative ring with no zero divisors ($ab = 0 \Rightarrow a = 0$ or $b = 0$). A **field** is one where every non-zero element has a multiplicative inverse. $\mathbb Z_n$ is a field exactly when $n$ is prime.

### 51.3 Ideals and quotients
An ideal $I$ is a subring that absorbs multiplication: $r \in R$, $a \in I \Rightarrow ra \in I$. The quotient $R/I$ is "$R$ with $I$ treated as zero". $R/I$ is a field exactly when $I$ is **maximal**.

### 51.4 Euclidean domains and factorisation
A Euclidean domain has division with remainder, so the Euclidean algorithm works and gives gcds. Euclidean domain $\Rightarrow$ principal ideal domain $\Rightarrow$ unique factorisation.

### 51.5 Polynomial rings
$F[x]$ over a field is Euclidean. $F[x]/(p(x))$ is a field when $p$ is irreducible, which is how $\mathbb C \cong \mathbb R[x]/(x^2 + 1)$ and finite fields are built.

## Worked example
> [!example] Find the inverse of $7$ in $\mathbb Z_{26}$
> Euclid: $26 = 3 \times 7 + 5$, $7 = 5 + 2$, $5 = 2 \times 2 + 1$. Back-substituting: $1 = 3 \times 26 - 11 \times 7$, so $7^{-1} \equiv -11 \equiv 15$. Check: $7 \times 15 = 105 = 4 \times 26 + 1$. ✓

> [!example] Is $\mathbb Z_6$ an integral domain?
> No: $2 \times 3 = 6 \equiv 0$ with $2, 3 \ne 0$.

## How exams test it
- Decide if a set with operations is a ring, integral domain or field.
- Show a subset is an ideal and describe the quotient.
- Euclidean algorithm in $\mathbb Z$ or $F[x]$.

## Quick summary

### Types of ring (51.1–51.2)
- [[51 Definitions#Integral domain|Integral domain]]: no zero divisors. [[51 Definitions#Field|Field]]: everything non-zero invertible.
- $\mathbb Z_n$ field iff $n$ prime.

### Ideals (51.3)
- [[51 Definitions#Ideal|Ideal]] absorbs multiplication; maximal ⇔ quotient is a field.

### Factorisation (51.4–51.5)
- Euclidean ⇒ PID ⇒ UFD; Bézout.
- Irreducible $p$ ⇒ $F[x]/(p)$ is a field.

### Common mistakes
- Thinking every subring is an ideal.
- Testing irreducibility of quartics by roots alone.

### Links to related chapters
- [[46 Simple Notes|46 · Groups]]: the additive structure.
- [[58 Simple Notes|58 · Galois theory]]: field extensions.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 51})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 51, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
