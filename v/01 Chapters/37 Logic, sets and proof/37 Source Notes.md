---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 37
page: "source"
tags: ["oc/ch37", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> **Source** [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Source Notes|◀ 36]] [[38 Source Notes|38 ▶]]

# 37 · Logic, sets and proof

> [!lede]
> The full notes for chapter 37, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 37 · Source Notes
> Written for this site from the Open University M103 text, the Siklos advanced problems collection and standard first-year analysis courses, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 37})
```

## Contents
[[#37.1 Propositions and connectives|37.1]] · [[#37.2 Quantifiers|37.2]] · [[#37.3 Sets|37.3]] · [[#37.4 Functions|37.4]] · [[#37.5 Relations|37.5]] · [[#37.6 Proof techniques|37.6]]

## 37.1 Propositions and connectives

> [!sec]- Read 37.1
> A **proposition** is a statement that is true or false. Connectives: $\neg P$, $P \wedge Q$, $P \vee Q$, $P \Rightarrow Q$ (false only when $P$ true and $Q$ false), $P \Leftrightarrow Q$. The **contrapositive** of $P \Rightarrow Q$ is $\neg Q \Rightarrow \neg P$ and is equivalent to it; the **converse** $Q \Rightarrow P$ is not. De Morgan: $\neg(P \wedge Q) \equiv \neg P \vee \neg Q$.


## 37.2 Quantifiers

> [!sec]- Read 37.2
> $\forall x\,P(x)$: for all $x$; $\exists x\,P(x)$: there exists $x$. Negation swaps them: $\neg\forall x\,P(x) \equiv \exists x\,\neg P(x)$. Order matters: $\forall x\,\exists y\,(y > x)$ is true in $\mathbb R$, but $\exists y\,\forall x\,(y > x)$ is false.


## 37.3 Sets

> [!sec]- Read 37.3
> $A \cup B$, $A \cap B$, $A \setminus B$, complement $A^c$, subset $A \subseteq B$, power set $\mathcal P(A)$ with $2^{|A|}$ elements, Cartesian product $A \times B$. To prove $A = B$ show $A \subseteq B$ and $B \subseteq A$.


## 37.4 Functions

> [!sec]- Read 37.4
> $f: A \to B$ is **injective** if $f(a) = f(a') \Rightarrow a = a'$, **surjective** if every $b \in B$ is $f(a)$ for some $a$, and **bijective** if both; bijections have inverses. Sets have the same **cardinality** if there is a bijection between them; $\mathbb N$, $\mathbb Z$, $\mathbb Q$ are **countable** but $\mathbb R$ is **uncountable** (Cantor's diagonal argument).


## 37.5 Relations

> [!sec]- Read 37.5
> A relation $\sim$ on $A$ is an **equivalence relation** if reflexive ($a \sim a$), symmetric ($a \sim b \Rightarrow b \sim a$) and transitive. Its **equivalence classes** partition $A$. Example: $a \equiv b \pmod n$ has $n$ classes.


## 37.6 Proof techniques

> [!sec]- Read 37.6
> Direct proof, contrapositive, contradiction, induction (including strong induction), and counterexample to disprove a "for all" statement.
>
> > [!example] If $n^2$ is even then $n$ is even
> > Contrapositive: if $n = 2k + 1$ then $n^2 = 2(2k^2 + 2k) + 1$ is odd.

## Key Terms

[[37 Definitions#Proposition|proposition]], [[37 Definitions#Contrapositive|contrapositive]], [[37 Definitions#Converse|converse]], [[37 Definitions#Injective|injective]], [[37 Definitions#Surjective|surjective]], [[37 Definitions#Bijective|bijective]], [[37 Definitions#Countable|countable]], [[37 Definitions#Equivalence relation|equivalence relation]], [[37 Definitions#Power set|power set]]

## Summary

The language of university maths: propositions, quantifiers, sets, functions and relations, and how to write proofs with them.

---
Worked problems are in [[37 Practice Questions]] and the chapter paper is [[37 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 37})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
