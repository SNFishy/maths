---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 21
page: "source"
tags: ["oc/ch21", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> **Source** [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Source Notes|◀ 20]] [[22 Source Notes|22 ▶]]

# 21 · Probability

> [!lede]
> The full notes for chapter 21, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 21 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), Core Statistics and Wasserman's All of Statistics, with worked examples and exam links.
>
> **Read alongside:** Hogg, McKean and Craig, *Introduction to Mathematical Statistics*, chapter 1 (1.1–1.4); Wasserman, *All of Statistics*, chapter 1.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 21})
```

## Contents
[[#21.1 Events|21.1]] · [[#21.2 Independence|21.2]] · [[#21.3 Conditional probability|21.3]] · [[#21.4 Venn diagrams and two-way tables|21.4]] · [[#21.5 Bayes' theorem|21.5]]

## 21.1 Events

> [!sec]- Read 21.1
> The **sample space** is the set of all outcomes; an **event** is a subset. $P(A') = 1 - P(A)$. The **addition rule**: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Events are **mutually exclusive** if they can't both happen: $P(A \cap B) = 0$.
>
> For equally likely outcomes, $P(A) = \frac{\text{outcomes in } A}{\text{total outcomes}}$, so counting is the main skill: list a sample space grid for two dice, or use $\binom nr$ for selections.
>
> > [!example] Two dice
> > $P(\text{total } 8) = \frac{5}{36}$ (from $(2,6), (3,5), (4,4), (5,3), (6,2)$). $P(\text{at least one six}) = 1 - P(\text{no six}) = 1 - \frac{25}{36} = \frac{11}{36}$. "At least one" questions are almost always easiest through the complement.


## 21.2 Independence

> [!sec]- Read 21.2
> $A$ and $B$ are **independent** if $P(A \cap B) = P(A)P(B)$: one happening doesn't change the probability of the other.
>
> Independence is a property you **check**, not assume from the look of the events. Mutually exclusive events with non-zero probabilities are never independent: if $A$ happens, $B$ cannot.
>
> > [!example] Checking independence
> > $P(A) = 0.4$, $P(B) = 0.5$, $P(A \cup B) = 0.7$. Then $P(A \cap B) = 0.4 + 0.5 - 0.7 = 0.2 = 0.4 \times 0.5$, so $A$ and $B$ are independent.


## 21.3 Conditional probability

> [!sec]- Read 21.3
> $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, the probability of $A$ given that $B$ has happened. Independence is equivalent to $P(A \mid B) = P(A)$. Tree diagrams multiply along branches (conditional probabilities on the second level) and add across end results.
>
> > [!example] Two cards without replacement
> > $P(\text{both red}) = \frac{26}{52}\times\frac{25}{51} = \frac{25}{102}$.
>
> > [!example] At least one success over repeated trials
> > A component fails on a given day with probability $0.02$, independently. The probability of no failure in $30$ days is $0.98^{30} = 0.545$, so at least one failure has probability $0.455$.
>
> > [!example] Conditional from a tree
> > Bag 1 has 3 red, 2 blue; bag 2 has 1 red, 4 blue. A fair coin chooses the bag and one ball is drawn. $P(\text{red}) = \frac12\cdot\frac35 + \frac12\cdot\frac15 = \frac25$. $P(\text{bag 1} \mid \text{red}) = \frac{3/10}{2/5} = \frac34$.


## 21.4 Venn diagrams and two-way tables

> [!sec]- Read 21.4
> Fill Venn diagrams from the intersection outwards. In a two-way table, conditional probabilities use the row or column total as denominator.
>
> > [!example] Three-set Venn diagram
> > Of 100 students, 40 study French, 35 Spanish, 30 German; 12 French and Spanish, 10 French and German, 8 Spanish and German, 3 all three. Working from the centre: F∩S only $= 9$, F∩G only $= 7$, S∩G only $= 5$; F only $= 40 - 9 - 7 - 3 = 21$, S only $= 18$, G only $= 15$. Total in at least one $= 78$, so $22$ study none. $P(\text{French} \mid \text{exactly one}) = \frac{21}{54} = \frac79$.


## 21.5 Bayes' theorem

> [!sec]- Read 21.5
> $P(A \mid B) = \frac{P(B \mid A)P(A)}{P(B)}$, with $P(B) = P(B \mid A)P(A) + P(B \mid A')P(A')$. This reverses a conditional, e.g. the chance of disease given a positive test.
>
> > [!example] A rare disease
> > $P(D) = 0.01$, test sensitivity 0.95, false positive rate 0.05. $P(D \mid +) = \frac{0.0095}{0.0095 + 0.0495} \approx 0.16$.
>
> **Why the answer to the disease example is so low**: of 10 000 people, 100 have the disease and 95 test positive; of the 9 900 without, 495 test positive. Only 95 of the 590 positives are ill. Writing the numbers out like this ("natural frequencies") is the most reliable way to set up Bayes.
>
> > [!example] Three machines
> > Machines $A$, $B$, $C$ make 50%, 30%, 20% of items, with defect rates 1%, 2%, 5%. $P(\text{defective}) = 0.005 + 0.006 + 0.010 = 0.021$. $P(C \mid \text{defective}) = \frac{0.010}{0.021} = 0.476$.

## Key Terms

[[21 Definitions#Sample space|sample space]], [[21 Definitions#Event|event]], [[21 Definitions#Mutually exclusive|mutually exclusive]], [[21 Definitions#Independent events|independent events]], [[21 Definitions#Conditional probability|conditional probability]], [[21 Definitions#Bayes' theorem|bayes' theorem]]

## Summary

Combine probabilities with the addition and multiplication rules, using Venn diagrams, tree diagrams and conditional probability.

---
Worked problems are in [[21 Practice Questions]] and the chapter paper is [[21 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 21})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 21, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
