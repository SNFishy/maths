---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 21
page: "flashcards"
tags: ["oc/ch21", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] **Flashcards** [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Flashcards|◀ 20]] [[22 Flashcards|22 ▶]]

# 21 · Flashcards

> [!lede]
> 42 flashcards for chapter 21. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch21/definitions
Define: Sample space::The set of all possible outcomes of an experiment.
Define: Event::A set of outcomes.
Define: Mutually exclusive::Events that cannot occur together, $P(A\cap B) = 0$.
Define: Independent events::Events with $P(A\cap B) = P(A)P(B)$.
Define: Conditional probability::$P(A\mid B) = \frac{P(A\cap B)}{P(B)}$, the probability of $A$ given $B$.
Define: Bayes' theorem::$P(A\mid B) = \frac{P(B\mid A)P(A)}{P(B)}$.

## Name the term
#flashcards/oc/ch21/terms
Which term means: The set of all possible outcomes of an experiment.::Sample space
Which term means: A set of outcomes.::Event
Which term means: Events that cannot occur together, $P(A\cap B) = 0$.::Mutually exclusive
Which term means: Events with $P(A\cap B) = P(A)P(B)$.::Independent events
Which term means: $P(A\mid B) = \frac{P(A\cap B)}{P(B)}$, the probability of $A$ given $B$.::Conditional probability
Which term means: $P(A\mid B) = \frac{P(B\mid A)P(A)}{P(B)}$.::Bayes' theorem

## Equations
#flashcards/oc/ch21/equations
Write the equation for: Addition rule::$P(A\cup B) = P(A) + P(B) - P(A\cap B)$
In $P(A\cup B) = P(A) + P(B) - P(A\cap B)$, what does each symbol mean?::$A$, $B$ are any events.
When do you use: Addition rule?::Use for "A or B".
Write the equation for: Conditional probability::$P(A\mid B) = \frac{P(A\cap B)}{P(B)}$
In $P(A\mid B) = \frac{P(A\cap B)}{P(B)}$, what does each symbol mean?::$P(B) > 0$.
When do you use: Conditional probability?::Use for "given".
Write the equation for: Bayes' theorem::$P(A\mid B) = \frac{P(B\mid A)P(A)}{P(B\mid A)P(A) + P(B\mid A')P(A')}$
In $P(A\mid B) = \frac{P(B\mid A)P(A)}{P(B\mid A)P(A) + P(B\mid A')P(A')}$, what does each symbol mean?::$A$, $A'$ partition the space.
When do you use: Bayes' theorem?::Use to reverse a conditional.

## Key facts
#flashcards/oc/ch21/facts
$P(A) = 0.3$: $P(A')$?::0.7.
Independent test?::$P(A\cap B) = P(A)P(B)$.
$P(A\cap B)$ for mutually exclusive?::0.
$P(A\mid B)$ formula?::$\frac{P(A\cap B)}{P(B)}$.
$P(A) = 0.4$, $P(B) = 0.5$, independent: $P(A\cup B)$?::0.7.
Tree diagrams: along branches?::Multiply.

## Explain why
#flashcards/oc/ch21/why
Why can't two events with non-zero probability be both independent and mutually exclusive?::Mutually exclusive means $P(A\cap B) = 0$; independent means $P(A\cap B) = P(A)P(B) > 0$. Both can't hold.
Why is $P(D\mid +)$ small for a rare disease even with an accurate test?::Most people don't have the disease, so the false positives from that large group outnumber the true positives from the small diseased group.

## True or false
#flashcards/oc/ch21/truefalse
True or false: $P(A\mid B) = P(B\mid A)$ always.::False. They differ unless $P(A) = P(B)$.
True or false: If $A$ and $B$ are independent so are $A$ and $B'$.::True. $P(A\cap B') = P(A) - P(A)P(B) = P(A)P(B')$.
True or false: Probabilities on a tree's branches from one point add to 1.::True. They cover all outcomes.
True or false: Mutually exclusive events are independent.::False. Unless one has probability 0.

## Quick questions
#flashcards/oc/ch21/mcq
$P(A) = 0.5$, $P(B) = 0.4$, $P(A\cup B) = 0.7$. Find $P(A\cap B)$.::$0.2$ ($0.5 + 0.4 - 0.7$.)
Using the same values, are $A$ and $B$ independent?::Yes, $0.5\times0.4 = 0.2$ ($P(A\cap B) = P(A)P(B)$.)

## Cause and effect
#flashcards/oc/ch21/cause
What does this lead to: $A$ and $B$ are independent?::$P(A\mid B) = P(A)$
What does this lead to: Drawing without replacement?::Second-stage probabilities change
What does this lead to: Disease is rare?::Positive tests are often false positives
What does this lead to: Events can't both occur?::$P(A\cup B) = P(A) + P(B)$

## Common mistakes
#flashcards/oc/ch21/mistakes
What is wrong with: "$P(A\cup B) = P(A) + P(B)$ always."::Subtract $P(A\cap B)$ unless mutually exclusive.
What is wrong with: "$P(A\mid B) = \frac{P(A\cap B)}{P(A)}$."::Divide by $P(B)$, the given event.

## Sequences
#flashcards/oc/ch21/order
Put in order: Filling a Venn diagram::Put $P(A\cap B)$ in the overlap → Subtract to get "A only" → Subtract to get "B only" → Subtract all from 1 for the outside → Check everything sums to 1

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
