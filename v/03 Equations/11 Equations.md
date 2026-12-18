---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 11
page: "eqns"
tags: ["oc/ch11", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 11"]]})
```

> [!tabs]
> [[11 Source Notes|Source]] [[11 Simple Notes|Simple]] [[11 Derivations|Proofs]] [[11 Flashcards|Flashcards]] [[11 Practice Questions|Questions]] [[11 Exam Paper|Paper]] [[11 Definitions|Defs]] **Eqns** [[10 Equations|◀ 10]] [[12 Equations|12 ▶]]

# 11 · Equations

> [!hero] Chapter 11: Differentiation

> [!lede]
> Chapter 11: Differentiation

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Derivative from first principles
$$ f'(x) = \lim_{h\to0}\frac{f(x+h)-f(x)}{h} $$
where $h$ is a small change in $x$.
Use it to prove derivatives of simple functions.

### Power rule
$$ \frac{d}{dx}x^n = nx^{n-1} $$
where $n$ is any real constant.
Use it on every power of $x$, including negative and fractional.

### Equation of a tangent
$$ y - f(a) = f'(a)(x - a) $$
where $a$ is the $x$-coordinate of the point.
Use it to find the tangent; replace $f'(a)$ by $-\frac{1}{f'(a)}$ for the normal.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
