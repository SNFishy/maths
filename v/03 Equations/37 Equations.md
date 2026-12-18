---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 37
page: "eqns"
tags: ["oc/ch37", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] **Eqns** [[36 Equations|◀ 36]] [[38 Equations|38 ▶]]

# 37 · Equations

> [!hero] Chapter 37: Logic, sets and proof

> [!lede]
> Chapter 37: Logic, sets and proof

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### De Morgan's laws
$$ (A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c $$
where $A$, $B$ are sets.
Use to simplify complements and negations.

### Negating quantifiers
$$ \neg(\forall x\,P(x)) \equiv \exists x\,\neg P(x), \qquad \neg(\exists x\,P(x)) \equiv \forall x\,\neg P(x) $$
where $P$ is a predicate.
Use to negate definitions.

### Size of a power set
$$ |\mathcal P(A)| = 2^{|A|} $$
where $A$ is finite.
Use to count subsets.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
