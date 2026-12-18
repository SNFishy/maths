---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 54
page: "derivations"
tags: ["oc/ch54", "oc/derivations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] [[54 Simple Notes|Simple]] **Proofs** [[54 Flashcards|Flashcards]] [[54 Practice Questions|Questions]] [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Derivations|◀ 53]] [[55 Derivations|55 ▶]]

# 54 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 54, step by step. Practise putting the steps in order in [[Build the Proof]].

## Separating the heat equation

> [!given] Start
> Substitute $u = X(x)T(t)$ into $u_t = ku_{xx}$.

1. $XT' = kX''T$, so $\frac{T'}{kT} = \frac{X''}{X}$.
2. The left depends only on $t$ and the right only on $x$, so both equal a constant $-\lambda$.
3. With $X(0) = X(L) = 0$, non-zero solutions need $\lambda = (\frac{n\pi}{L})^2$, $X = \sin\frac{n\pi x}{L}$, and then $T = e^{-k\lambda t}$.

> [!result] Result
> $u_n = e^{-k(n\pi/L)^2t}\sin\frac{n\pi x}{L}$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
