---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 8
page: "eqns"
tags: ["oc/ch08", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] **Eqns** [[07 Equations|◀ 7]] [[09 Equations|9 ▶]]

# 8 · Equations

> [!hero] Chapter 8: The binomial expansion

> [!lede]
> Chapter 8: The binomial expansion

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Binomial coefficient
$$ \binom nr = \frac{n!}{r!\,(n - r)!} $$
where $0 \le r \le n$.
Use it for coefficients and for counting choices.

### Binomial theorem
$$ (a + b)^n = \sum_{r=0}^{n}\binom nr a^{n-r}b^r $$
where $n$ is a positive integer.
Use it to expand brackets or find a single coefficient.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
