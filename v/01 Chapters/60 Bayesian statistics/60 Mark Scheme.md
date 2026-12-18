---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 60
page: "markscheme"
paper: "CH60"
type: "markscheme"
tags: ["oc/markscheme"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 60"]]})
```

> [!tabs]
> [[60 Source Notes|Source]] [[60 Simple Notes|Simple]] [[60 Derivations|Proofs]] [[60 Flashcards|Flashcards]] [[60 Practice Questions|Questions]] [[60 Exam Paper|Paper]] **Mark scheme** [[60 Definitions|Defs]] [[60 Equations|Eqns]] [[59 Exam Paper|◀ 59]] [[61 Exam Paper|61 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/60 Bayesian statistics/60 Exam Paper.md", "Paper", "📄"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH60", "where": "ms", "marks": 61})
```

> [!ms] CH60 Mark Scheme · Chapter 60: Bayesian statistics
> Maximum mark **61**. **M** = method mark (a correct method applied to the right numbers), **A** = accuracy mark (depends on the M mark before it), **B** = independent mark.
> **ft / ecf** = follow through an earlier error · **cao** = correct answer only · **isw** = ignore subsequent working · **oe** = or equivalent · **awrt** = anything which rounds to.
> A correct final answer with no wrong working implies the method marks. Equivalent forms (other exact forms, decimals to 3 s.f. where not asked for exact) are accepted.

### Question 1
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 1 (a) | Posterior $\mathrm{Beta}(9, 14)$ ✓ <br> Correct method ✓ <br> Answer: $\frac{9}{23}$ ✓ | 3 | M1 M1 A1 | Final answer $\frac{9}{23}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (b) | $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel) ✓ <br> $= \frac{(\frac{3}{4})^{7}(\frac{1}{4})^{0}}{(\frac{2}{3})^{7}(\frac{1}{3})^{0}}$ ✓ <br> Answer: $2.28$ ✓ | 3 | M1 M1 A1 | Final answer $2.28$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (c) | Posterior precision $= \frac{1}{16} + \frac{10}{4} = \frac{41}{16}$ ✓ <br> Answer: $\frac{16}{41}$ ✓ | 2 | M1 A1 | Final answer $\frac{16}{41}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 1 (d) | Posterior $\mathrm{Gamma}(4 + 4, 1 + 6) = \mathrm{Gamma}(8, 7)$ ✓ <br> Correct method ✓ <br> Answer: $\frac{8}{7}$ ✓ | 3 | M1 M1 A1 | Final answer $\frac{8}{7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 2
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 2 (a) | Conjugacy: add successes to $\alpha$, failures to $\beta$ ✓ <br> Answer: $(27, 9)$ ✓ | 2 | M1 A1 | Final answer $(27, 9)$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (b) | Posterior precision $= \frac{1}{9} + \frac{1}{25} = \frac{34}{225}$ ✓ <br> Posterior mean = precision-weighted average of prior mean and $\bar x$ ✓ <br> Answer: $6$ ✓ | 3 | M1 M1 A1 | Final answer $6$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (c) | $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel) ✓ <br> $= \frac{(\frac{3}{4})^{2}(\frac{1}{4})^{5}}{(\frac{1}{3})^{2}(\frac{2}{3})^{5}}$ ✓ <br> Answer: $0.0375$ ✓ | 3 | M1 M1 A1 | Final answer $0.0375$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 2 (d) | Posterior $\mathrm{Gamma}(6 + 4, 1 + 6) = \mathrm{Gamma}(10, 7)$ ✓ <br> Correct method ✓ <br> Answer: $\frac{10}{7}$ ✓ | 3 | M1 M1 A1 | Final answer $\frac{10}{7}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 3
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 3 (a) | Posterior $\mathrm{Gamma}(6 + 11, 3 + 6) = \mathrm{Gamma}(17, 9)$ ✓ <br> Correct method ✓ <br> Answer: $\frac{17}{9}$ ✓ | 3 | M1 M1 A1 | Final answer $\frac{17}{9}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (b) | $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel) ✓ <br> $= \frac{(\frac{1}{2})^{7}(\frac{1}{2})^{0}}{(\frac{1}{4})^{7}(\frac{3}{4})^{0}}$ ✓ <br> Answer: $128$ ✓ | 3 | M1 M1 A1 | Final answer $128$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (c) | Posterior precision $= \frac{1}{9} + \frac{1}{4} = \frac{13}{36}$ ✓ <br> Posterior mean = precision-weighted average of prior mean and $\bar x$ ✓ <br> Answer: $- \frac{54}{13}$ ✓ | 3 | M1 M1 A1 | Final answer $- \frac{54}{13}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 3 (d) | $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel) ✓ <br> $= \frac{(\frac{1}{4})^{6}(\frac{3}{4})^{6}}{(\frac{1}{2})^{6}(\frac{1}{2})^{6}}$ ✓ <br> Answer: $0.178$ ✓ | 3 | M1 M1 A1 | Final answer $0.178$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 4
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 4 (a) | $P(+) = P(+\mid D)P(D) + P(+\mid D^c)P(D^c)$ ✓ <br> $P(D\mid +) = \frac{P(+\mid D)P(D)}{P(+)}$ ✓ <br> Answer: $0.490$ ✓ | 3 | M1 M1 A1 | Final answer $0.490$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (b) | Posterior $\mathrm{Beta}(14, 6)$ ✓ <br> Correct method ✓ <br> Answer: $\frac{13}{18}$ ✓ | 3 | M1 M1 A1 | Final answer $\frac{13}{18}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (c) | $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel) ✓ <br> $= \frac{(\frac{1}{3})^{1}(\frac{2}{3})^{7}}{(\frac{1}{4})^{1}(\frac{3}{4})^{7}}$ ✓ <br> Answer: $0.585$ ✓ | 3 | M1 M1 A1 | Final answer $0.585$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 4 (d) | Posterior precision $= \frac{1}{16} + \frac{1}{4} = \frac{5}{16}$ ✓ <br> Answer: $\frac{16}{5}$ ✓ | 2 | M1 A1 | Final answer $\frac{16}{5}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 5
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 5 (a) | $P(+) = P(+\mid D)P(D) + P(+\mid D^c)P(D^c)$ ✓ <br> $P(D\mid +) = \frac{P(+\mid D)P(D)}{P(+)}$ ✓ <br> Answer: $0.510$ ✓ | 3 | M1 M1 A1 | Final answer $0.510$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (b) | $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel) ✓ <br> $= \frac{(\frac{3}{4})^{7}(\frac{1}{4})^{3}}{(\frac{1}{2})^{7}(\frac{1}{2})^{3}}$ ✓ <br> Answer: $2.14$ ✓ | 3 | M1 M1 A1 | Final answer $2.14$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (c) | Posterior precision $= \frac{1}{9} + \frac{4}{16} = \frac{13}{36}$ ✓ <br> Posterior mean = precision-weighted average of prior mean and $\bar x$ ✓ <br> Answer: $\frac{50}{13}$ ✓ | 3 | M1 M1 A1 | Final answer $\frac{50}{13}$. Correct answer from correct working implies earlier M marks. ecf for later parts. |
| 5 (d) | $B_{10} = \frac{L(p_1)}{L(p_0)}$ (binomial coefficients cancel) ✓ <br> $= \frac{(\frac{2}{3})^{8}(\frac{1}{3})^{1}}{(\frac{1}{4})^{8}(\frac{3}{4})^{1}}$ ✓ <br> Answer: $1140$ ✓ | 3 | M1 M1 A1 | Final answer $1140$. Correct answer from correct working implies earlier M marks. ecf for later parts. |

### Question 6
| Question | Answer | Marks | AO | Guidance |
|---|---|---|---|---|
| 6 (a) | Prior mean $\tfrac12$, sample proportion $0.7$ ✓ <br> Posterior mean $0.643$ lies between them ✓ <br> It is a weighted average, with weights the prior "pseudo-trials" ($4$) and the real trials ($10$) ✓ <br> As $n$ grows, the data dominate and the posterior mean tends to the sample proportion ✓ | 4 | B1 B1 B1 B1 | Award one mark for each point made, in any order and in any wording that means the same. Do not give marks for an answer copied from the question. |

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
