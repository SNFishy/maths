---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 43
page: "markscheme"
paper: "CH43"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 43"]]})
```

> [!tabs]
> [[43 Source Notes|Source]] [[43 Simple Notes|Simple]] [[43 Derivations|Proofs]] [[43 Flashcards|Flashcards]] [[43 Practice Questions|Questions]] [[43 Exam Paper|Paper]] **Mark scheme** [[43 Definitions|Defs]] [[43 Equations|Eqns]] [[42 Exam Paper|◀ 42]] [[44 Exam Paper|44 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/43 Eigenvalues and diagonalisation/43 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH43", "where": "ms", "marks": 56})
```

> [!ms] CH43 Mark Scheme · Chapter 43: Eigenvalues and diagonalisation
> Maximum mark **56**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | $\det(\mathbf A - \lambda\mathbf I) = \left(\lambda - 4\right) \left(\lambda + 3\right) = 0$ ✓ <br> Correct method ✓ <br> Answer: $-3, 4$ ✓ | 3 | M1 M1 A1 | Final answer $-3, 4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | Solve $(\mathbf A - -4\mathbf I)\mathbf v = \mathbf 0$ ✓ <br> Correct method ✓ <br> Answer: $\begin{pmatrix}0 \\ -1\end{pmatrix}$ ✓ | 3 | M1 M1 A1 | Final answer $\begin{pmatrix}0 \\ -1\end{pmatrix}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $\mathbf A = \mathbf P\mathbf D\mathbf P^{-1}$ with $\mathbf D = \mathrm{diag}(-1, 5)$ ✓ <br> $\mathbf A^{6} = \mathbf P\mathbf D^{6}\mathbf P^{-1} = \left(\begin{matrix}15625 & 0\\-15624 & 1\end{matrix}\right)$ ✓ <br> Correct method ✓ <br> Answer: $1$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | $\mathbf A = \mathbf P\mathbf D\mathbf P^{-1}$ with $\mathbf D = \mathrm{diag}(2, 0)$ ✓ <br> $\mathbf A^{7} = \mathbf P\mathbf D^{7}\mathbf P^{-1} = \left(\begin{matrix}128 & 0\\256 & 0\end{matrix}\right)$ ✓ <br> Correct method ✓ <br> Answer: $0$ ✓ | 4 | M1 M1 M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | $\lambda^2 - (\text{tr}\,\mathbf A)\lambda + \det\mathbf A$, with tr $= 8$ and det $= 15$ ✓ <br> Answer: $\lambda^{2} - 8 \lambda + 15$ ✓ | 2 | M1 A1 | Final answer $\lambda^{2} - 8 \lambda + 15$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | Answer: $-4$ ✓ | 1 | B1 | Final answer $-4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Solve $(\mathbf A - 3\mathbf I)\mathbf v = \mathbf 0$ ✓ <br> Correct method ✓ <br> Answer: $\begin{pmatrix}-1 \\ 0\end{pmatrix}$ ✓ | 3 | M1 M1 A1 | Final answer $\begin{pmatrix}-1 \\ 0\end{pmatrix}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | $\lambda^2 - (\text{tr}\,\mathbf A)\lambda + \det\mathbf A$, with tr $= 5$ and det $= 6$ ✓ <br> Answer: $\lambda^{2} - 5 \lambda + 6$ ✓ | 2 | M1 A1 | Final answer $\lambda^{2} - 5 \lambda + 6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | Solve $(\mathbf A - 5\mathbf I)\mathbf v = \mathbf 0$ ✓ <br> Correct method ✓ <br> Answer: $\begin{pmatrix}1 \\ -1\end{pmatrix}$ ✓ | 3 | M1 M1 A1 | Final answer $\begin{pmatrix}1 \\ -1\end{pmatrix}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | $\det(\mathbf A - \lambda\mathbf I) = \left(\lambda - 5\right) \left(\lambda - 3\right) = 0$ ✓ <br> Correct method ✓ <br> Answer: $3, 5$ ✓ | 3 | M1 M1 A1 | Final answer $3, 5$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | Answer: $0$ ✓ | 1 | B1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (e) | Answer: $-4$ ✓ | 1 | B1 | Final answer $-4$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | Answer: $8$ ✓ | 1 | B1 | Final answer $8$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Solve $(\mathbf A - -4\mathbf I)\mathbf v = \mathbf 0$ ✓ <br> Correct method ✓ <br> Answer: $\begin{pmatrix}0 \\ 1\end{pmatrix}$ ✓ | 3 | M1 M1 A1 | Final answer $\begin{pmatrix}0 \\ 1\end{pmatrix}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | $\det(\mathbf A - \lambda\mathbf I) = \left(\lambda - 3\right) \left(\lambda + 1\right) = 0$ ✓ <br> Correct method ✓ <br> Answer: $-1, 3$ ✓ | 3 | M1 M1 A1 | Final answer $-1, 3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | $\mathbf A = \mathbf P\mathbf D\mathbf P^{-1}$ with $\mathbf D = \mathrm{diag}(-4, -2)$ ✓ <br> $\mathbf A^{5} = \mathbf P\mathbf D^{5}\mathbf P^{-1} = \left(\begin{matrix}960 & 992\\-1984 & -2016\end{matrix}\right)$ ✓ <br> Correct method ✓ <br> Answer: $992$ ✓ | 4 | M1 M1 M1 A1 | Final answer $992$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | Solve $(\mathbf A - 3\mathbf I)\mathbf v = \mathbf 0$ ✓ <br> Correct method ✓ <br> Answer: $\begin{pmatrix}-1 \\ 2\end{pmatrix}$ ✓ | 3 | M1 M1 A1 | Final answer $\begin{pmatrix}-1 \\ 2\end{pmatrix}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $\det(\mathbf A - \lambda\mathbf I) = \left(\lambda - 2\right) \left(\lambda + 4\right) = 0$ ✓ <br> Correct method ✓ <br> Answer: $-4, 2$ ✓ | 3 | M1 M1 A1 | Final answer $-4, 2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $\mathbf A = \mathbf P\mathbf D\mathbf P^{-1}$ with $\mathbf D = \mathrm{diag}(-3, -1)$ ✓ <br> $\mathbf A^{8} = \mathbf P\mathbf D^{8}\mathbf P^{-1} = \left(\begin{matrix}-6559 & -13120\\6560 & 13121\end{matrix}\right)$ ✓ <br> Correct method ✓ <br> Answer: $6560$ ✓ | 4 | M1 M1 M1 A1 | Final answer $6560$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | $A^n = PD^nP^{-1}$ because the inner $P^{-1}P$ cancel ✓ <br> $D^n$ just raises each diagonal entry to the power $n$ ✓ <br> Write $\mathbf x$ in the eigenvector basis ✓ <br> The component with the largest $\lvert\lambda\rvert$ dominates ✓ <br> So $A^n\mathbf x$ grows like $5^n$ in the direction $(1, 1)$ ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
