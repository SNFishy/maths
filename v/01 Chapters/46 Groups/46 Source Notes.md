---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 46
page: "source"
tags: ["oc/ch46", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> **Source** [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Source Notes|◀ 45]] [[47 Source Notes|47 ▶]]

# 46 · Groups

> [!lede]
> The full notes for chapter 46, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 46 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245, additional pure) and standard first-year algebra courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 46})
```

## Contents
[[#46.1 Axioms|46.1]] · [[#46.2 Order and cyclic groups|46.2]] · [[#46.3 Subgroups and Lagrange|46.3]] · [[#46.4 Homomorphisms and isomorphisms|46.4]] · [[#46.5 Permutations|46.5]]

## 46.1 Axioms

> [!sec]- Read 46.1
> A **group** $(G, *)$ is a set with a binary operation that is **closed**, **associative**, has an **identity** $e$ ($e * g = g * e = g$) and **inverses** ($g * g^{-1} = e$). It is **abelian** if $*$ is commutative. Examples: $(\mathbb Z, +)$, $(\mathbb Q\setminus\{0\}, \times)$, $\mathbb Z_n$ under addition mod $n$, invertible matrices under multiplication, symmetries of a polygon ($D_n$, order $2n$), permutations ($S_n$, order $n!$).


## 46.2 Order and cyclic groups

> [!sec]- Read 46.2
> The **order** of $G$ is $|G|$; the order of an element $g$ is the least $k > 0$ with $g^k = e$. $G$ is **cyclic** if $G = \langle g\rangle$ for some generator $g$; every cyclic group is abelian and isomorphic to $\mathbb Z_n$ or $\mathbb Z$.


## 46.3 Subgroups and Lagrange

> [!sec]- Read 46.3
> $H \subseteq G$ is a **subgroup** if it is a group under the same operation; test: non-empty and $a, b \in H \Rightarrow ab^{-1} \in H$. **Cosets** $gH$ partition $G$ into pieces of size $|H|$, giving **Lagrange's theorem**: $|H|$ divides $|G|$. So element orders divide $|G|$, and every group of prime order is cyclic.
>
> > [!example] Subgroups of $\mathbb Z_{12}$
> > One for each divisor of 12: orders 1, 2, 3, 4, 6, 12.


## 46.4 Homomorphisms and isomorphisms

> [!sec]- Read 46.4
> $\phi: G \to H$ is a **homomorphism** if $\phi(ab) = \phi(a)\phi(b)$. Its **kernel** is a **normal subgroup**. An **isomorphism** is a bijective homomorphism; isomorphic groups have the same structure (compare Cayley tables, element orders). **First isomorphism theorem**: $G/\ker\phi \cong \operatorname{im}\phi$.


## 46.5 Permutations

> [!sec]- Read 46.5
> Write permutations in **cycle notation**; the order of a permutation is the lcm of its cycle lengths. Every permutation is a product of transpositions; its **sign** (even or odd) is well defined. The even permutations form $A_n$ of order $\frac{n!}{2}$.

## Key Terms

[[46 Definitions#Group|group]], [[46 Definitions#Abelian group|abelian group]], [[46 Definitions#Order of a group|order of a group]], [[46 Definitions#Order of an element|order of an element]], [[46 Definitions#Cyclic group|cyclic group]], [[46 Definitions#Subgroup|subgroup]], [[46 Definitions#Lagrange's theorem|lagrange's theorem]], [[46 Definitions#Homomorphism|homomorphism]], [[46 Definitions#Isomorphism|isomorphism]], [[46 Definitions#Coset|coset]]

## Summary

A group is a set with an associative operation, identity and inverses; study subgroups, orders, Lagrange's theorem, homomorphisms and symmetry.

---
Worked problems are in [[46 Practice Questions]] and the chapter paper is [[46 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 46})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
