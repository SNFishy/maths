---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 37
page: "source"
tags: ["oc/ch37", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> **Source** [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Source Notes|◀ 36]] [[38 Source Notes|38 ▶]]

# 37 · Logic, sets and proof

> [!lede]
> The full notes for chapter 37, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 37 · Source Notes
> Written for this site from the Open University M103 text, the Siklos advanced problems collection and standard first-year analysis courses, with worked examples and exam links.
>
> **Read alongside:** Hammack, *Book of Proof* (3rd ed.), chapters 1 (sets), 2 (logic) and 10 (induction)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 37})
```

## Contents
[[#37.1 Propositions and connectives|37.1]] · [[#37.2 Quantifiers|37.2]] · [[#37.3 Sets|37.3]] · [[#37.4 Functions|37.4]] · [[#37.5 Relations|37.5]] · [[#37.6 Proof techniques|37.6]] · [[#37.7 Writing proofs that read well (after *Book of Proof*)|37.7]]

## 37.1 Propositions and connectives

> [!sec]- Read 37.1
> A **proposition** is a statement that is true or false. Connectives: $\neg P$, $P \wedge Q$, $P \vee Q$, $P \Rightarrow Q$ (false only when $P$ true and $Q$ false), $P \Leftrightarrow Q$. The **contrapositive** of $P \Rightarrow Q$ is $\neg Q \Rightarrow \neg P$ and is equivalent to it; the **converse** $Q \Rightarrow P$ is not. De Morgan: $\neg(P \wedge Q) \equiv \neg P \vee \neg Q$.
>
> A **truth table** settles any question about connectives. The one that surprises people is implication: $P \Rightarrow Q$ is false only when $P$ is true and $Q$ is false. Equivalences worth knowing: $P \Rightarrow Q \equiv \lnot P \lor Q \equiv \lnot Q \Rightarrow \lnot P$; De Morgan, $\lnot(P \land Q) \equiv \lnot P \lor \lnot Q$ and $\lnot(P \lor Q) \equiv \lnot P \land \lnot Q$.
>
> > [!example] Is $(P \Rightarrow Q) \Rightarrow (Q \Rightarrow P)$ a tautology?
> > No: with $P$ false and $Q$ true, $P \Rightarrow Q$ is true but $Q \Rightarrow P$ is false, so the whole statement is false. An implication does not give you its converse.


## 37.2 Quantifiers

> [!sec]- Read 37.2
> $\forall x\,P(x)$: for all $x$; $\exists x\,P(x)$: there exists $x$. Negation swaps them: $\neg\forall x\,P(x) \equiv \exists x\,\neg P(x)$. Order matters: $\forall x\,\exists y\,(y > x)$ is true in $\mathbb R$, but $\exists y\,\forall x\,(y > x)$ is false.
>
> **Negating quantified statements**: swap $\forall$ and $\exists$ and negate the inside. The negation of "$\forall\varepsilon > 0\ \exists N\ \forall n > N: |a_n - L| < \varepsilon$" ($a_n \to L$) is "$\exists\varepsilon > 0\ \forall N\ \exists n > N: |a_n - L| \ge \varepsilon$". **Order matters**: $\forall x\,\exists y: y > x$ is true in $\mathbb R$ (pick $y = x + 1$), while $\exists y\,\forall x: y > x$ (a largest real) is false.


## 37.3 Sets

> [!sec]- Read 37.3
> $A \cup B$, $A \cap B$, $A \setminus B$, complement $A^c$, subset $A \subseteq B$, power set $\mathcal P(A)$ with $2^{|A|}$ elements, Cartesian product $A \times B$. To prove $A = B$ show $A \subseteq B$ and $B \subseteq A$.
>
> Prove set identities by **double inclusion**: show every element of the left is in the right and vice versa.
>
> > [!example] $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$
> > If $x$ is in the left, $x \in A$ and ($x \in B$ or $x \in C$); in the first case $x \in A \cap B$, in the second $x \in A \cap C$; either way $x$ is in the right. Conversely if $x \in A \cap B$ then $x \in A$ and $x \in B \cup C$; similarly for $A \cap C$. ∎
>
> The **power set** $\mathcal P(A)$ has $2^{|A|}$ elements: each element is either in or out of a subset.


## 37.4 Functions

> [!sec]- Read 37.4
> $f: A \to B$ is **injective** if $f(a) = f(a') \Rightarrow a = a'$, **surjective** if every $b \in B$ is $f(a)$ for some $a$, and **bijective** if both; bijections have inverses. Sets have the same **cardinality** if there is a bijection between them; $\mathbb N$, $\mathbb Z$, $\mathbb Q$ are **countable** but $\mathbb R$ is **uncountable** (Cantor's diagonal argument).
>
> $f: A \to B$ is **injective** if $f(a_1) = f(a_2) \Rightarrow a_1 = a_2$, **surjective** if every $b \in B$ is hit, **bijective** if both (and then it has an inverse). A composition of injections is injective, of surjections surjective.
>
> > [!example] $f: \mathbb R \to \mathbb R$, $f(x) = x^3 + x$ is a bijection
> > Injective: $f$ is strictly increasing since $f'(x) = 3x^2 + 1 > 0$. Surjective: $f$ is continuous with $f(x) \to \pm\infty$ as $x \to \pm\infty$, so by the intermediate value theorem every real value is taken. ∎
>
> Cardinality: sets are the same size if there is a bijection between them. $\mathbb N$, $\mathbb Z$ and $\mathbb Q$ are **countable**; $\mathbb R$ is not (Cantor's diagonal argument).


## 37.5 Relations

> [!sec]- Read 37.5
> A relation $\sim$ on $A$ is an **equivalence relation** if reflexive ($a \sim a$), symmetric ($a \sim b \Rightarrow b \sim a$) and transitive. Its **equivalence classes** partition $A$. Example: $a \equiv b \pmod n$ has $n$ classes.
>
> An **equivalence relation** is reflexive, symmetric and transitive, and it splits the set into disjoint **equivalence classes**. Congruence mod $n$ is the model example: the classes are the $n$ residue classes.
>
> > [!example] $a \sim b$ iff $a - b \in \mathbb Q$ on $\mathbb R$
> > Reflexive ($0 \in \mathbb Q$), symmetric (negatives of rationals are rational), transitive (sums of rationals are rational). The class of $\sqrt2$ is $\{\sqrt2 + q : q \in \mathbb Q\}$.
>
> A **partial order** (reflexive, antisymmetric, transitive) such as "divides" on $\mathbb N$ need not compare every pair: $2$ and $3$ are incomparable.


## 37.6 Proof techniques

> [!sec]- Read 37.6
> Direct proof, contrapositive, contradiction, induction (including strong induction), and counterexample to disprove a "for all" statement.
>
> > [!example] If $n^2$ is even then $n$ is even
> > Contrapositive: if $n = 2k + 1$ then $n^2 = 2(2k^2 + 2k) + 1$ is odd.
>
> > [!example] Strong induction: every integer $n \ge 2$ is a product of primes
> > Suppose every $m$ with $2 \le m < n$ is a product of primes. If $n$ is prime, done. Otherwise $n = ab$ with $2 \le a, b < n$, and both are products of primes by hypothesis, so $n$ is too. ∎
>
> > [!example] Pigeonhole principle
> > Among any $5$ points in a unit square, two are within $\frac{\sqrt2}{2}$ of each other: split the square into four $\frac12 \times \frac12$ squares; two points share one, and the diagonal of a small square is $\frac{\sqrt2}2$.


## 37.7 Writing proofs that read well (after *Book of Proof*)

> [!sec]- Read 37.7
> *Book of Proof* is as much about **writing** as about logic. Its main rules, in short:
>
> - Start each proof by saying what you assume and what you will show. "Suppose $n$ is odd. We show $n^2$ is odd."
> - Introduce every letter before you use it: "Let $k \in \mathbb{Z}$ with $n = 2k + 1$."
> - Write in sentences. Symbols like $\Rightarrow$ and $\therefore$ are not a substitute for "so" and "therefore".
> - For set equality $A = B$, prove **two** inclusions: $A \subseteq B$ and $B \subseteq A$.
> - For induction, state the statement $P(n)$ clearly, then the base case, then the inductive step, and say where you used the hypothesis.
>
> > [!example] Induction: $1 + 3 + 5 + \dots + (2n - 1) = n^2$
> > Let $P(n)$ be the statement. $P(1)$: $1 = 1^2$. ✓
> > Assume $P(k)$, that is $1 + 3 + \dots + (2k - 1) = k^2$. Adding the next odd number, $1 + 3 + \dots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k + 1)^2$, which is $P(k + 1)$.
> > By induction, $P(n)$ holds for every $n \ge 1$. ∎
>
> > [!example] Set equality by two inclusions: $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$
> > If $x$ is in the left side then $x \in A$ and $x$ is in $B$ or $C$; in the first case $x \in A \cap B$, in the second $x \in A \cap C$. So the left side is inside the right side.
> > If $x$ is in the right side then $x \in A$ in both cases, and $x \in B$ or $x \in C$, so $x \in B \cup C$. So the right side is inside the left side. ∎

## Key Terms

[[37 Definitions#Proposition|proposition]], [[37 Definitions#Contrapositive|contrapositive]], [[37 Definitions#Converse|converse]], [[37 Definitions#Injective|injective]], [[37 Definitions#Surjective|surjective]], [[37 Definitions#Bijective|bijective]], [[37 Definitions#Countable|countable]], [[37 Definitions#Equivalence relation|equivalence relation]], [[37 Definitions#Power set|power set]]

## Summary

The language of university maths: propositions, quantifiers, sets, functions and relations, and how to write proofs with them.

---
Worked problems are in [[37 Practice Questions]] and the chapter paper is [[37 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 37})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
