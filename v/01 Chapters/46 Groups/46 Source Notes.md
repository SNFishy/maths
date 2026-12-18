---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 46
page: "source"
tags: ["oc/ch46", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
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
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 46})
```

## Contents
[[#46.1 Axioms|46.1]] · [[#46.2 Order and cyclic groups|46.2]] · [[#46.3 Subgroups and Lagrange|46.3]] · [[#46.4 Homomorphisms and isomorphisms|46.4]] · [[#46.5 Permutations|46.5]]

## 46.1 Axioms

> [!sec]- Read 46.1
> A **group** $(G, *)$ is a set with a binary operation that is **closed**, **associative**, has an **identity** $e$ ($e * g = g * e = g$) and **inverses** ($g * g^{-1} = e$). It is **abelian** if $*$ is commutative. Examples: $(\mathbb Z, +)$, $(\mathbb Q\setminus\{0\}, \times)$, $\mathbb Z_n$ under addition mod $n$, invertible matrices under multiplication, symmetries of a polygon ($D_n$, order $2n$), permutations ($S_n$, order $n!$).
>
> A **group** is a set with an associative operation, an identity and inverses. In any group the identity and inverses are unique, $(ab)^{-1} = b^{-1}a^{-1}$, and cancellation works ($ab = ac \Rightarrow b = c$). So every row and column of a group table contains each element exactly once (a **Latin square**).
>
> > [!example] Is $\{1, 3, 5, 7\}$ under multiplication mod $8$ a group?
> > Closed ($3\cdot5 = 15 \equiv 7$, etc.), identity $1$, and every element is its own inverse ($3^2 = 9 \equiv 1$, $5^2 \equiv 1$, $7^2 \equiv 1$). Yes: it is the Klein four-group $V_4$, not cyclic.


## 46.2 Order and cyclic groups

> [!sec]- Read 46.2
> The **order** of $G$ is $|G|$; the order of an element $g$ is the least $k > 0$ with $g^k = e$. $G$ is **cyclic** if $G = \langle g\rangle$ for some generator $g$; every cyclic group is abelian and isomorphic to $\mathbb Z_n$ or $\mathbb Z$.
>
> The order of $g$ is the least $n$ with $g^n = e$. In $\mathbb Z_n$ the element $k$ has order $\frac{n}{\gcd(k, n)}$, so the generators of $\mathbb Z_n$ are the $k$ coprime to $n$, and there are $\varphi(n)$ of them. Every subgroup of a cyclic group is cyclic, and $\mathbb Z_n$ has exactly one subgroup of each order $d \mid n$.
>
> > [!example] Is $\mathbb Z_{20}^*$ cyclic?
> > It has $\varphi(20) = 8$ elements. $3$: $3, 9, 7, 1$, order $4$. $9$: order $2$. $19 \equiv -1$: order $2$. Checking all, no element has order $8$, so it is not cyclic ($\cong \mathbb Z_2 \times \mathbb Z_4$).


## 46.3 Subgroups and Lagrange

> [!sec]- Read 46.3
> $H \subseteq G$ is a **subgroup** if it is a group under the same operation; test: non-empty and $a, b \in H \Rightarrow ab^{-1} \in H$. **Cosets** $gH$ partition $G$ into pieces of size $|H|$, giving **Lagrange's theorem**: $|H|$ divides $|G|$. So element orders divide $|G|$, and every group of prime order is cyclic.
>
> > [!example] Subgroups of $\mathbb Z_{12}$
> > One for each divisor of 12: orders 1, 2, 3, 4, 6, 12.
>
> **Lagrange**: the order of a subgroup divides the order of the group, because the cosets $gH$ all have $|H|$ elements and partition $G$. Corollaries: the order of an element divides $|G|$; a group of prime order is cyclic; $a^{|G|} = e$, which in $\mathbb Z_p^*$ is **Fermat's little theorem** $a^{p-1} \equiv 1 \pmod p$.
>
> > [!example] $2^{100} \bmod 13$
> > $2^{12} \equiv 1$ by Fermat, and $100 = 8\cdot12 + 4$, so $2^{100} \equiv 2^4 = 16 \equiv 3$.
>
> The converse of Lagrange is false: $A_4$ has order $12$ but no subgroup of order $6$.


## 46.4 Homomorphisms and isomorphisms

> [!sec]- Read 46.4
> $\phi: G \to H$ is a **homomorphism** if $\phi(ab) = \phi(a)\phi(b)$. Its **kernel** is a **normal subgroup**. An **isomorphism** is a bijective homomorphism; isomorphic groups have the same structure (compare Cayley tables, element orders). **First isomorphism theorem**: $G/\ker\phi \cong \operatorname{im}\phi$.
>
> A **homomorphism** preserves the operation: $\phi(ab) = \phi(a)\phi(b)$. Its **kernel** is a normal subgroup and the **first isomorphism theorem** says $G/\ker\phi \cong \operatorname{im}\phi$. Isomorphic groups have the same order, the same number of elements of each order, and are both abelian or both not; comparing these is how you show groups are **not** isomorphic.
>
> > [!example] $\det: GL_n(\mathbb R) \to \mathbb R^*$
> > $\det(AB) = \det A\det B$, so it is a homomorphism; it is onto, and its kernel is $SL_n(\mathbb R)$. So $GL_n/SL_n \cong \mathbb R^*$.


## 46.5 Permutations

> [!sec]- Read 46.5
> Write permutations in **cycle notation**; the order of a permutation is the lcm of its cycle lengths. Every permutation is a product of transpositions; its **sign** (even or odd) is well defined. The even permutations form $A_n$ of order $\frac{n!}{2}$.
>
> Every permutation is a product of disjoint cycles; its order is the lcm of the cycle lengths. A $k$-cycle is a product of $k - 1$ transpositions, which defines the **sign** (even or odd); the even permutations form $A_n$, of order $\frac{n!}{2}$. **Cayley's theorem**: every group is isomorphic to a group of permutations.
>
> > [!example] $\sigma = (1\ 3\ 5)(2\ 4)$ in $S_6$
> > Order $\operatorname{lcm}(3, 2) = 6$. Sign: $(+1)(-1) = -1$, odd. $\sigma^{-1} = (1\ 5\ 3)(2\ 4)$. Conjugating relabels: $\tau\sigma\tau^{-1}$ has the same cycle shape, which is why conjugacy classes in $S_n$ correspond to cycle types.

## Key Terms

[[46 Definitions#Group|group]], [[46 Definitions#Abelian group|abelian group]], [[46 Definitions#Order of a group|order of a group]], [[46 Definitions#Order of an element|order of an element]], [[46 Definitions#Cyclic group|cyclic group]], [[46 Definitions#Subgroup|subgroup]], [[46 Definitions#Lagrange's theorem|lagrange's theorem]], [[46 Definitions#Homomorphism|homomorphism]], [[46 Definitions#Isomorphism|isomorphism]], [[46 Definitions#Coset|coset]]

## Summary

A group is a set with an associative operation, identity and inverses; study subgroups, orders, Lagrange's theorem, homomorphisms and symmetry.

---
Worked problems are in [[46 Practice Questions]] and the chapter paper is [[46 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 46})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
