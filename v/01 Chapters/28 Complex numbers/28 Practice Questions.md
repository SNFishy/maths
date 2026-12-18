---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 28
page: "questions"
tags: ["oc/ch28", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 28"]]})
```

> [!tabs]
> [[28 Source Notes|Source]] [[28 Simple Notes|Simple]] [[28 Derivations|Proofs]] [[28 Flashcards|Flashcards]] **Questions** [[28 Exam Paper|Paper]] [[28 Definitions|Defs]] [[28 Equations|Eqns]] [[27 Practice Questions|◀ 27]] [[29 Practice Questions|29 ▶]]

# 28 · Practice Questions

> [!lede]
> 21 questions for chapter 28

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 28})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 28-1
> Find the square roots of $-5 + 12i$ in the form $a + bi$. [4]
>
> > [!mine]- Mark scheme
> > - $(a + bi)^2 = a^2 - b^2 + 2abi$ ✓
> > - $a^2 - b^2 = -5$, $ab = 6$ ✓
> > - $a = 2$, $b = 3$ ✓
> > - $\pm(2 + 3i)$ ✓
>
>
> ### Question 28-2
> Why do non-real roots of real polynomials come in conjugate pairs? [3]
>
> > [!mine]- Model answer
> > Taking the conjugate of $p(z) = 0$ gives $p(z^*) = 0$ because the coefficients are real, so $z^*$ is also a root.
>
>
> ### Question 28-3
> Why does multiplying complex numbers add arguments? [2]
>
> > [!mine]- Model answer
> > $r_1e^{i\theta_1}r_2e^{i\theta_2} = r_1r_2e^{i(\theta_1 + \theta_2)}$ by the laws of indices.
>
>
> ### Question 28-4
> True or false? $|z_1z_2| = |z_1||z_2|$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Moduli multiply.
>
>
> ### Question 28-5
> True or false? $\arg(z_1 + z_2) = \arg z_1 + \arg z_2$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Arguments add for products, not sums.
>
>
> ### Question 28-6
> True or false? $z^4 = 1$ has four distinct roots. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\pm1$, $\pm i$.
>
>
> ### Question 28-7
> True or false? $i^{2}$ is imaginary. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $i^2 = -1$ is real.
>
>
> ### Question 28-8
> Write $(6 - 2 i)\overline{(2 - i)}$ in the form $a + bi$. [2]
>
> > [!mine]- Worked answer
> > Conjugate: change the sign of the imaginary part, then expand.
> > $= 14 + 2 i$
> > **Answer: $14 + 2 i$**
>
>
> ### Question 28-9
> Find the modulus and argument of $z = -6 - 8 i$. Give the argument in radians in $(-\pi, \pi]$ to 3 s.f. (Type modulus, argument.) [3]
>
> > [!mine]- Worked answer
> > $|z| = \sqrt{-6^2 + -8^2} = 10$
> > Draw it on an Argand diagram to get the quadrant right.
> > $\arg z = -2.21$
> > **Answer: $|z| = 10,\ \arg z = -2.21$**
>
>
> ### Question 28-10
> Solve $x^{2} - 6 x + 25 = 0$. [2]
>
> > [!mine]- Worked answer
> > Discriminant $-64 < 0$
> > $x = 3 \pm 4i$
> > **Answer: $x = 3 + 4 i, 3 - 4 i$**
>
>
> ### Question 28-11
> Find the square roots of $21 - 20 i$. [4]
>
> > [!mine]- Worked answer
> > $(a + bi)^2 = 21 - 20 i$: $a^2 - b^2 = 21$ and $2ab = -20$
> > $a = 5$, $b = -2$ (or both negated)
> > **Answer: $\pm(5 - 2 i)$**
>
>
> ### Question 28-12
> Use de Moivre's theorem to write $\left[2\left(\cos\frac{2 \pi}{3} + i\sin\frac{2 \pi}{3}\right)\right]^{3}$ in the form $a + bi$. [3]
>
> > [!mine]- Worked answer
> > $= 8\left(\cos2 \pi + i\sin2 \pi\right)$
> > $= 8$
> > **Answer: $8$**
>
>
> ### Question 28-13
> Find the Cartesian equation of the locus $|z - 5 - 1i| = 6$, with $z = x + iy$. [2]
>
> > [!mine]- Worked answer
> > A circle centre $(5, 1)$, radius $6$
> > $(x  - 5)^2 + (y  - 1)^2 = 36$
> > **Answer: $(x  - 5)^2 + (y  - 1)^2 = 36$**
>
>
> ### Question 28-14
> Write $2(-3 - 5 i) - (-6 - 4 i)$ in the form $a + bi$. [2]
>
> > [!mine]- Worked answer
> > Collect real and imaginary parts.
> > $= - 6 i$
> > **Answer: $- 6 i$**
>
>
> ### Question 28-15
> Find the modulus and argument of $z = 6 - 8 i$. Give the argument in radians in $(-\pi, \pi]$ to 3 s.f. (Type modulus, argument.) [3]
>
> > [!mine]- Worked answer
> > $|z| = \sqrt{6^2 + -8^2} = 10$
> > Draw it on an Argand diagram to get the quadrant right.
> > $\arg z = -0.927$
> > **Answer: $|z| = 10,\ \arg z = -0.927$**
>
>
> ### Question 28-16
> Solve $x^{2} + 8 x + 41 = 0$. [2]
>
> > [!mine]- Worked answer
> > Discriminant $-100 < 0$
> > $x = -4 \pm 5i$
> > **Answer: $x = -4 + 5 i, -4 - 5 i$**
>
>
> ### Question 28-17
> Find the square roots of $-8 + 6 i$. [4]
>
> > [!mine]- Worked answer
> > $(a + bi)^2 = -8 + 6 i$: $a^2 - b^2 = -8$ and $2ab = 6$
> > $a = -1$, $b = -3$ (or both negated)
> > **Answer: $\pm(-1 - 3 i)$**
>
>
> ### Question 28-18
> Use de Moivre's theorem to write $\left[3\left(\cos\frac{\pi}{2} + i\sin\frac{\pi}{2}\right)\right]^{6}$ in the form $a + bi$. [3]
>
> > [!mine]- Worked answer
> > $= 729\left(\cos3 \pi + i\sin3 \pi\right)$
> > $= -729$
> > **Answer: $-729$**
>
>
> ### Question 28-19
> Find the Cartesian equation of the locus $|z - 5 - 5i| = 2$, with $z = x + iy$. [2]
>
> > [!mine]- Worked answer
> > A circle centre $(5, 5)$, radius $2$
> > $(x  - 5)^2 + (y  - 5)^2 = 4$
> > **Answer: $(x  - 5)^2 + (y  - 5)^2 = 4$**
>
>
> ### Question 28-20
> Write $\dfrac{4 + 4 i}{5 + 2 i}$ in the form $a + bi$. [2]
>
> > [!mine]- Worked answer
> > Multiply top and bottom by the conjugate of the denominator.
> > $= \frac{28}{29} + \frac{12 i}{29}$
> > **Answer: $\frac{28}{29} + \frac{12 i}{29}$**
>
>
> ### Question 28-21
> Find the modulus and argument of $z = 7 + i$. Give the argument in radians in $(-\pi, \pi]$ to 3 s.f. (Type modulus, argument.) [3]
>
> > [!mine]- Worked answer
> > $|z| = \sqrt{7^2 + 1^2} = 5 \sqrt{2}$
> > Draw it on an Argand diagram to get the quadrant right.
> > $\arg z = 0.142$
> > **Answer: $|z| = 5 \sqrt{2},\ \arg z = 0.142$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
