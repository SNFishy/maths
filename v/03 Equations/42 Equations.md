---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 42
page: "eqns"
tags: ["oc/ch42", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] [[42 Flashcards|Flashcards]] [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] **Eqns** [[41 Equations|◀ 41]] [[43 Equations|43 ▶]]

# 42 · Equations

> [!hero] Chapter 42: Linear systems and vector spaces

> [!lede]
> Chapter 42: Linear systems and vector spaces

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Rank–nullity theorem
$$ \dim V = \operatorname{rank}(T) + \operatorname{nullity}(T) $$
where $T: V \to W$ is linear and $V$ finite-dimensional.
Use to find dimensions of kernels and images.

### Linear map conditions
$$ T(\lambda\mathbf u + \mu\mathbf v) = \lambda T(\mathbf u) + \mu T(\mathbf v) $$
where $\lambda, \mu$ are scalars.
Use to check linearity.

### General solution
$$ \mathbf x = \mathbf x_p + \mathbf n, \quad \mathbf n \in \ker A $$
where $A\mathbf x_p = \mathbf b$.
Use to describe all solutions of a linear system.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
