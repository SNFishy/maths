---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "simple"
tags: ["oc/ch21", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] **Simple** [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Simple Notes|◀ 20]] [[22 Simple Notes|22 ▶]]

# 21 · Probability (simple)

> [!lede]
> Chapter 21 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 21})
```

> [!oneline] In one sentence
> Add for "or" (minus the overlap), multiply for "and" (using conditional probabilities), and divide by the given event for "given".

## What this chapter is about
Probability measures how likely things are, from $0$ (impossible) to $1$ (certain). This chapter gives the rules for combining events with "or", "and" and "given", and the tools (Venn diagrams, two-way tables, trees) to organise them.

## The ideas in plain words
### 21.1 Events
$P(A \cup B) = P(A) + P(B) - P(A \cap B)$: add, then take off the overlap you counted twice. If $A$ and $B$ are **mutually exclusive** (cannot both happen) the overlap is $0$. $P(A') = 1 - P(A)$.

### 21.2 Independence
$A$ and $B$ are **independent** if one happening does not change the chance of the other. Then $P(A \cap B) = P(A)P(B)$. Use this formula to **test** independence with numbers. Do not confuse it with mutually exclusive.

### 21.3 Conditional probability
$P(A \mid B)$ means "the probability of $A$ given that $B$ has happened". $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$. Think of it as shrinking the whole space down to just $B$.

### 21.4 Venn diagrams and two-way tables
Fill a Venn diagram from the **middle outwards**. Two-way tables are good for "given" questions because you can read the restricted row or column directly.

### 21.5 Bayes' theorem
Tree diagrams give $P(B \mid A)$ easily; Bayes reverses it to $P(A \mid B)$. In practice: find $P(A \cap B)$ along one branch, divide by the total $P(B)$ from all branches.

## Worked example
> [!example] $P(A) = 0.4$, $P(B) = 0.5$, $P(A \cup B) = 0.7$. Are $A$ and $B$ independent?
> $P(A \cap B) = 0.4 + 0.5 - 0.7 = 0.2 = 0.4 \times 0.5$. Yes, they are independent.

> [!example] A test detects a disease $95\%$ of the time and gives false positives $10\%$ of the time. $2\%$ of people have the disease. If someone tests positive, how likely are they to have it?
> $P(+) = 0.02 \times 0.95 + 0.98 \times 0.1 = 0.019 + 0.098 = 0.117$. $P(D \mid +) = \frac{0.019}{0.117} \approx 0.162$. Only about $16\%$.

## How exams test it
- Venn diagrams with unknowns, solved using independence or given totals.
- Conditional probability from a tree diagram ("given that the second ball was red…").
- Showing two events are or are not independent, with a concluding sentence.

## Quick summary

### Rules (21.1–21.2)
- [[21 Definitions#Mutually exclusive|Mutually exclusive]]: no overlap. [[21 Definitions#Independent events|Independent]]: $P(A\cap B) = P(A)P(B)$.

### Conditional (21.3–21.5)
- [[21 Definitions#Conditional probability|$P(A\mid B)$]] $= \frac{P(A\cap B)}{P(B)}$.
- Trees: multiply along, add across.
- Bayes reverses the condition.

### Common mistakes
- Confusing independent with mutually exclusive.
- Mixing up $P(A\mid B)$ and $P(B\mid A)$.

### Links to related chapters
- [[22 Simple Notes|22 · The binomial distribution and hypothesis testing]]: repeated independent trials.
- [[45 Simple Notes|45 · Probability and random variables]]: axioms and random variables.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 21})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
