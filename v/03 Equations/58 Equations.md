---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 58
page: "eqns"
tags: ["oc/ch58", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 58"]]})
```

> [!tabs]
> [[58 Source Notes|Source]] [[58 Simple Notes|Simple]] [[58 Derivations|Proofs]] [[58 Flashcards|Flashcards]] [[58 Practice Questions|Questions]] [[58 Exam Paper|Paper]] [[58 Definitions|Defs]] **Eqns** [[57 Equations|◀ 57]] [[59 Equations|59 ▶]]

# 58 · Equations

> [!hero] Chapter 58: Galois theory

> [!lede]
> Chapter 58: Galois theory

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Tower law
$$ [M : K] = [M : L]\,[L : K] $$
where $K \subseteq L \subseteq M$.
Use to compute degrees.

### Galois correspondence
$$ [L : L^H] = |H|, \qquad \mathrm{Gal}(L/K)\ \text{has order}\ [L : K] $$
where $L/K$ is finite Galois.
Use to match subgroups and fields.

### Cyclotomic Galois group
$$ \mathrm{Gal}\big(\mathbb Q(\zeta_n)/\mathbb Q\big) \cong (\mathbb Z/n\mathbb Z)^\times, \qquad [\mathbb Q(\zeta_n) : \mathbb Q] = \varphi(n) $$
where $\zeta_n$ is a primitive $n$th root of unity.
Use for roots of unity.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
