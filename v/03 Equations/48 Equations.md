---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 48
page: "eqns"
tags: ["oc/ch48", "oc/equations"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> [[48 Source Notes|Source]] [[48 Simple Notes|Simple]] [[48 Derivations|Proofs]] [[48 Flashcards|Flashcards]] [[48 Practice Questions|Questions]] [[48 Exam Paper|Paper]] [[48 Definitions|Defs]] **Eqns** [[47 Equations|◀ 47]] [[49 Equations|49 ▶]]

# 48 · Equations

> [!hero] Chapter 48: Vector calculus

> [!lede]
> Chapter 48: Vector calculus

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Green's theorem
$$ \oint_C P\,dx + Q\,dy = \iint_D\left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)dA $$
where $C$ bounds $D$ anticlockwise.
Use for plane line integrals and areas.

### Stokes' theorem
$$ \oint_{\partial S}\mathbf F\cdot d\mathbf r = \iint_S(\nabla\times\mathbf F)\cdot d\mathbf S $$
where orientations agree by the right-hand rule.
Use to swap circulation and curl flux.

### Divergence theorem
$$ \oiint_{\partial V}\mathbf F\cdot d\mathbf S = \iiint_V\nabla\cdot\mathbf F\,dV $$
where $\partial V$ has outward normal.
Use to compute flux through closed surfaces.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
