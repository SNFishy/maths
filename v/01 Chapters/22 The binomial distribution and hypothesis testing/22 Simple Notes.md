---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 22
page: "simple"
tags: ["oc/ch22", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 22"]]})
```

> [!tabs]
> [[22 Source Notes|Source]] **Simple** [[22 Derivations|Proofs]] [[22 Flashcards|Flashcards]] [[22 Practice Questions|Questions]] [[22 Exam Paper|Paper]] [[22 Definitions|Defs]] [[22 Equations|Eqns]] [[21 Simple Notes|◀ 21]] [[23 Simple Notes|23 ▶]]

# 22 · The binomial distribution and hypothesis testing (simple)

> [!lede]
> Short notes for chapter 22: the key ideas in plain words, then the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 22})
```

> [!oneline] In one sentence
> $B(n, p)$ needs fixed $n$, independence and constant $p$; a test rejects $H_0$ when the p-value is below the significance level.

## The binomial (22.1–22.2)
- [[22 Definitions#Binomial distribution|$B(n, p)$]]: $\binom nr p^r q^{n-r}$, mean $np$.
- $P(X \ge r) = 1 - P(X \le r - 1)$.

## Testing (22.3–22.5)
- [[22 Definitions#Null hypothesis|$H_0$]] has "="; $H_1$ has $<$, $>$ or $\ne$.
- [[22 Definitions#p-value|p-value]] $< \alpha$ ⇒ reject.
- Two tails: halve $\alpha$.
- Conclude in context, without certainty.

## Common mistakes
- $P(X > 5) = 1 - P(X \le 4)$ (should be $\le 5$).
- Writing hypotheses with $\hat p$ or numbers of successes.

## Links to related chapters
- [[23 Simple Notes|23 · The normal distribution]]: continuous tests and approximations.
- [[53 Simple Notes|53 · Statistical inference]]: the general theory.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 22})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 22, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
