---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 58
page: "source"
tags: ["oc/ch58", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 58"]]})
```

> [!tabs]
> **Source** [[58 Simple Notes|Simple]] [[58 Derivations|Proofs]] [[58 Flashcards|Flashcards]] [[58 Practice Questions|Questions]] [[58 Exam Paper|Paper]] [[58 Definitions|Defs]] [[58 Equations|Eqns]] [[57 Source Notes|◀ 57]] [[59 Source Notes|59 ▶]]

# 58 · Galois theory

> [!lede]
> The full notes for chapter 58, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 58 · Source Notes
> Written for this site from standard third-year algebra courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 58, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 58})
```

## Contents
[[#58.1 Field extensions|58.1]] · [[#58.2 Irreducibility tests|58.2]] · [[#58.3 Splitting fields and automorphisms|58.3]] · [[#58.4 The fundamental theorem|58.4]] · [[#58.5 Consequences|58.5]]

## 58.1 Field extensions

> [!sec]- Read 58.1
> If $K \subseteq L$ are fields, $L$ is a vector space over $K$ and its dimension is the **degree** $[L : K]$. **Tower law**: $[M : K] = [M : L][L : K]$. An element $\alpha$ is **algebraic** over $K$ if it is a root of a non-zero polynomial over $K$; its **minimal polynomial** is the monic irreducible one, and $[K(\alpha) : K]$ equals its degree.
>
> > [!example] $\mathbb Q(\sqrt2, \sqrt3)$
> > $[\mathbb Q(\sqrt2) : \mathbb Q] = 2$ and $\sqrt3 \notin \mathbb Q(\sqrt2)$, so the degree is $2\times2 = 4$; $\sqrt2 + \sqrt3$ has minimal polynomial $x^4 - 10x^2 + 1$.
>
> The **degree** $[L : K]$ is the dimension of $L$ as a vector space over $K$. The **tower law** $[M : K] = [M : L][L : K]$ is the main counting tool. For $\alpha$ algebraic over $K$, $[K(\alpha) : K]$ equals the degree of its **minimal polynomial**.
>
> > [!example] $[\mathbb Q(\sqrt2, \sqrt3) : \mathbb Q] = 4$
> > $[\mathbb Q(\sqrt2) : \mathbb Q] = 2$. $\sqrt3 \notin \mathbb Q(\sqrt2)$ (if $\sqrt3 = a + b\sqrt2$, squaring forces $ab = 0$, and neither case works), so $x^2 - 3$ stays irreducible and the next step has degree $2$. Total $4$, with basis $1, \sqrt2, \sqrt3, \sqrt6$. In fact $\mathbb Q(\sqrt2, \sqrt3) = \mathbb Q(\sqrt2 + \sqrt3)$.


## 58.2 Irreducibility tests

> [!sec]- Read 58.2
> Rational root test; reduction mod $p$; **Eisenstein**: if prime $p$ divides every coefficient except the leading one and $p^2$ doesn't divide the constant, the polynomial is irreducible over $\mathbb Q$. $\Phi_p(x) = x^{p-1} + \cdots + 1$ is irreducible (Eisenstein after $x \to x + 1$).
>
> Tests for irreducibility over $\mathbb Q$: rational root test (enough for degrees $2$ and $3$); **Eisenstein** (possibly after substituting $x \mapsto x + 1$); reduction mod $p$ (if the reduction is irreducible and the degree is kept, the original is irreducible).
>
> > [!example] $x^4 + x^3 + x^2 + x + 1$ is irreducible
> > Substitute $x = y + 1$: $\frac{(y + 1)^5 - 1}{y} = y^4 + 5y^3 + 10y^2 + 10y + 5$, Eisenstein at $5$. The same trick shows every cyclotomic polynomial $\Phi_p$ for prime $p$ is irreducible.


## 58.3 Splitting fields and automorphisms

> [!sec]- Read 58.3
> The **splitting field** of $f$ is the smallest extension containing all its roots. An extension is **Galois** if it is the splitting field of a separable polynomial (normal and separable). The **Galois group** $\mathrm{Gal}(L/K)$ is the group of automorphisms of $L$ fixing $K$; for a Galois extension $|\mathrm{Gal}(L/K)| = [L : K]$. Automorphisms permute the roots of $f$, so $\mathrm{Gal}$ embeds in $S_n$.
>
> The **splitting field** of $f$ is the smallest field containing all its roots. Automorphisms of it fixing the base field permute the roots, so the **Galois group** sits inside $S_n$.
>
> > [!example] Splitting field of $x^3 - 2$
> > Roots $\sqrt[3]2$, $\sqrt[3]2\,\omega$, $\sqrt[3]2\,\omega^2$ with $\omega = e^{2\pi i/3}$. Splitting field $\mathbb Q(\sqrt[3]2, \omega)$ of degree $3 \times 2 = 6$, and the Galois group is all of $S_3$.


## 58.4 The fundamental theorem

> [!sec]- Read 58.4
> For a finite Galois extension $L/K$ with group $G$: intermediate fields $K \subseteq M \subseteq L$ correspond bijectively (inclusion-reversing) to subgroups $H \le G$ via $M \mapsto \mathrm{Gal}(L/M)$, $H \mapsto L^H$ (the fixed field). $[L : M] = |H|$, and $M/K$ is Galois iff $H$ is normal, with $\mathrm{Gal}(M/K) \cong G/H$.
>
> For a Galois (normal and separable) extension $L/K$ with group $G$, subgroups $H \le G$ correspond to intermediate fields $L^H$, reversing inclusion, with $[L : L^H] = |H|$; normal subgroups correspond to intermediate fields that are themselves Galois over $K$.
>
> > [!example] Subfields of $\mathbb Q(\sqrt2, \sqrt3)$
> > The Galois group is $\{1, \sigma, \tau, \sigma\tau\} \cong V_4$ where $\sigma$ flips $\sqrt2$ and $\tau$ flips $\sqrt3$. Its three subgroups of order $2$ fix $\mathbb Q(\sqrt3)$, $\mathbb Q(\sqrt2)$ and $\mathbb Q(\sqrt6)$: exactly three intermediate fields.


## 58.5 Consequences

> [!sec]- Read 58.5
> Finite fields: $\mathbb F_{p^n}$ exists and is unique, with cyclic Galois group generated by Frobenius $x \mapsto x^p$. $\mathrm{Gal}(\mathbb Q(\zeta_n)/\mathbb Q) \cong (\mathbb Z/n)^\times$. A polynomial is **solvable by radicals** iff its Galois group is **solvable**; $S_5$ is not, so the general quintic has no formula (Abel–Ruffini). Ruler-and-compass constructible numbers lie in towers of degree $2^k$, so you can't double the cube or trisect $60°$.
>
> A polynomial is **solvable by radicals** iff its Galois group is a solvable group. $S_5$ is not solvable (because $A_5$ is simple), and $x^5 - 6x + 3$ (irreducible by Eisenstein, with exactly three real roots) has Galois group $S_5$, so there is no formula in radicals for its roots. Ruler-and-compass constructions only produce numbers in towers of degree-$2$ extensions, so a constructible number has degree a power of $2$: doubling the cube ($\sqrt[3]2$, degree $3$) and trisecting $60°$ ($\cos20°$, root of $8x^3 - 6x - 1$, degree $3$) are impossible.

## Key Terms

[[58 Definitions#Field extension|field extension]], [[58 Definitions#Degree of an extension|degree of an extension]], [[58 Definitions#Tower law|tower law]], [[58 Definitions#Algebraic element|algebraic element]], [[58 Definitions#Minimal polynomial|minimal polynomial]], [[58 Definitions#Splitting field|splitting field]], [[58 Definitions#Galois group|galois group]], [[58 Definitions#Fixed field|fixed field]], [[58 Definitions#Solvable group|solvable group]]

## Summary

Field extensions, degrees and minimal polynomials; the Galois group of a polynomial and the correspondence between subgroups and intermediate fields, leading to insolvability of the quintic.

---
Worked problems are in [[58 Practice Questions]] and the chapter paper is [[58 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 58})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 58, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
