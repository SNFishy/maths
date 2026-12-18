---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 8
page: "markscheme"
paper: "CH08"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] [[08 Practice Questions|Questions]] [[08 Exam Paper|Paper]] **Mark scheme** [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Exam Paper|◀ 7]] [[09 Exam Paper|9 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/08 The binomial expansion/08 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH08", "where": "ms", "marks": 58})
```

> [!ms] CH08 Mark Scheme · Chapter 8: The binomial expansion
> Maximum mark **58**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = - \frac{1}{2}$, $u = 2x$ ✓ <br> $= \frac{3 x^{2}}{2} - x + 1$ ✓ <br> Correct method ✓ <br> Answer: $1 - x + \frac{3 x^{2}}{2},\ \vert x\vert  < \frac{1}{2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1 - x + \frac{3 x^{2}}{2},\ \vert x\vert  < \frac{1}{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | The term is $\dbinom{4}{4}(2)^{0}(\frac{1}{2}x)^{4}$ ✓ <br> $= 1 \times 1 \times \frac{1}{16}$ ✓ <br> Answer: $\frac{1}{16}$ ✓ | 3 | M1 M1 A1 | Final answer $\frac{1}{16}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $(1)^{9} + \dbinom{9}{1}(1)^{8}(-1x) + \dbinom{9}{2}(1)^{7}(-1x)^2$ ✓ <br> Correct method ✓ <br> Answer: $1 - 9 x + 36 x^{2}$ ✓ | 3 | M1 M1 A1 | Final answer $1 - 9 x + 36 x^{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | $(1)^{4} + \dbinom{4}{1}(1)^{3}(1x) + \dbinom{4}{2}(1)^{2}(1x)^2$ ✓ <br> Correct method ✓ <br> Answer: $1 + 4 x + 6 x^{2}$ ✓ | 3 | M1 M1 A1 | Final answer $1 + 4 x + 6 x^{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = \frac{1}{3}$, $u = -2x$ ✓ <br> $= - \frac{4 x^{2}}{9} - \frac{2 x}{3} + 1$ ✓ <br> Correct method ✓ <br> Answer: $1 - \frac{2 x}{3} - \frac{4 x^{2}}{9},\ \vert x\vert  < \frac{1}{2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1 - \frac{2 x}{3} - \frac{4 x^{2}}{9},\ \vert x\vert  < \frac{1}{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Answer: $20$ ✓ | 1 | B1 | Final answer $20$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | The term is $\dbinom{9}{2}(3)^{7}(-2x)^{2}$ ✓ <br> $= 36 \times 2187 \times 4$ ✓ <br> Answer: $314928$ ✓ | 3 | M1 M1 A1 | Final answer $314928$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = \frac{1}{3}$, $u = 3x$ ✓ <br> $= - x^{2} + x + 1$ ✓ <br> Correct method ✓ <br> Answer: $1 + x - x^{2},\ \vert x\vert  < \frac{1}{3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1 + x - x^{2},\ \vert x\vert  < \frac{1}{3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | $(3)^{4} + \dbinom{4}{1}(3)^{3}(1x) + \dbinom{4}{2}(3)^{2}(1x)^2$ ✓ <br> Correct method ✓ <br> Answer: $81 + 108 x + 54 x^{2}$ ✓ | 3 | M1 M1 A1 | Final answer $81 + 108 x + 54 x^{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | The term is $\dbinom{4}{4}(3)^{0}(3x)^{4}$ ✓ <br> $= 1 \times 1 \times 81$ ✓ <br> Answer: $81$ ✓ | 3 | M1 M1 A1 | Final answer $81$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | The term is $\dbinom{6}{2}(-1)^{4}(-3x)^{2}$ ✓ <br> $= 15 \times 1 \times 9$ ✓ <br> Answer: $135$ ✓ | 3 | M1 M1 A1 | Final answer $135$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Answer: $1365$ ✓ | 1 | B1 | Final answer $1365$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = \frac{3}{2}$, $u = 2x$ ✓ <br> $= \frac{3 x^{2}}{2} + 3 x + 1$ ✓ <br> Correct method ✓ <br> Answer: $1 + 3 x + \frac{3 x^{2}}{2},\ \vert x\vert  < \frac{1}{2}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1 + 3 x + \frac{3 x^{2}}{2},\ \vert x\vert  < \frac{1}{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | $(1)^{6} + \dbinom{6}{1}(1)^{5}(-2x) + \dbinom{6}{2}(1)^{4}(-2x)^2$ ✓ <br> Correct method ✓ <br> Answer: $1 - 12 x + 60 x^{2}$ ✓ | 3 | M1 M1 A1 | Final answer $1 - 12 x + 60 x^{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Answer: $715$ ✓ | 1 | B1 | Final answer $715$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = \frac{1}{2}$, $u = 3x$ ✓ <br> $= - \frac{9 x^{2}}{8} + \frac{3 x}{2} + 1$ ✓ <br> Correct method ✓ <br> Answer: $1 + \frac{3 x}{2} - \frac{9 x^{2}}{8},\ \vert x\vert  < \frac{1}{3}$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1 + \frac{3 x}{2} - \frac{9 x^{2}}{8},\ \vert x\vert  < \frac{1}{3}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $(2)^{6} + \dbinom{6}{1}(2)^{5}(2x) + \dbinom{6}{2}(2)^{4}(2x)^2$ ✓ <br> Correct method ✓ <br> Answer: $64 + 384 x + 960 x^{2}$ ✓ | 3 | M1 M1 A1 | Final answer $64 + 384 x + 960 x^{2}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | The term is $\dbinom{4}{4}(3)^{0}(-2x)^{4}$ ✓ <br> $= 1 \times 1 \times 16$ ✓ <br> Answer: $16$ ✓ | 3 | M1 M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | $1 + 4x = 1.2$ so $x = 0.05$ ✓ <br> Valid for $\lvert 4x\rvert < 1$, i.e. $\lvert x\rvert < \tfrac14$ ✓ <br> $0.05$ is inside that range ✓ <br> Small $x$ means later terms shrink quickly ✓ <br> Compare with a calculator, or the size of the first omitted term ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
