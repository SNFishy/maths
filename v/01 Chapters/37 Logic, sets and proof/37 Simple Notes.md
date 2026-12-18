---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 37
page: "simple"
tags: ["oc/ch37", "oc/simple"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] **Simple** [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Simple Notes|◀ 36]] [[38 Simple Notes|38 ▶]]

# 37 · Logic, sets and proof (simple)

> [!lede]
> Chapter 37 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 37})
```

> [!oneline] In one sentence
> Read statements precisely: know what implication, quantifiers and their negations mean, and prove set equalities by double inclusion.

## What this chapter is about
University maths is written in the language of logic and sets. This chapter makes that language precise, so you can read definitions exactly and write proofs that a reader accepts as correct.

## The ideas in plain words
### 37.1 Propositions and connectives
A proposition is true or false. Connectives build bigger ones: "and" ($\land$), "or" ($\lor$), "not" ($\lnot$), "implies" ($\Rightarrow$). $P \Rightarrow Q$ is false only when $P$ is true and $Q$ is false. Its **contrapositive** $\lnot Q \Rightarrow \lnot P$ is equivalent to it; its **converse** $Q \Rightarrow P$ is not.

### 37.2 Quantifiers
$\forall$ means "for all" and $\exists$ means "there exists". Order matters: "$\forall x\,\exists y$" lets $y$ depend on $x$; "$\exists y\,\forall x$" needs one $y$ that works for every $x$. To negate, swap $\forall$ and $\exists$ and negate the inside.

### 37.3 Sets
A set is a collection of objects. Know union, intersection, complement, difference, subset, power set and Cartesian product. To prove $A = B$, show $A \subseteq B$ and $B \subseteq A$.

### 37.4 Functions
A function $f: A \to B$ gives each element of $A$ exactly one image in $B$. **Injective**: different inputs give different outputs. **Surjective**: every element of $B$ is hit. **Bijective**: both, so an inverse exists.

### 37.5 Relations
An **equivalence relation** is reflexive, symmetric and transitive; it splits a set into disjoint equivalence classes (e.g. integers mod $3$ split into three classes).

### 37.6 Proof techniques
Direct proof, contrapositive, contradiction, induction and counter-example. Choose by the shape of the statement, and write the definitions in symbols before you start.

## Worked example
> [!example] Negate "every continuous function is bounded"
> "There exists a continuous function that is not bounded." (True: $f(x) = x$ on $\mathbb R$.)

> [!example] Show $f: \mathbb R \to \mathbb R$, $f(x) = 3x + 2$ is a bijection
> Injective: $3a + 2 = 3b + 2 \Rightarrow a = b$. Surjective: for any $y$, $x = \frac{y - 2}{3}$ gives $f(x) = y$.

## How exams test it
- Write a statement with quantifiers, then its negation.
- Prove a set identity by double inclusion.
- Prove a function is injective/surjective, or that a relation is an equivalence relation.

## Quick summary

### Logic (37.1–37.2)
- [[37 Definitions#Contrapositive|Contrapositive]] is equivalent; converse isn't.
- Negating swaps $\forall$ and $\exists$.

### Sets and functions (37.3–37.4)
- [[37 Definitions#Injective|Injective]], [[37 Definitions#Surjective|surjective]], bijective.
- $\mathbb Q$ countable, $\mathbb R$ not.

### Relations and proof (37.5–37.6)
- [[37 Definitions#Equivalence relation|Equivalence relations]] partition sets.

### Common mistakes
- Proving the converse instead of the statement.
- Swapping quantifier order.

### Links to related chapters
- [[01 Simple Notes|01 · Proof]]: A-level proof methods.
- [[38 Simple Notes|38 · Sequences and limits]]: quantifiers in action.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 37})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
