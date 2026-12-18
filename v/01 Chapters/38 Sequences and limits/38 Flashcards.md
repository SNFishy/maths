---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 38
page: "flashcards"
tags: ["oc/ch38", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] **Flashcards** [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Flashcards|◀ 37]] [[39 Flashcards|39 ▶]]

# 38 · Flashcards

> [!lede]
> 46 flashcards for chapter 38. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch38/definitions
Define: Convergent sequence::$(a_n)$ with $a_n \to L$: $\forall\varepsilon > 0\ \exists N\ \forall n > N$, $|a_n - L| < \varepsilon$.
Define: Bounded sequence::A sequence with $|a_n| \le M$ for some $M$ and all $n$.
Define: Monotone sequence::A sequence that is either increasing or decreasing.
Define: Supremum::The least upper bound of a set.
Define: Completeness axiom::Every non-empty set of reals that is bounded above has a supremum.
Define: Squeeze theorem::If $a_n \le b_n \le c_n$ and $a_n, c_n \to L$ then $b_n \to L$.
Define: Bolzano–Weierstrass theorem::Every bounded real sequence has a convergent subsequence.
Define: Cauchy sequence::A sequence whose terms become arbitrarily close to each other.

## Name the term
#flashcards/oc/ch38/terms
Which term means: $(a_n)$ with $a_n \to L$: $\forall\varepsilon > 0\ \exists N\ \forall n > N$, $|a_n - L| < \varepsilon$.::Convergent sequence
Which term means: A sequence with $|a_n| \le M$ for some $M$ and all $n$.::Bounded sequence
Which term means: A sequence that is either increasing or decreasing.::Monotone sequence
Which term means: The least upper bound of a set.::Supremum
Which term means: Every non-empty set of reals that is bounded above has a supremum.::Completeness axiom
Which term means: If $a_n \le b_n \le c_n$ and $a_n, c_n \to L$ then $b_n \to L$.::Squeeze theorem
Which term means: Every bounded real sequence has a convergent subsequence.::Bolzano–Weierstrass theorem
Which term means: A sequence whose terms become arbitrarily close to each other.::Cauchy sequence

## Equations
#flashcards/oc/ch38/equations
Write the equation for: Definition of convergence::$a_n \to L \iff \forall\varepsilon > 0\ \exists N\ \forall n > N:\ |a_n - L| < \varepsilon$
In $a_n \to L \iff \forall\varepsilon > 0\ \exists N\ \forall n > N:\ |a_n - L| < \varepsilon$, what does each symbol mean?::$N$ may depend on $\varepsilon$.
When do you use: Definition of convergence?::Use to prove limits from scratch.
Write the equation for: Squeeze theorem::$a_n \le b_n \le c_n,\ a_n \to L,\ c_n \to L \Rightarrow b_n \to L$
In $a_n \le b_n \le c_n,\ a_n \to L,\ c_n \to L \Rightarrow b_n \to L$, what does each symbol mean?::the inequalities hold eventually.
When do you use: Squeeze theorem?::Use for oscillating terms.
Write the equation for: Monotone convergence::$a_n \uparrow,\ a_n \le M \Rightarrow a_n \to \sup_n a_n$
In $a_n \uparrow,\ a_n \le M \Rightarrow a_n \to \sup_n a_n$, what does each symbol mean?::$M$ is an upper bound.
When do you use: Monotone convergence?::Use when you can't find the limit directly.

## Key facts
#flashcards/oc/ch38/facts
$\lim\frac{3n + 1}{n + 2}$?::3.
$\lim\frac{\sin n}{n}$?::0 (squeeze).
Does $(-1)^n$ converge?::No, though it is bounded.
$\lim\frac{n^5}{2^n}$?::0.
$\lim n^{1/n}$?::1.
Monotone and bounded means?::Convergent.

## Explain why
#flashcards/oc/ch38/why
Why must a convergent sequence be bounded?::Beyond some $N$ all terms lie within 1 of $L$; the finitely many earlier terms have a maximum size, so all terms are bounded.
Why does completeness matter for monotone convergence?::In $\mathbb Q$ an increasing bounded sequence like decimal approximations to $\sqrt2$ has no rational limit; completeness guarantees a real limit, the supremum.

## True or false
#flashcards/oc/ch38/truefalse
True or false: Every bounded sequence converges.::False. $(-1)^n$ is bounded but diverges.
True or false: A sequence can have two different limits.::False. Limits are unique.
True or false: Every Cauchy sequence of reals converges.::True. $\mathbb R$ is complete.
True or false: If $a_n \to 0$ then $\sum a_n$ converges.::False. The harmonic series diverges.

## Quick questions
#flashcards/oc/ch38/mcq
For $a_n = \frac{1}{n}$ and $\varepsilon = 0.01$, a valid $N$ is::$100$ (Need $\frac1n < 0.01$ for $n > N$.)
Which sequence diverges?::$a_n = (-1)^n$ (It oscillates between $\pm1$.)

## Cause and effect
#flashcards/oc/ch38/cause
What does this lead to: Sequence increasing and bounded above?::It converges to its supremum
What does this lead to: Sequence squeezed between two sequences tending to $L$?::It tends to $L$
What does this lead to: Sequence is bounded?::It has a convergent subsequence
What does this lead to: Sequence is Cauchy in $\mathbb R$?::It converges

## Common mistakes
#flashcards/oc/ch38/mistakes
What is wrong with: "Choose $N = \frac{1}{\varepsilon n}$."::$N$ must not depend on $n$.
What is wrong with: "$a_{n+1} - a_n \to 0$ so $(a_n)$ converges."::$\sqrt n$ has differences tending to 0 but diverges.

## Sequences
#flashcards/oc/ch38/order
Put in order: Writing an $\varepsilon$–$N$ proof::Simplify $|a_n - L|$ → Bound it above by something simple like $\frac{c}{n}$ → Let $\varepsilon > 0$ be given → Choose $N$ in terms of $\varepsilon$ → Show $n > N$ gives $|a_n - L| < \varepsilon$

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
