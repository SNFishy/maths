---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 37
page: "flashcards"
tags: ["oc/ch37", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] **Flashcards** [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Flashcards|◀ 36]] [[38 Flashcards|38 ▶]]

# 37 · Flashcards

> [!lede]
> 48 flashcards for chapter 37. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch37/definitions
Define: Proposition::A statement that is either true or false.
Define: Contrapositive::The statement $\neg Q \Rightarrow \neg P$, logically equivalent to $P \Rightarrow Q$.
Define: Converse::The statement $Q \Rightarrow P$, not equivalent to $P \Rightarrow Q$.
Define: Injective::A function with $f(a) = f(a') \Rightarrow a = a'$.
Define: Surjective::A function $f: A \to B$ whose image is all of $B$.
Define: Bijective::Both injective and surjective.
Define: Countable::A set that is finite or in bijection with $\mathbb N$.
Define: Equivalence relation::A relation that is reflexive, symmetric and transitive.
Define: Power set::The set of all subsets of a set.

## Name the term
#flashcards/oc/ch37/terms
Which term means: A statement that is either true or false.::Proposition
Which term means: The statement $\neg Q \Rightarrow \neg P$, logically equivalent to $P \Rightarrow Q$.::Contrapositive
Which term means: The statement $Q \Rightarrow P$, not equivalent to $P \Rightarrow Q$.::Converse
Which term means: A function with $f(a) = f(a') \Rightarrow a = a'$.::Injective
Which term means: A function $f: A \to B$ whose image is all of $B$.::Surjective
Which term means: Both injective and surjective.::Bijective
Which term means: A set that is finite or in bijection with $\mathbb N$.::Countable
Which term means: A relation that is reflexive, symmetric and transitive.::Equivalence relation
Which term means: The set of all subsets of a set.::Power set

## Equations
#flashcards/oc/ch37/equations
Write the equation for: De Morgan's laws::$(A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c$
In $(A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c$, what does each symbol mean?::$A$, $B$ are sets.
When do you use: De Morgan's laws?::Use to simplify complements and negations.
Write the equation for: Negating quantifiers::$\neg(\forall x\,P(x)) \equiv \exists x\,\neg P(x), \qquad \neg(\exists x\,P(x)) \equiv \forall x\,\neg P(x)$
In $\neg(\forall x\,P(x)) \equiv \exists x\,\neg P(x), \qquad \neg(\exists x\,P(x)) \equiv \forall x\,\neg P(x)$, what does each symbol mean?::$P$ is a predicate.
When do you use: Negating quantifiers?::Use to negate definitions.
Write the equation for: Size of a power set::$|\mathcal P(A)| = 2^{|A|}$
In $|\mathcal P(A)| = 2^{|A|}$, what does each symbol mean?::$A$ is finite.
When do you use: Size of a power set?::Use to count subsets.

## Key facts
#flashcards/oc/ch37/facts
Contrapositive of $P \Rightarrow Q$?::$\neg Q \Rightarrow \neg P$.
When is $P \Rightarrow Q$ false?::$P$ true, $Q$ false.
$|\mathcal P(\{1, 2, 3\})|$?::8.
Negation of "every $x$ has $P$"?::Some $x$ fails $P$.
Is $\mathbb Q$ countable?::Yes.
Three properties of an equivalence relation?::Reflexive, symmetric, transitive.

## Explain why
#flashcards/oc/ch37/why
Why is a statement equivalent to its contrapositive?::Both are false in exactly the same case: $P$ true and $Q$ false.
Why is $\mathbb R$ uncountable?::Any list of reals in $(0, 1)$ misses the number whose $n$th decimal digit differs from the $n$th digit of the $n$th number (Cantor's diagonal argument).

## True or false
#flashcards/oc/ch37/truefalse
True or false: $P \Rightarrow Q$ is true whenever $P$ is false.::True. A false hypothesis makes the implication vacuously true.
True or false: $\forall x\,\exists y$ and $\exists y\,\forall x$ mean the same.::False. Order matters.
True or false: A bijection has an inverse function.::True. Each output has exactly one input.
True or false: $\emptyset \subseteq A$ for every set $A$.::True. Vacuously.

## Quick questions
#flashcards/oc/ch37/mcq
The negation of $\forall\varepsilon > 0\ \exists N\ \forall n > N: |a_n| < \varepsilon$ is::$\exists\varepsilon > 0\ \forall N\ \exists n > N: |a_n| \ge \varepsilon$ (Swap every quantifier and negate the inner statement.)
$f: \mathbb R \to \mathbb R$, $f(x) = x^2$ is::neither injective nor surjective ($f(1) = f(-1)$ and $-1$ is not hit.)

## Cause and effect
#flashcards/oc/ch37/cause
What does this lead to: Negating a "for all" statement?::A "there exists" statement
What does this lead to: Relation is reflexive, symmetric and transitive?::It partitions the set into classes
What does this lead to: Function is injective and surjective?::It has an inverse
What does this lead to: Proving $\neg Q \Rightarrow \neg P$?::$P \Rightarrow Q$ is proved

## Common mistakes
#flashcards/oc/ch37/mistakes
What is wrong with: "To prove $P \Rightarrow Q$, prove $Q \Rightarrow P$."::That's the converse; prove the contrapositive or argue directly.
What is wrong with: "A single example proves a "for all" statement."::Examples only disprove "for all" claims (counterexamples).

## Sequences
#flashcards/oc/ch37/order
Put in order: Proving two sets are equal::Take an arbitrary $x \in A$ → Show $x \in B$, so $A \subseteq B$ → Take an arbitrary $y \in B$ → Show $y \in A$, so $B \subseteq A$ → Conclude $A = B$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
