---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 51
page: "source"
tags: ["oc/ch51", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 51"]]})
```

> [!tabs]
> **Source** [[51 Simple Notes|Simple]] [[51 Derivations|Proofs]] [[51 Flashcards|Flashcards]] [[51 Practice Questions|Questions]] [[51 Exam Paper|Paper]] [[51 Definitions|Defs]] [[51 Equations|Eqns]] [[50 Source Notes|◀ 50]] [[52 Source Notes|52 ▶]]

# 51 · Rings and fields

> [!lede]
> The full notes for chapter 51, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 51 · Source Notes
> Written for this site from standard second-year algebra courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 51, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 51})
```

## Contents
[[#51.1 Rings|51.1]] · [[#51.2 Integral domains and fields|51.2]] · [[#51.3 Ideals and quotients|51.3]] · [[#51.4 Euclidean domains and factorisation|51.4]] · [[#51.5 Polynomial rings|51.5]]

## 51.1 Rings

> [!sec]- Read 51.1
> A **ring** $(R, +, \times)$ is an abelian group under $+$, with associative multiplication distributing over addition; we assume a multiplicative identity 1. Examples: $\mathbb Z$, $\mathbb Z_n$, $\mathbb R[x]$, $M_n(\mathbb R)$ (non-commutative). A **unit** has a multiplicative inverse. A **zero divisor** is $a \ne 0$ with $ab = 0$ for some $b \ne 0$.
>
> A ring has $+$ and $\times$, with $(R, +)$ an abelian group, $\times$ associative, and distributive laws. Examples: $\mathbb Z$, $\mathbb Z_n$, polynomials, matrices (non-commutative), $\mathbb Z[i]$. In any ring $0a = 0$ and $(-a)b = -(ab)$.


## 51.2 Integral domains and fields

> [!sec]- Read 51.2
> An **integral domain** is a commutative ring with no zero divisors (so cancellation works). A **field** is a commutative ring where every non-zero element is a unit. Every field is an integral domain; every finite integral domain is a field. $\mathbb Z_n$ is a field iff $n$ is prime.
>
> An **integral domain** has no zero divisors ($ab = 0 \Rightarrow a = 0$ or $b = 0$), so cancellation works. A **field** has inverses for all non-zero elements. $\mathbb Z_n$ is a field iff $n$ is prime; every finite integral domain is a field.
>
> > [!example] Zero divisors in $\mathbb Z_{12}$
> > $3 \times 4 = 12 \equiv 0$, so $\mathbb Z_{12}$ is not an integral domain. The units are $1, 5, 7, 11$ (those coprime to $12$).


## 51.3 Ideals and quotients

> [!sec]- Read 51.3
> An **ideal** $I \subseteq R$ is an additive subgroup with $rI \subseteq I$ for all $r \in R$. The **quotient ring** $R/I$ has cosets $a + I$. Kernels of ring homomorphisms are ideals; $R/\ker\phi \cong \operatorname{im}\phi$. $I$ is **maximal** iff $R/I$ is a field, **prime** iff $R/I$ is an integral domain.
>
> An **ideal** $I$ absorbs multiplication ($r \in R$, $a \in I \Rightarrow ra \in I$), and is exactly what makes the quotient $R/I$ a ring. $R/I$ is an integral domain iff $I$ is **prime**, a field iff $I$ is **maximal**.
>
> > [!example] $\mathbb R[x]/(x^2 + 1) \cong \mathbb C$
> > In the quotient $x^2 = -1$, so every class is $a + bx$ with $x$ playing the role of $i$. Since $x^2 + 1$ is irreducible over $\mathbb R$, the ideal is maximal and the quotient is a field.


## 51.4 Euclidean domains and factorisation

> [!sec]- Read 51.4
> A **Euclidean domain** has a division algorithm ($\mathbb Z$, $F[x]$, Gaussian integers $\mathbb Z[i]$). Euclidean ⇒ **principal ideal domain** ⇒ **unique factorisation domain**. The Euclidean algorithm finds gcds and Bézout coefficients: $\gcd(a, b) = ax + by$.
>
> > [!example] $\gcd(252, 198)$
> > $252 = 198 + 54$, $198 = 3\cdot54 + 36$, $54 = 36 + 18$, $36 = 2\cdot18$. So $\gcd = 18$.
>
> In a **Euclidean domain** (e.g. $\mathbb Z$, $F[x]$, $\mathbb Z[i]$) division with remainder gives the Euclidean algorithm, so every ideal is principal and factorisation into irreducibles is unique. Uniqueness can fail elsewhere: in $\mathbb Z[\sqrt{-5}]$, $6 = 2\times3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$.
>
> > [!example] gcd and Bézout in $\mathbb Z$
> > $\gcd(252, 198)$: $252 = 198 + 54$, $198 = 3\cdot54 + 36$, $54 = 36 + 18$, $36 = 2\cdot18$. So the gcd is $18$; back-substituting, $18 = 4\cdot252 - 5\cdot198$.
>
> > [!example] Sums of two squares
> > In $\mathbb Z[i]$, $13 = (3 + 2i)(3 - 2i)$, matching $13 = 3^2 + 2^2$. A prime $p$ splits like this exactly when $p = 2$ or $p \equiv 1 \pmod 4$.


## 51.5 Polynomial rings

> [!sec]- Read 51.5
> In $F[x]$ ($F$ a field), $(p(x))$ is maximal iff $p$ is **irreducible**, so $F[x]/(p)$ is a field. E.g. $\mathbb R[x]/(x^2 + 1) \cong \mathbb C$, and $\mathbb Z_2[x]/(x^2 + x + 1)$ is a field with 4 elements. Tests: a degree 2 or 3 polynomial is irreducible iff it has no root; **Eisenstein's criterion** for $\mathbb Q[x]$.
>
> Over a field $F$, $F[x]$ behaves like $\mathbb Z$: the factor theorem holds, a degree-$n$ polynomial has at most $n$ roots, and a degree $2$ or $3$ polynomial is irreducible iff it has no root. **Gauss's lemma**: a primitive integer polynomial that factorises over $\mathbb Q$ factorises over $\mathbb Z$. **Eisenstein**: if a prime $p$ divides every coefficient except the leading one and $p^2$ does not divide the constant, the polynomial is irreducible over $\mathbb Q$ (e.g. $x^5 - 6x + 3$ with $p = 3$).

## Key Terms

[[51 Definitions#Ring|ring]], [[51 Definitions#Unit|unit]], [[51 Definitions#Zero divisor|zero divisor]], [[51 Definitions#Integral domain|integral domain]], [[51 Definitions#Field|field]], [[51 Definitions#Ideal|ideal]], [[51 Definitions#Maximal ideal|maximal ideal]], [[51 Definitions#Principal ideal domain|principal ideal domain]], [[51 Definitions#Irreducible polynomial|irreducible polynomial]]

## Summary

Rings have addition and multiplication; study integral domains, ideals, quotient rings, Euclidean domains, polynomial rings and fields.

---
Worked problems are in [[51 Practice Questions]] and the chapter paper is [[51 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 51})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 51, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
