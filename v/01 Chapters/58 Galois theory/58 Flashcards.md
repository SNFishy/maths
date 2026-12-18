---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 58
page: "flashcards"
tags: ["oc/ch58", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 58"]]})
```

> [!tabs]
> [[58 Source Notes|Source]] [[58 Simple Notes|Simple]] [[58 Derivations|Proofs]] **Flashcards** [[58 Practice Questions|Questions]] [[58 Exam Paper|Paper]] [[58 Definitions|Defs]] [[58 Equations|Eqns]] [[57 Flashcards|◀ 57]] [[59 Flashcards|59 ▶]]

# 58 · Flashcards

> [!lede]
> 58 flashcards for chapter 58. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch58/definitions
Define: Field extension::A pair of fields $K \subseteq L$.
Define: Degree of an extension::$[L : K]$, the dimension of $L$ as a vector space over $K$.
Define: Tower law::$[M : K] = [M : L][L : K]$ for $K \subseteq L \subseteq M$.
Define: Algebraic element::An element that is a root of a non-zero polynomial over the base field.
Define: Minimal polynomial::The monic irreducible polynomial of least degree with $\alpha$ as a root.
Define: Splitting field::The smallest field containing all roots of a polynomial.
Define: Galois group::The group of field automorphisms of $L$ fixing $K$ pointwise.
Define: Fixed field::The set of elements of $L$ fixed by every automorphism in a subgroup $H$.
Define: Solvable group::A group with a chain of subgroups each normal in the next with abelian quotients.

## Name the term
#flashcards/oc/ch58/terms
Which term means: A pair of fields $K \subseteq L$.::Field extension
Which term means: $[L : K]$, the dimension of $L$ as a vector space over $K$.::Degree of an extension
Which term means: $[M : K] = [M : L][L : K]$ for $K \subseteq L \subseteq M$.::Tower law
Which term means: An element that is a root of a non-zero polynomial over the base field.::Algebraic element
Which term means: The monic irreducible polynomial of least degree with $\alpha$ as a root.::Minimal polynomial
Which term means: The smallest field containing all roots of a polynomial.::Splitting field
Which term means: The group of field automorphisms of $L$ fixing $K$ pointwise.::Galois group
Which term means: The set of elements of $L$ fixed by every automorphism in a subgroup $H$.::Fixed field
Which term means: A group with a chain of subgroups each normal in the next with abelian quotients.::Solvable group

## Equations
#flashcards/oc/ch58/equations
Write the equation for: Tower law::$[M : K] = [M : L]\,[L : K]$
In $[M : K] = [M : L]\,[L : K]$, what does each symbol mean?::$K \subseteq L \subseteq M$.
When do you use: Tower law?::Use to compute degrees.
Write the equation for: Galois correspondence::$[L : L^H] = |H|, \qquad \mathrm{Gal}(L/K)\ \text{has order}\ [L : K]$
In $[L : L^H] = |H|, \qquad \mathrm{Gal}(L/K)\ \text{has order}\ [L : K]$, what does each symbol mean?::$L/K$ is finite Galois.
When do you use: Galois correspondence?::Use to match subgroups and fields.
Write the equation for: Cyclotomic Galois group::$\mathrm{Gal}\big(\mathbb Q(\zeta_n)/\mathbb Q\big) \cong (\mathbb Z/n\mathbb Z)^\times, \qquad [\mathbb Q(\zeta_n) : \mathbb Q] = \varphi(n)$
In $\mathrm{Gal}\big(\mathbb Q(\zeta_n)/\mathbb Q\big) \cong (\mathbb Z/n\mathbb Z)^\times, \qquad [\mathbb Q(\zeta_n) : \mathbb Q] = \varphi(n)$, what does each symbol mean?::$\zeta_n$ is a primitive $n$th root of unity.
When do you use: Cyclotomic Galois group?::Use for roots of unity.

## Key facts
#flashcards/oc/ch58/facts
$[\mathbb Q(\sqrt[3]2) : \mathbb Q]$?::3.
$[\mathbb Q(\sqrt2, i) : \mathbb Q]$?::4.
Minimal polynomial of $\sqrt2$ over $\mathbb Q$?::$x^2 - 2$.
$|\mathrm{Gal}(\mathbb Q(\zeta_7)/\mathbb Q)|$?::6.
Galois group of the splitting field of $x^3 - 2$?::$S_3$.
Is $x^5 - 4x + 2$ solvable by radicals?::No (group $S_5$).

## Theorems
#flashcards/oc/ch58/theorems
State the theorem: Tower law::If $K \subseteq L \subseteq M$ are fields, then $[M : K] = [M : L][L : K]$.
Proof idea: Tower law::If $\{a_i\}$ is a basis of $L$ over $K$ and $\{b_j\}$ a basis of $M$ over $L$, then the products $\{a_ib_j\}$ span $M$ over $K$ and are independent, so they form a basis.
State the theorem: Fundamental theorem of Galois theory::For a finite Galois extension $L/K$ with group $G$, $H \mapsto L^H$ is an inclusion-reversing bijection between subgroups of $G$ and intermediate fields, with $[L : L^H] = \lvert H\rvert$; $L^H/K$ is normal if and only if $H \trianglelefteq G$.
Proof idea: Fundamental theorem of Galois theory::Artin's lemma gives $[L : L^H] = \lvert H\rvert$; for a Galois extension $\operatorname{Gal}(L/M)$ is recovered from $M$; conjugate subgroups correspond to conjugate fields, so normality matches.
State the theorem: Degree of a minimal polynomial::If $\alpha$ is algebraic over $K$ with minimal polynomial $m$, then $K(\alpha) \cong K[x]/(m)$ and $[K(\alpha) : K] = \deg m$.
Proof idea: Degree of a minimal polynomial::The evaluation map $K[x] \to K(\alpha)$ has kernel $(m)$, which is maximal because $m$ is irreducible, and $1, \alpha, \dots, \alpha^{\deg m - 1}$ is a basis.
State the theorem: Insolubility of the quintic::There is a quintic over $\mathbb Q$ (for example $x^5 - 6x + 3$) that is not soluble by radicals.
Proof idea: Insolubility of the quintic::It is irreducible by Eisenstein with exactly three real roots, so its Galois group contains a 5-cycle and a transposition and equals $S_5$, which is not a soluble group.
State the theorem: Constructible numbers have degree a power of 2::If $\alpha$ is constructible with ruler and compass then $[\mathbb Q(\alpha) : \mathbb Q]$ is a power of $2$.
Proof idea: Constructible numbers have degree a power of 2::Each construction step solves at most a quadratic, so it lies in a tower of degree-2 extensions; the tower law gives a power of 2. Hence $\sqrt[3]{2}$ (doubling the cube) is not constructible.

## Explain why
#flashcards/oc/ch58/why
Why can't you trisect $60°$ with ruler and compass?::It needs $\cos20°$, a root of the irreducible cubic $8x^3 - 6x - 1$, so it has degree 3, but constructible numbers have degree a power of 2.
Why does the Galois group of a degree $n$ polynomial sit inside $S_n$?::An automorphism fixing $K$ sends roots of $f$ to roots of $f$, and is determined by what it does to them, so it is a permutation of the $n$ roots.

## True or false
#flashcards/oc/ch58/truefalse
True or false: $[\mathbb C : \mathbb R] = 2$.::True. Basis $\{1, i\}$.
True or false: Every polynomial of degree 5 is unsolvable by radicals.::False. E.g. $x^5 - 1$ is solvable.
True or false: The splitting field of $x^2 - 2$ over $\mathbb Q$ is $\mathbb Q(\sqrt2)$.::True. It contains both roots $\pm\sqrt2$.
True or false: There is a field with 6 elements.::False. Finite fields have prime power order.

## Quick questions
#flashcards/oc/ch58/mcq
$[\mathbb Q(\sqrt[4]{2}) : \mathbb Q(\sqrt2)] =$::$2$ (Tower law: $4 = [\ \cdot\ ]\times2$.)
Eisenstein with $p = 3$ shows which is irreducible over $\mathbb Q$?::$x^4 + 6x^2 + 3$ (3 divides 6 and 3; 9 doesn't divide 3.)

## Cause and effect
#flashcards/oc/ch58/cause
What does this lead to: Galois group is not solvable?::The polynomial is not solvable by radicals
What does this lead to: $H$ is a normal subgroup?::The fixed field is Galois over $K$
What does this lead to: Eisenstein's criterion applies?::The polynomial is irreducible over $\mathbb Q$
What does this lead to: Number has degree 3 over $\mathbb Q$?::It is not constructible

## Common mistakes
#flashcards/oc/ch58/mistakes
What is wrong with: "$[\mathbb Q(\sqrt2, \sqrt8) : \mathbb Q] = 4$."::$\sqrt8 = 2\sqrt2$, so the degree is 2.
What is wrong with: "Bigger subgroup ↔ bigger field."::The correspondence reverses inclusion.

## Sequences
#flashcards/oc/ch58/order
Put in order: Computing a Galois group::Find the roots and the splitting field → Compute the degree of the splitting field with the tower law → Note the Galois group has that order → Find how automorphisms can permute the roots → Identify the group (cyclic, $S_3$, $V_4$, ...)

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
