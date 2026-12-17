---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "source"
tags: ["oc/ch21", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> **Source** [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Source Notes|◀ 20]] [[22 Source Notes|22 ▶]]

# 21 · Probability

> [!lede]
> The full notes for chapter 21, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 21 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), Core Statistics and Wasserman's All of Statistics, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 21})
```

## Contents
[[#21.1 Events|21.1]] · [[#21.2 Independence|21.2]] · [[#21.3 Conditional probability|21.3]] · [[#21.4 Venn diagrams and two-way tables|21.4]] · [[#21.5 Bayes' theorem|21.5]]

## 21.1 Events

> [!sec]- Read 21.1
> The **sample space** is the set of all outcomes; an **event** is a subset. $P(A') = 1 - P(A)$. The **addition rule**: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Events are **mutually exclusive** if they can't both happen: $P(A \cap B) = 0$.


## 21.2 Independence

> [!sec]- Read 21.2
> $A$ and $B$ are **independent** if $P(A \cap B) = P(A)P(B)$: one happening doesn't change the probability of the other.


## 21.3 Conditional probability

> [!sec]- Read 21.3
> $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, the probability of $A$ given that $B$ has happened. Independence is equivalent to $P(A \mid B) = P(A)$. Tree diagrams multiply along branches (conditional probabilities on the second level) and add across end results.
>
> > [!example] Two cards without replacement
> > $P(\text{both red}) = \frac{26}{52}\times\frac{25}{51} = \frac{25}{102}$.


## 21.4 Venn diagrams and two-way tables

> [!sec]- Read 21.4
> Fill Venn diagrams from the intersection outwards. In a two-way table, conditional probabilities use the row or column total as denominator.


## 21.5 Bayes' theorem

> [!sec]- Read 21.5
> $P(A \mid B) = \frac{P(B \mid A)P(A)}{P(B)}$, with $P(B) = P(B \mid A)P(A) + P(B \mid A')P(A')$. This reverses a conditional, e.g. the chance of disease given a positive test.
>
> > [!example] A rare disease
> > $P(D) = 0.01$, test sensitivity 0.95, false positive rate 0.05. $P(D \mid +) = \frac{0.0095}{0.0095 + 0.0495} \approx 0.16$.

## Key Terms

[[21 Definitions#Sample space|sample space]], [[21 Definitions#Event|event]], [[21 Definitions#Mutually exclusive|mutually exclusive]], [[21 Definitions#Independent events|independent events]], [[21 Definitions#Conditional probability|conditional probability]], [[21 Definitions#Bayes' theorem|bayes' theorem]]

## Summary

Combine probabilities with the addition and multiplication rules, using Venn diagrams, tree diagrams and conditional probability.

---
Worked problems are in [[21 Practice Questions]] and the chapter paper is [[21 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 21})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
