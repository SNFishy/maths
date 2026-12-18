---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 21
page: "eqns"
tags: ["oc/ch21", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] **Eqns** [[20 Equations|◀ 20]] [[22 Equations|22 ▶]]

# 21 · Equations

> [!hero] Chapter 21: Probability

> [!lede]
> Chapter 21: Probability

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Addition rule
$$ P(A\cup B) = P(A) + P(B) - P(A\cap B) $$
where $A$, $B$ are any events.
Use for "A or B".

### Conditional probability
$$ P(A\mid B) = \frac{P(A\cap B)}{P(B)} $$
where $P(B) > 0$.
Use for "given".

### Bayes' theorem
$$ P(A\mid B) = \frac{P(B\mid A)P(A)}{P(B\mid A)P(A) + P(B\mid A')P(A')} $$
where $A$, $A'$ partition the space.
Use to reverse a conditional.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
