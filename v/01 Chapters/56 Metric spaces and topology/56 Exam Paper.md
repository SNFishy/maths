---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 56
page: "paper"
paper: "CH56"
marks: 61
type: "paper"
markscheme: "56 Mark Scheme"
chapters: [56]
tags: ["oc/paper", "oc/ch56"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 56"]]})
```

> [!tabs]
> [[56 Source Notes|Source]] [[56 Simple Notes|Simple]] [[56 Derivations|Proofs]] [[56 Flashcards|Flashcards]] [[56 Practice Questions|Questions]] **Paper** [[56 Mark Scheme|Mark scheme]] [[56 Definitions|Defs]] [[56 Equations|Eqns]] [[55 Exam Paper|◀ 55]] [[57 Exam Paper|57 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/56 Metric spaces and topology/56 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH56 · Chapter paper
> **Chapter 56: Metric spaces and topology**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[56 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/56 Metric spaces and topology/56 Exam Paper.md", "code": "CH56", "mins": 60, "qs": [[1, 12], [2, 11], [3, 11], [4, 11], [5, 12], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH56", "paper": "01 Chapters/56 Metric spaces and topology/56 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 56})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH56", "where": "paper", "marks": 61, "ms": "01 Chapters/56 Metric spaces and topology/56 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/56 Metric spaces and topology/56 Exam Paper.md", "ms": "01 Chapters/56 Metric spaces and topology/56 Mark Scheme.md", "code": "CH56", "marks": 61})
```

<span class="xq">1</span> This question is about **closure and interior**.

<span class="xp">(a)</span> The interior of $S = (3, 6) \cup \{8\}$ is an open interval $(p, q)$. Find $p + q$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> $T(x) = \frac{x}{5} - 4$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x$ and $g(x) = x^{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find $d_2(\mathbf p, \mathbf q)$ (the Euclidean metric) for $\mathbf p = (3, 0)$ and $\mathbf q = (-2, 1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = 3 x$ and $g(x) = x^{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **contraction mapping theorem**.

<span class="xp">(a)</span> $T(x) = \frac{x}{5} + 5$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $d_1(\mathbf p, \mathbf q)$ (the taxicab metric) for $\mathbf p = (1, 5, 3)$ and $\mathbf q = (3, -5, -5)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the length (Lebesgue measure) of the closure of $S = (0, 4) \cup \{6\}$ in $\mathbb R$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x^{2}$ and $g(x) = 4 x^{3}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> $T(x) = \frac{x}{3} + 5$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **sup metric on functions**.

<span class="xp">(a)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x^{2}$ and $g(x) = 2 x^{3}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> $T(x) = \frac{x}{3} - 1$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find $d_2(\mathbf p, \mathbf q)$ (the Euclidean metric) for $\mathbf p = (4, 1)$ and $\mathbf q = (-4, 1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the length (Lebesgue measure) of the closure of $S = (1, 6]$ in $\mathbb R$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find $d_\infty(\mathbf p, \mathbf q)$ (the sup metric) for $\mathbf p = (0, 4, -2)$ and $\mathbf q = (-3, -2, 5)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **closure and interior**.

<span class="xp">(a)</span> Find the length (Lebesgue measure) of the closure of $S = (-2, -1]$ in $\mathbb R$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = 2 x$ and $g(x) = x^{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> $T(x) = \frac{2 x}{5} - 1$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $d_1(\mathbf p, \mathbf q)$ (the taxicab metric) for $\mathbf p = (0, 1, -5)$ and $\mathbf q = (-4, 4, -2)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> $T(x) = \frac{3 x}{4} - 4$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **contraction mapping theorem**.

<span class="xp">(a)</span> $T(x) = \frac{x}{5} + 1$ is a contraction on $\mathbb R$. Find its unique fixed point. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Find $d_\infty(\mathbf p, \mathbf q)$ (the sup metric) for $\mathbf p = (-2, -5, 1)$ and $\mathbf q = (1, -3, 1)$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The interior of $S = (-2, 1]$ is an open interval $(p, q)$. Find $p + q$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x$ and $g(x) = x^{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Find $d_\infty(f, g) = \sup_{x \in [0, 1]} |f(x) - g(x)|$ for $f(x) = x^{2}$ and $g(x) = 2 x^{3}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why $[0, 1]$ is compact but $(0, 1)$ is not, using open covers. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
