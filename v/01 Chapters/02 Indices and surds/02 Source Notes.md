---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "source"
tags: ["oc/ch02", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> **Source** [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Source Notes|◀ 1]] [[03 Source Notes|3 ▶]]

# 2 · Indices and surds

> [!lede]
> The full notes for chapter 2, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 2 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 1 (1.1 and 1.4–1.6); Cambridge Pure Mathematics 1, chapter 1.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 2})
```

## Contents
[[#2.1 The laws of indices|2.1]] · [[#2.2 Zero, negative and fractional indices|2.2]] · [[#2.3 Surds|2.3]] · [[#2.4 Rationalising the denominator|2.4]]

## 2.1 The laws of indices

> [!sec]- Read 2.1
> For any base $a \ne 0$ and any powers $m, n$:
> - $a^m \times a^n = a^{m+n}$ (multiply: **add the powers**);
> - $a^m \div a^n = a^{m-n}$ (divide: subtract the powers);
> - $(a^m)^n = a^{mn}$ (power of a power: multiply);
> - $(ab)^n = a^nb^n$ and $\left(\frac ab\right)^n = \frac{a^n}{b^n}$.
>
> The laws only combine powers of the **same base**: $2^3 \times 3^2$ cannot be simplified to a single power.
>
> The laws all come from counting factors. $a^m \times a^n$ is $m$ copies of $a$ times $n$ copies, so $a^{m+n}$; dividing cancels $n$ copies, giving $a^{m-n}$; $(a^m)^n$ is $n$ blocks of $m$ copies, $a^{mn}$. Two more are often forgotten: $(ab)^n = a^nb^n$ and $\left(\frac ab\right)^n = \frac{a^n}{b^n}$. There is **no** law for $(a + b)^n$: $(a + b)^2 \ne a^2 + b^2$.
>
> > [!example] Simplify $\dfrac{(2x^3y)^4 \times 3xy^{-2}}{12x^{10}y}$
> > $(2x^3y)^4 = 16x^{12}y^4$. Numerator $= 48x^{13}y^2$. Divide by $12x^{10}y$: $4x^3y$.


## 2.2 Zero, negative and fractional indices

> [!sec]- Read 2.2
> The laws force these meanings:
> - $a^0 = 1$, because $a^n \div a^n = a^0$ and also equals 1;
> - $a^{-n} = \dfrac1{a^n}$, a **negative index** means "one over";
> - $a^{1/n} = \sqrt[n]{a}$, a **fractional index** means a root;
> - $a^{m/n} = \left(\sqrt[n]a\right)^m = \sqrt[n]{a^m}$. Take the root first when working by hand: $27^{2/3} = 3^2 = 9$.
>
> > [!example] Evaluate $\left(\frac{16}{81}\right)^{-3/4}$
> > Flip for the minus sign: $\left(\frac{81}{16}\right)^{3/4}$. Fourth root: $\frac32$. Cube: $\frac{27}{8}$.
>
> To solve equations like $4^x = 8^{x-1}$, write both sides as powers of the same base: $2^{2x} = 2^{3x-3}$, so $2x = 3x - 3$ and $x = 3$.
>
> Requiring the laws to keep working forces the meaning of other indices. $a^0 = 1$ because $a^n \div a^n = a^{n-n}$. $a^{-n} = \frac1{a^n}$ because $a^{-n}\times a^n = a^0 = 1$. $a^{1/n} = \sqrt[n]a$ because $(a^{1/n})^n = a$. Then $a^{m/n} = (\sqrt[n]a)^m$; take the root first so the numbers stay small.
>
> > [!example] Evaluate $\left(\tfrac{27}{8}\right)^{-2/3}$
> > Negative power: flip, $\left(\frac{8}{27}\right)^{2/3}$. Cube root: $\frac23$. Square: $\frac49$.
>
> > [!example] Solve $4^{x + 1} = 8^{x}$
> > Write both as powers of $2$: $2^{2x + 2} = 2^{3x}$, so $2x + 2 = 3x$ and $x = 2$. This "same base" trick is what you use before you meet logarithms.


## 2.3 Surds

> [!sec]- Read 2.3
> A **surd** is an irrational root such as $\sqrt 2$ or $\sqrt[3]5$. Keeping surds gives **exact** answers. The key rules are
> $$\sqrt{ab} = \sqrt a\sqrt b, \qquad \sqrt{\frac ab} = \frac{\sqrt a}{\sqrt b}.$$
> To **simplify** a surd, take out the largest square factor: $\sqrt{72} = \sqrt{36 \times 2} = 6\sqrt2$.
>
> Like surds add like algebra: $3\sqrt5 + 2\sqrt5 = 5\sqrt5$, but $\sqrt2 + \sqrt3$ does not simplify. Note $\sqrt{a + b} \ne \sqrt a + \sqrt b$.
>
> Expanding brackets works as usual: $(2 + \sqrt3)(1 - \sqrt3) = 2 - 2\sqrt3 + \sqrt3 - 3 = -1 - \sqrt3$.
>
> A surd is an irrational root such as $\sqrt 3$. The two rules are $\sqrt{ab} = \sqrt a\sqrt b$ and $\sqrt{\frac ab} = \frac{\sqrt a}{\sqrt b}$; again there is no rule for $\sqrt{a + b}$. To simplify, pull out the largest square factor: $\sqrt{72} = \sqrt{36}\sqrt2 = 6\sqrt2$. Like surds collect like algebra: $3\sqrt2 + 5\sqrt2 = 8\sqrt2$.
>
> > [!example] Expand $(3 + 2\sqrt5)(4 - \sqrt5)$
> > $12 - 3\sqrt5 + 8\sqrt5 - 2\times5 = 2 + 5\sqrt5$.
>
> Exact surd answers matter: $\sqrt2 \approx 1.414$ loses information, and later steps (squaring, cancelling) usually only work with the exact form.


## 2.4 Rationalising the denominator

> [!sec]- Read 2.4
> To **rationalise the denominator** means to remove surds from the bottom of a fraction.
> - For $\frac{a}{\sqrt b}$, multiply top and bottom by $\sqrt b$: $\frac{6}{\sqrt3} = \frac{6\sqrt3}{3} = 2\sqrt3$.
> - For $\frac{a}{b + \sqrt c}$, multiply by the **conjugate** $b - \sqrt c$, using $(b + \sqrt c)(b - \sqrt c) = b^2 - c$.
>
> > [!example] Rationalise $\dfrac{4}{3 - \sqrt5}$
> > Multiply by $\frac{3 + \sqrt5}{3 + \sqrt5}$: $\dfrac{4(3 + \sqrt5)}{9 - 5} = 3 + \sqrt5$.
>
> To clear a surd from a denominator multiply top and bottom by something that makes the bottom rational. For $\frac{1}{\sqrt a}$ use $\sqrt a$. For $\frac1{p + q\sqrt a}$ use the **conjugate** $p - q\sqrt a$, because $(p + q\sqrt a)(p - q\sqrt a) = p^2 - q^2a$ (difference of two squares).
>
> > [!example] Rationalise $\dfrac{5 + \sqrt3}{2 - \sqrt3}$
> > Multiply by $\frac{2 + \sqrt3}{2 + \sqrt3}$. Bottom: $4 - 3 = 1$. Top: $10 + 5\sqrt3 + 2\sqrt3 + 3 = 13 + 7\sqrt3$. Answer $13 + 7\sqrt3$.
>
> > [!example] Show that $\dfrac{1}{\sqrt{n + 1} + \sqrt n} = \sqrt{n + 1} - \sqrt n$, and hence find $\displaystyle\sum_{n=1}^{99}\frac1{\sqrt{n+1} + \sqrt n}$
> > Multiplying by the conjugate gives denominator $(n + 1) - n = 1$. The sum then telescopes: $(\sqrt2 - \sqrt1) + (\sqrt3 - \sqrt2) + \cdots + (\sqrt{100} - \sqrt{99}) = 10 - 1 = 9$. (A favourite STEP-style idea: rationalising turns an ugly sum into a collapsing one.)

## Key Terms

[[02 Definitions#Index|index]], [[02 Definitions#Negative index|negative index]], [[02 Definitions#Fractional index|fractional index]], [[02 Definitions#Surd|surd]], [[02 Definitions#Exact value|exact value]], [[02 Definitions#Rationalising the denominator|rationalising the denominator]], [[02 Definitions#Conjugate|conjugate]]

## Summary

The laws of indices let you simplify powers, including negative and fractional ones, and surds are exact square roots that you simplify and rationalise.

---
Worked problems are in [[02 Practice Questions]] and the chapter paper is [[02 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
