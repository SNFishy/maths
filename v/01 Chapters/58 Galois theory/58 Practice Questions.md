---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 58
page: "questions"
tags: ["oc/ch58", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 58"]]})
```

> [!tabs]
> [[58 Source Notes|Source]] [[58 Simple Notes|Simple]] [[58 Derivations|Proofs]] [[58 Flashcards|Flashcards]] **Questions** [[58 Exam Paper|Paper]] [[58 Definitions|Defs]] [[58 Equations|Eqns]] [[57 Practice Questions|◀ 57]] [[59 Practice Questions|59 ▶]]

# 58 · Practice Questions

> [!lede]
> 14 questions for chapter 58

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 58})
```

> [!list]- Show all 14 questions as one long list (for searching or printing)
> ### Question 58-1
> Find $[\mathbb Q(\sqrt[3]{5}) : \mathbb Q]$. [2]
>
> > [!mine]- Worked answer
> > $x^3 - 5$ is irreducible (Eisenstein at $5$)
> > Degree $3$
> > **Answer: $3$**
>
>
> ### Question 58-2
> Find the minimal polynomial of $\sqrt[3]{5} + 2$ over $\mathbb Q$. [3]
>
> > [!mine]- Worked answer
> > Let $x = \sqrt[3]{5} + 2$ and isolate/square the surds
> > $m(x) = x^{3} - 6 x^{2} + 12 x - 13$ (monic, irreducible)
> > **Answer: $x^{3} - 6 x^{2} + 12 x - 13$**
>
>
> ### Question 58-3
> Find the order of the Galois group of the splitting field of $x^4 + x^3 + x^2 + x + 1$ over $\mathbb Q$. [3]
>
> > [!mine]- Worked answer
> > $|\mathrm{Gal}(L/\mathbb Q)| = [L : \mathbb Q]$ for a splitting field
> > $= 4$
> > **Answer: $4$**
>
>
> ### Question 58-4
> Find $[\mathbb Q(\zeta_{6}) : \mathbb Q]$, where $\zeta_{6}$ is a primitive 6th root of unity. [2]
>
> > [!mine]- Worked answer
> > Degree $= \varphi(n)$ (the cyclotomic polynomial is irreducible)
> > $\varphi(6) = 2$
> > **Answer: $2$**
>
>
> ### Question 58-5
> Does Eisenstein's criterion at $p = 7$ apply directly to $x^{5} - 14 x^{4} + 14 x^{3} + 21 x^{2} - 14 x - 7$? [2]
>
> > [!mine]- Worked answer
> > All non-leading coefficients divisible by $7$; leading coefficient $1$
> > Constant term $-7$ is not divisible by $49$
> > So it applies.
> > **Answer: $\text{yes}$**
>
>
> ### Question 58-6
> How many subfields does $\mathbb F_{3^{2}}$ have? [2]
>
> > [!mine]- Worked answer
> > Subfields are $\mathbb F_{3^d}$ for each $d \mid 2$
> > $d \in \{1, 2\}$: 2 subfields
> > **Answer: $2$**
>
>
> ### Question 58-7
> Find $[\mathbb Q(\sqrt{7}, \sqrt[3]{3}) : \mathbb Q]$. [2]
>
> > [!mine]- Worked answer
> > Degrees $2$ and $3$ are coprime, both divide the total
> > Tower law: $6$
> > **Answer: $6$**
>
>
> ### Question 58-8
> Find the minimal polynomial of $-3 + \sqrt{5}$ over $\mathbb Q$. [3]
>
> > [!mine]- Worked answer
> > Let $x = -3 + \sqrt{5}$ and isolate/square the surds
> > $m(x) = x^{2} + 6 x + 4$ (monic, irreducible)
> > **Answer: $x^{2} + 6 x + 4$**
>
>
> ### Question 58-9
> Find the order of the Galois group of the splitting field of $(x^2 - 2)(x^2 - 3)$ over $\mathbb Q$. [3]
>
> > [!mine]- Worked answer
> > $|\mathrm{Gal}(L/\mathbb Q)| = [L : \mathbb Q]$ for a splitting field
> > $= 4$
> > **Answer: $4$**
>
>
> ### Question 58-10
> Find $[\mathbb Q(\zeta_{16}) : \mathbb Q]$, where $\zeta_{16}$ is a primitive 16th root of unity. [2]
>
> > [!mine]- Worked answer
> > Degree $= \varphi(n)$ (the cyclotomic polynomial is irreducible)
> > $\varphi(16) = 8$
> > **Answer: $8$**
>
>
> ### Question 58-11
> Does Eisenstein's criterion at $p = 2$ apply directly to $x^{5} + 6 x^{4} - 4 x^{3} + 6 x^{2} + 6 x + 2$? [2]
>
> > [!mine]- Worked answer
> > All non-leading coefficients divisible by $2$; leading coefficient $1$
> > Constant term $2$ is not divisible by $4$
> > So it applies.
> > **Answer: $\text{yes}$**
>
>
> ### Question 58-12
> What is the order of the multiplicative group $\mathbb F_{5^{2}}^\times$? [1]
>
> > [!mine]- Worked answer
> > Every non-zero element is a unit
> > $5^{2} - 1 = 24$
> > **Answer: $24$**
>
>
> ### Question 58-13
> Find $[\mathbb Q(\sqrt[3]{5}) : \mathbb Q]$. [2]
>
> > [!mine]- Worked answer
> > $x^3 - 5$ is irreducible (Eisenstein at $5$)
> > Degree $3$
> > **Answer: $3$**
>
>
> ### Question 58-14
> Find the minimal polynomial of $\sqrt{3} + \sqrt{7}$ over $\mathbb Q$. [3]
>
> > [!mine]- Worked answer
> > Let $x = \sqrt{3} + \sqrt{7}$ and isolate/square the surds
> > $m(x) = x^{4} - 20 x^{2} + 16$ (monic, irreducible)
> > **Answer: $x^{4} - 20 x^{2} + 16$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
