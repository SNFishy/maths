---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 51
page: "paper"
paper: "CH51"
marks: 58
type: "paper"
markscheme: "51 Mark Scheme"
chapters: [51]
tags: ["oc/paper", "oc/ch51"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 51"]]})
```

> [!tabs]
> [[51 Source Notes|Source]] [[51 Simple Notes|Simple]] [[51 Derivations|Proofs]] [[51 Flashcards|Flashcards]] [[51 Practice Questions|Questions]] **Paper** [[51 Mark Scheme|Mark scheme]] [[51 Definitions|Defs]] [[51 Equations|Eqns]] [[50 Exam Paper|◀ 50]] [[52 Exam Paper|52 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/51 Rings and fields/51 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH51 · Chapter paper
> **Chapter 51: Rings and fields**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[51 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/51 Rings and fields/51 Exam Paper.md", "code": "CH51", "mins": 60, "qs": [[1, 11], [2, 10], [3, 11], [4, 11], [5, 11], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH51", "paper": "01 Chapters/51 Rings and fields/51 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 51})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH51", "where": "paper", "marks": 58, "ms": "01 Chapters/51 Rings and fields/51 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/51 Rings and fields/51 Exam Paper.md", "ms": "01 Chapters/51 Rings and fields/51 Mark Scheme.md", "code": "CH51", "marks": 58})
```

<span class="xq">1</span> This question is about **finite fields**.

<span class="xp">(a)</span> What is the order of the (cyclic) multiplicative group of $\mathbb F_{7}$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Solve $5x \equiv 5 \pmod{9}$, giving $x$ with $0 \le x < 9$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the monic gcd of $x^{3} + 3 x^{2} - 6 x - 8$ and $x^{3} - 4 x^{2} - 20 x + 48$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the smallest non-negative $x$ with $x \equiv 2 \pmod{4}$ and $x \equiv 0 \pmod{7}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> How many non-zero zero divisors does $\mathbb Z_{18}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **units and zero divisors**.

<span class="xp">(a)</span> How many units does $\mathbb Z_{32}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Solve $11x \equiv 18 \pmod{20}$, giving $x$ with $0 \le x < 20$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the smallest non-negative $x$ with $x \equiv 1 \pmod{4}$ and $x \equiv 4 \pmod{7}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the monic gcd of $x^{3} - 2 x^{2} - 5 x + 6$ and $x^{3} - x^{2} - 9 x + 9$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **linear congruences**.

<span class="xp">(a)</span> Solve $7x \equiv 5 \pmod{20}$, giving $x$ with $0 \le x < 20$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many units does $\mathbb Z_{39}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the smallest non-negative $x$ with $x \equiv 2 \pmod{4}$ and $x \equiv 4 \pmod{9}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What is the order of the (cyclic) multiplicative group of $\mathbb F_{9}$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Find the monic gcd of $x^{3} - 4 x$ and $x^{3} - 2 x^{2} - 8 x$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **finite fields**.

<span class="xp">(a)</span> What is the order of the (cyclic) multiplicative group of $\mathbb F_{3}$? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Solve $14x \equiv 10 \pmod{17}$, giving $x$ with $0 \le x < 17$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Find the monic gcd of $x^{3} - 2 x^{2} - 16 x + 32$ and $x^{3} - 6 x^{2} - 16 x + 96$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find the smallest non-negative $x$ with $x \equiv 4 \pmod{7}$ and $x \equiv 7 \pmod{9}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> How many units does $\mathbb Z_{10}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **linear congruences**.

<span class="xp">(a)</span> Solve $11x \equiv 2 \pmod{15}$, giving $x$ with $0 \le x < 15$. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many units does $\mathbb Z_{30}$ have? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An irreducible polynomial of degree $1$ over $\mathbb F_{7}$ defines a field $\mathbb F_{7}[x]/(f)$. How many elements does it have? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find the smallest non-negative $x$ with $x \equiv 1 \pmod{4}$ and $x \equiv 0 \pmod{9}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Find the monic gcd of $x^{3} + 3 x^{2} - 16 x - 48$ and $x^{3} + 9 x^{2} + 26 x + 24$ in $\mathbb Q[x]$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain why $\mathbb Z_6$ is not an integral domain but $\mathbb Z_7$ is a field, and what property of $6$ and $7$ is responsible. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
