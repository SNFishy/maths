---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 46
page: "simple"
tags: ["oc/ch46", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] **Simple** [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Simple Notes|◀ 45]] [[47 Simple Notes|47 ▶]]

# 46 · Groups (simple)

> [!lede]
> Chapter 46 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 46})
```

> [!oneline] In one sentence
> Check closure, associativity, identity and inverses; then Lagrange says subgroup sizes and element orders divide the group's order.

## What this chapter is about
A group is a set with one operation that behaves well: you can combine, undo, and there is a "do nothing" element. Groups capture **symmetry**, and the same few axioms describe rotations of a square, clock arithmetic and shuffles of cards.

## The ideas in plain words
### 46.1 Axioms
A group $(G, *)$ needs: **closure** ($a * b \in G$), **associativity**, an **identity** $e$, and an **inverse** for every element. If also $a * b = b * a$ always, it is **abelian**.

### 46.2 Order and cyclic groups
The order of a group is its size. The order of an element $g$ is the smallest $n$ with $g^n = e$. A group is **cyclic** if one element generates everything, like $\mathbb Z_n$ under addition.

### 46.3 Subgroups and Lagrange
A subgroup is a subset that is itself a group. **Lagrange's theorem**: the order of a subgroup divides the order of the group. So a group of order $7$ (prime) can only have trivial subgroups and must be cyclic.

### 46.4 Homomorphisms and isomorphisms
A homomorphism preserves the operation: $\phi(ab) = \phi(a)\phi(b)$. An isomorphism is a bijective homomorphism; isomorphic groups are "the same group with different labels". The kernel of a homomorphism is a normal subgroup.

### 46.5 Permutations
$S_n$ is the group of all rearrangements of $n$ objects, with $n!$ elements. Write permutations in **cycle notation**; the order of a permutation is the lowest common multiple of its cycle lengths.

## Worked example
> [!example] Is $\{1, 3, 5, 7\}$ under multiplication mod $8$ a group?
> Closed ($3 \times 5 = 15 \equiv 7$, etc.), associative, identity $1$, and each element is its own inverse ($3^2 = 9 \equiv 1$). Yes, and since every element has order $2$ (apart from $1$) it is **not** cyclic.

> [!example] Order of $(1\,2\,3)(4\,5)$ in $S_5$
> $\text{lcm}(3, 2) = 6$.

## How exams test it
- Verify the group axioms or show one fails.
- Find all subgroups of a small group, using Lagrange to limit the search.
- Decide whether two groups are isomorphic by comparing element orders.

## Quick summary

### Groups (46.1–46.2)
- Four axioms; [[46 Definitions#Abelian group|abelian]] if commutative.
- [[46 Definitions#Order of an element|Element order]]; [[46 Definitions#Cyclic group|cyclic]] groups.

### Structure (46.3–46.5)
- [[46 Definitions#Lagrange's theorem|Lagrange]]: $|H|$ divides $|G|$.
- Homomorphisms, kernels, isomorphisms.
- Permutation order = lcm of cycle lengths.

### Common mistakes
- Forgetting closure.
- Thinking Lagrange's converse holds ($A_4$ has no subgroup of order 6).

### Links to related chapters
- [[51 Simple Notes|51 · Rings and fields]]: two operations.
- [[58 Simple Notes|58 · Galois theory]]: groups of field symmetries.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 46})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
