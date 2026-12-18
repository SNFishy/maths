---
cssclasses: ["oc-wide", "oc-tool", "oc-explore", "oc-site"]
tags: ["oc/explore"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] **[[Explore|Explore]]** [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Explore", "Explore"], [null, "Graph Lab"]]})
```

> [!subnav]
> [[Explore|Overview]] [[Chapter Mind Maps|Mind Maps]] [[Course Map|Course Map]] [[Study Ambience|Ambience]]

# Graph Lab

> [!lede]
> Interactive graphs: move the sliders and watch the maths change

> [!about]- How this page works
> Four labs. **Transformations**: y = a f(b(x − c)) + d with sliders, and the transformations listed in order. **Polar curves**: trace r = f(θ) and see the area swept. **Phase portraits**: a linear system with its eigenvalues and type of fixed point, or a nonlinear one; tap to start a trajectory. **Distributions**: binomial, Poisson, geometric, normal, exponential and uniform, with any probability shaded. Type your own functions the same way you type answers. Drag to move, scroll or use ＋ / － to zoom.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/graph")
```

> [!pagefoot]
> [[Explore|← Back to Explore]] [[00 Home|⌂ Home]]
