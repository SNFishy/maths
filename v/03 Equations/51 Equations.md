---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 51
page: "eqns"
tags: ["oc/ch51", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 51"]]})
```

> [!tabs]
> [[51 Source Notes|Source]] [[51 Simple Notes|Simple]] [[51 Derivations|Proofs]] [[51 Flashcards|Flashcards]] [[51 Practice Questions|Questions]] [[51 Exam Paper|Paper]] [[51 Definitions|Defs]] **Eqns** [[50 Equations|◀ 50]] [[52 Equations|52 ▶]]

# 51 · Equations

> [!hero] Chapter 51: Rings and fields

> [!lede]
> Chapter 51: Rings and fields

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Bézout's identity
$$ \gcd(a, b) = ax + by $$
where $x, y$ are integers found by the extended Euclidean algorithm.
Use to find inverses mod $n$.

### Quotient by a maximal ideal
$$ I\ \text{maximal} \iff R/I\ \text{is a field} $$
where $R$ is commutative with 1.
Use to build fields.

### Size of a finite field from a quotient
$$ |\mathbb Z_p[x]/(f)| = p^{\deg f} $$
where $f$ is irreducible over $\mathbb Z_p$.
Use to construct finite fields.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
