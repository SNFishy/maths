---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 38
page: "eqns"
tags: ["oc/ch38", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] **Eqns** [[37 Equations|◀ 37]] [[39 Equations|39 ▶]]

# 38 · Equations

> [!hero] Chapter 38: Sequences and limits

> [!lede]
> Chapter 38: Sequences and limits

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Definition of convergence
$$ a_n \to L \iff \forall\varepsilon > 0\ \exists N\ \forall n > N:\ |a_n - L| < \varepsilon $$
where $N$ may depend on $\varepsilon$.
Use to prove limits from scratch.

### Squeeze theorem
$$ a_n \le b_n \le c_n,\ a_n \to L,\ c_n \to L \Rightarrow b_n \to L $$
where the inequalities hold eventually.
Use for oscillating terms.

### Monotone convergence
$$ a_n \uparrow,\ a_n \le M \Rightarrow a_n \to \sup_n a_n $$
where $M$ is an upper bound.
Use when you can't find the limit directly.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
