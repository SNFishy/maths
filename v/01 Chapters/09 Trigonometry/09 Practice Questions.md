---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 9
page: "questions"
tags: ["oc/ch09", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 9"]]})
```

> [!tabs]
> [[09 Source Notes|Source]] [[09 Simple Notes|Simple]] [[09 Derivations|Proofs]] [[09 Flashcards|Flashcards]] **Questions** [[09 Exam Paper|Paper]] [[09 Definitions|Defs]] [[09 Equations|Eqns]] [[08 Practice Questions|◀ 8]] [[10 Practice Questions|10 ▶]]

# 9 · Practice Questions

> [!lede]
> 21 questions for chapter 9

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 9})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 9-1
> Solve $3\sin^2 x = \sin x$ for $0° \le x \le 360°$. [4]
>
> > [!mine]- Mark scheme
> > - $\sin x(3\sin x - 1) = 0$ ✓
> > - $\sin x = 0$: $x = 0°, 180°, 360°$ ✓
> > - $\sin x = \frac13$: $x = 19.5°$ ✓
> > - and $160.5°$ ✓
>
>
> ### Question 9-2
> Why can the sine rule give two angles? [3]
>
> > [!mine]- Model answer
> > $\sin\theta = \sin(180° - \theta)$, so a sine value matches an acute and an obtuse angle. Both may fit the triangle unless the angle sum rules one out.
>
>
> ### Question 9-3
> Why should you not divide a trig equation by $\cos x$? [3]
>
> > [!mine]- Model answer
> > $\cos x$ might be zero, and dividing loses those solutions. Factorise instead, so $\cos x = 0$ stays as one of the cases.
>
>
> ### Question 9-4
> True or false? $\sin 45° = \cos 45°$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Both equal $\frac{\sqrt2}{2}$.
>
>
> ### Question 9-5
> True or false? $\cos\theta = 1.2$ has a solution. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Cosine lies between $-1$ and $1$.
>
>
> ### Question 9-6
> True or false? The area of a triangle with sides 5 and 6 and included angle $30°$ is 7.5. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\frac12 \times 5 \times 6 \times \frac12 = 7.5$.
>
>
> ### Question 9-7
> True or false? $\tan\theta = \frac{\cos\theta}{\sin\theta}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\tan\theta = \frac{\sin\theta}{\cos\theta}$.
>
>
> ### Question 9-8
> In triangle $ABC$, $a = 15$ cm, $A = 68°$ and $B = 54°$. Find $b$ to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{b}{\sin B} = \dfrac{a}{\sin A}$
> > $b = \dfrac{15\sin 54°}{\sin 68°}$
> > $= 13.1$ cm
> > **Answer: $13.1\text{ cm}$**
>
>
> ### Question 9-9
> In triangle $ABC$, $b = 8$, $c = 5$ and $A = 148°$. Find $a$ to 3 significant figures. [3]
>
> > [!mine]- Worked answer
> > $a^2 = b^2 + c^2 - 2bc\cos A$
> > $a^2 = 8^2 + 5^2 - 2(8)(5)\cos 148° = 156.84$
> > $a = 12.5$
> > **Answer: $12.5$**
>
>
> ### Question 9-10
> A triangle has sides $6$, $9$ and $12$. Find its largest angle in degrees, to 1 decimal place. [3]
>
> > [!mine]- Worked answer
> > The largest angle is opposite the longest side.
> > $\cos C = \dfrac{6^2 + 9^2 - 12^2}{2(6)(9)} = -0.25$
> > $C = 104.5°$
> > **Answer: $104.5°$**
>
>
> ### Question 9-11
> Find the area of a triangle with sides $5$ cm and $11$ cm enclosing an angle of $88°$. Give 3 s.f. [2]
>
> > [!mine]- Worked answer
> > Area $= \tfrac12 ab\sin C$
> > $= \tfrac12(5)(11)\sin 88° = 27.5$ cm²
> > **Answer: $27.5$**
>
>
> ### Question 9-12
> Solve $\cos\,x = - \frac{\sqrt{2}}{2}$ for $0° \le x < 360°$. Give answers to 1 decimal place where not exact. [3]
>
> > [!mine]- Worked answer
> > Principal value: $x = cos^{-1}(- \frac{\sqrt{2}}{2}) = 135.0°$
> > Second solution: $360° - x$.
> > $x = 135.0°, 225.0°$
> > **Answer: $135°, 225°$**
>
>
> ### Question 9-13
> Find the exact value of $\cos\,330°$. [1]
>
> > [!mine]- Worked answer
> > Use the related acute angle and the sign from the CAST diagram.
> > $cos\,330° = \frac{\sqrt{3}}{2}$
> > **Answer: $\frac{\sqrt{3}}{2}$**
>
>
> ### Question 9-14
> Solve $\sin x = 3\cos x$ for $0° \le x < 360°$, to 1 d.p. [3]
>
> > [!mine]- Worked answer
> > Divide by $\cos x$: $\tan x = 3$
> > $x = 71.6°$ and add $180°$
> > $x = 71.6°, 251.6°$
> > **Answer: $71.6°, 251.6°$**
>
>
> ### Question 9-15
> In triangle $ABC$, $a = 20$ cm, $A = 54°$ and $B = 53°$. Find $b$ to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > $\dfrac{b}{\sin B} = \dfrac{a}{\sin A}$
> > $b = \dfrac{20\sin 53°}{\sin 54°}$
> > $= 19.7$ cm
> > **Answer: $19.7\text{ cm}$**
>
>
> ### Question 9-16
> In triangle $ABC$, $b = 8$, $c = 12$ and $A = 80°$. Find $a$ to 3 significant figures. [3]
>
> > [!mine]- Worked answer
> > $a^2 = b^2 + c^2 - 2bc\cos A$
> > $a^2 = 8^2 + 12^2 - 2(8)(12)\cos 80° = 174.66$
> > $a = 13.2$
> > **Answer: $13.2$**
>
>
> ### Question 9-17
> A triangle has sides $5$, $10$ and $11$. Find its largest angle in degrees, to 1 decimal place. [3]
>
> > [!mine]- Worked answer
> > The largest angle is opposite the longest side.
> > $\cos C = \dfrac{5^2 + 10^2 - 11^2}{2(5)(10)} = 0.04$
> > $C = 87.7°$
> > **Answer: $87.7°$**
>
>
> ### Question 9-18
> Find the area of a triangle with sides $14$ cm and $8$ cm enclosing an angle of $52°$. Give 3 s.f. [2]
>
> > [!mine]- Worked answer
> > Area $= \tfrac12 ab\sin C$
> > $= \tfrac12(14)(8)\sin 52° = 44.1$ cm²
> > **Answer: $44.1$**
>
>
> ### Question 9-19
> Solve $\cos\,x = \frac{\sqrt{3}}{2}$ for $0° \le x < 360°$. Give answers to 1 decimal place where not exact. [3]
>
> > [!mine]- Worked answer
> > Principal value: $x = cos^{-1}(\frac{\sqrt{3}}{2}) = 30.0°$
> > Second solution: $360° - x$.
> > $x = 30.0°, 330.0°$
> > **Answer: $30°, 330°$**
>
>
> ### Question 9-20
> Find the exact value of $\sin\,60°$. [1]
>
> > [!mine]- Worked answer
> > Use the related acute angle and the sign from the CAST diagram.
> > $sin\,60° = \frac{\sqrt{3}}{2}$
> > **Answer: $\frac{\sqrt{3}}{2}$**
>
>
> ### Question 9-21
> Solve $\sin x = \frac{1}{2}\cos x$ for $0° \le x < 360°$, to 1 d.p. [3]
>
> > [!mine]- Worked answer
> > Divide by $\cos x$: $\tan x = \frac{1}{2}$
> > $x = 26.6°$ and add $180°$
> > $x = 26.6°, 206.6°$
> > **Answer: $26.6°, 206.6°$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
