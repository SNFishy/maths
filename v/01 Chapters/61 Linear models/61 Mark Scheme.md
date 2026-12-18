---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 61
page: "markscheme"
paper: "CH61"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 61"]]})
```

> [!tabs]
> [[61 Source Notes|Source]] [[61 Simple Notes|Simple]] [[61 Derivations|Proofs]] [[61 Flashcards|Flashcards]] [[61 Practice Questions|Questions]] [[61 Exam Paper|Paper]] **Mark scheme** [[61 Definitions|Defs]] [[61 Equations|Eqns]] [[60 Exam Paper|◀ 60]] [[62 Exam Paper|62 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/61 Linear models/61 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH61", "where": "ms", "marks": 55})
```

> [!ms] CH61 Mark Scheme · Chapter 61: Linear models
> Maximum mark **55**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$ ✓ <br> Answer: $0.0617$ ✓ | 2 | M1 A1 | Final answer $0.0617$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | $S_{xx} = 161.5$, $S_{xy} = 211$ ✓ <br> $\hat\beta_1 = S_{xy}/S_{xx} = 1.31$ ✓ <br> $\hat\beta_0 = \bar y - \hat\beta_1\bar x = -4.19$ ✓ <br> Answer: $1.31$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1.31$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | $\mathrm{SE}(\hat\beta_1) = s/\sqrt{S_{xx}} = 0.0601$ ✓ <br> Answer: $0.0601$ ✓ | 2 | M1 A1 | Final answer $0.0601$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Residual $= y - \hat y$ ✓ <br> Answer: $0$ ✓ | 2 | M1 A1 | Final answer $0$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | $R^2 = 1 - \mathrm{SSE}/\mathrm{SST}$ ✓ <br> Answer: $0.202$ ✓ | 2 | M1 A1 | Final answer $0.202$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | $X^TX = \left(\begin{matrix}3 & 0\\0 & 26\end{matrix}\right)$, $X^T\mathbf y = \left(\begin{matrix}4\\-4\end{matrix}\right)$ ✓ <br> Correct method ✓ <br> Correct method ✓ <br> Answer: $(\frac{4}{3}, - \frac{2}{13})$ ✓ | 4 | M1 M1 M1 A1 | Final answer $(\frac{4}{3}, - \frac{2}{13})$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | $S_{xx} = 94$, $S_{xy} = -80$ ✓ <br> $\hat\beta_1 = S_{xy}/S_{xx} = -0.851$ ✓ <br> $\hat\beta_0 = \bar y - \hat\beta_1\bar x = 8.00$ ✓ <br> Answer: $8.00$ ✓ | 4 | M1 M1 M1 A1 | Final answer $8.00$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Residual $= y - \hat y$ ✓ <br> Answer: $3$ ✓ | 2 | M1 A1 | Final answer $3$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | $s^2 = \mathrm{RSS}/(n - p)$ ✓ <br> Answer: $10.7$ ✓ | 2 | M1 A1 | Final answer $10.7$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | $\mathrm{SE}(\hat\beta_1) = s/\sqrt{S_{xx}} = 0.211$ ✓ <br> Answer: $0.211$ ✓ | 2 | M1 A1 | Final answer $0.211$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | $S_{xx} = 74$, $S_{xy} = -108$ ✓ <br> $\hat\beta_1 = S_{xy}/S_{xx} = -1.46$ ✓ <br> $\hat\beta_0 = \bar y - \hat\beta_1\bar x = 5.68$ ✓ <br> Answer: $-1.46$ ✓ | 4 | M1 M1 M1 A1 | Final answer $-1.46$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | $s^2 = \mathrm{RSS}/(n - p)$ ✓ <br> Answer: $4.39$ ✓ | 2 | M1 A1 | Final answer $4.39$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | $S_{xx} = 71.43$, $S_{xy} = 95.71$ ✓ <br> $\hat\beta_1 = S_{xy}/S_{xx} = 1.34$ ✓ <br> $\hat\beta_0 = \bar y - \hat\beta_1\bar x = 9.18$ ✓ <br> Answer: $1.34$ ✓ | 4 | M1 M1 M1 A1 | Final answer $1.34$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | Residual $= y - \hat y$ ✓ <br> Answer: $2$ ✓ | 2 | M1 A1 | Final answer $2$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | $\mathrm{SE}(\hat\beta_1) = s/\sqrt{S_{xx}} = 0.277$ ✓ <br> Answer: $0.277$ ✓ | 2 | M1 A1 | Final answer $0.277$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | $s^2 = \mathrm{RSS}/(n - p)$ ✓ <br> Answer: $7.38$ ✓ | 2 | M1 A1 | Final answer $7.38$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $\hat y = 16$ ✓ <br> Answer: $16$ ✓ | 2 | M1 A1 | Final answer $16$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | $\mathrm{SE}(\hat\beta_1) = s/\sqrt{S_{xx}} = 0.0460$ ✓ <br> Answer: $0.0460$ ✓ | 2 | M1 A1 | Final answer $0.0460$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | $X^TX = \left(\begin{matrix}3 & 3\\3 & 17\end{matrix}\right)$, $X^T\mathbf y = \left(\begin{matrix}-2\\-12\end{matrix}\right)$ ✓ <br> Correct method ✓ <br> Correct method ✓ <br> Answer: $(\frac{1}{21}, - \frac{5}{7})$ ✓ | 4 | M1 M1 M1 A1 | Final answer $(\frac{1}{21}, - \frac{5}{7})$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Each extra hour is associated with $3.2$ more marks on average ✓ <br> $R^2 = 0.45$: 45% of the variation in scores is explained by the model ✓ <br> 55% is due to other factors ✓ <br> Correlation is not causation: confounders such as ability or motivation ✓ <br> An experiment (random allocation) would be needed for a causal claim ✓ | 5 | B1 B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
