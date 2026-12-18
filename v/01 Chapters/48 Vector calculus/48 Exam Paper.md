---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 48
page: "paper"
paper: "CH48"
marks: 58
type: "paper"
markscheme: "48 Mark Scheme"
chapters: [48]
tags: ["oc/paper", "oc/ch48"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 48"]]})
```

> [!tabs]
> [[48 Source Notes|Source]] [[48 Simple Notes|Simple]] [[48 Derivations|Proofs]] [[48 Flashcards|Flashcards]] [[48 Practice Questions|Questions]] **Paper** [[48 Mark Scheme|Mark scheme]] [[48 Definitions|Defs]] [[48 Equations|Eqns]] [[47 Exam Paper|◀ 47]] [[49 Exam Paper|49 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/48 Vector calculus/48 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH48 · Chapter paper
> **Chapter 48: Vector calculus**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[48 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/48 Vector calculus/48 Exam Paper.md", "code": "CH48", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 10], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH48", "paper": "01 Chapters/48 Vector calculus/48 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 48})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH48", "where": "paper", "marks": 58, "ms": "01 Chapters/48 Vector calculus/48 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/48 Vector calculus/48 Exam Paper.md", "ms": "01 Chapters/48 Vector calculus/48 Mark Scheme.md", "code": "CH48", "marks": 58})
```

<span class="xq">1</span> This question is about **curl**.

<span class="xp">(a)</span> Find $\nabla\times\mathbf F$ at $(1, -2, -1)$ for $\mathbf F = (\sin{\left(y \right)}, \cos{\left(x \right)}, z)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $\mathbf F = (- 6 x y + z, - 3 x^{2} + 3 z^{2}, x + 6 y z)$ is conservative. Find a potential $\phi$ with $\nabla\phi = \mathbf F$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\nabla^2 f$ for $f = x^{2} y + y^{3}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Evaluate $\displaystyle\int_C - 3 y\,dx + x\,dy$ along the straight line from $(1, 2)$ to $(-1, 2)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **curl**.

<span class="xp">(a)</span> Find $\nabla\times\mathbf F$ at $(0, -2, -1)$ for $\mathbf F = (y z, x z, x y)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (x + y, y - z, - 3 z)$ through the surface of the cube $[0, 3]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (y z, x z, x y)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $\nabla^2 f$ for $f = x^{3} - 3 x y^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **curl**.

<span class="xp">(a)</span> Find $\nabla\times\mathbf F$ at $(-1, -2, 1)$ for $\mathbf F = (y z, x z, x y)$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (x + y, y - z, z)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $\nabla^2 f$ for $f = e^{x} \cos{\left(y \right)}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (\sin{\left(y \right)}, \cos{\left(x \right)}, z)$ through the surface of the cube $[0, 3]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **divergence**.

<span class="xp">(a)</span> Find $\nabla\cdot\mathbf F$ for $\mathbf F = (x^{2} y, - y z, x z^{2})$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\int_C - 2 y\,dx + - 3 x\,dy$ along the straight line from $(1, -3)$ to $(1, 1)$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Find $\nabla^2 f$ for $f = x^{2} + y^{2} + z^{2}$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (\sin{\left(y \right)}, \cos{\left(x \right)}, z)$ through the surface of the cube $[0, 1]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **curl**.

<span class="xp">(a)</span> Find $\nabla\times\mathbf F$ at $(1, -2, -1)$ for $\mathbf F = (3 x^{2}, - 3 y^{2}, - 2 z^{2})$. (Type three components.) <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Evaluate $\displaystyle\oint_C 2 y\,dx + x\,dy$ anticlockwise round the circle $x^2 + y^2 = 1$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use the divergence theorem to find the outward flux of $\mathbf F = (y z, x z, x y)$ through the surface of the cube $[0, 1]^3$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> For a fluid with velocity field $\mathbf v$, interpret $\nabla\cdot\mathbf v$ and $\nabla\times\mathbf v$ physically, and say what $\nabla\cdot\mathbf v = 0$ means. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
