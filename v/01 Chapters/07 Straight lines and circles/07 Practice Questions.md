---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 7
page: "questions"
tags: ["oc/ch07", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 7"]]})
```

> [!tabs]
> [[07 Source Notes|Source]] [[07 Simple Notes|Simple]] [[07 Derivations|Proofs]] [[07 Flashcards|Flashcards]] **Questions** [[07 Exam Paper|Paper]] [[07 Definitions|Defs]] [[07 Equations|Eqns]] [[06 Practice Questions|◀ 6]] [[08 Practice Questions|8 ▶]]

# 7 · Practice Questions

> [!lede]
> 21 questions for chapter 7

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 7})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 7-1
> Find the equation of the tangent to $(x - 1)^2 + (y - 2)^2 = 25$ at $(4, 6)$. [4]
>
> > [!mine]- Mark scheme
> > - Gradient of radius from $(1, 2)$ to $(4, 6)$ is $\frac43$ ✓
> > - Tangent gradient $-\frac34$ ✓
> > - $y - 6 = -\frac34(x - 4)$ ✓
> > - $3x + 4y - 36 = 0$ ✓
>
>
> ### Question 7-2
> Why is a tangent perpendicular to the radius? [3]
>
> > [!mine]- Model answer
> > The radius is the shortest distance from the centre to the tangent line, since every other point on the tangent is outside the circle. The shortest distance from a point to a line is along the perpendicular.
>
>
> ### Question 7-3
> Why does substituting a line into a circle tell you whether it is a tangent? [4]
>
> > [!mine]- Model answer
> > Substitution gives a quadratic whose roots are the $x$-coordinates of intersections. A repeated root ($\Delta = 0$) means one point of contact, which is a tangent.
>
>
> ### Question 7-4
> True or false? Parallel lines have gradients that multiply to $-1$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Parallel lines have equal gradients.
>
>
> ### Question 7-5
> True or false? The angle in a semicircle is $90°$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A standard circle theorem.
>
>
> ### Question 7-6
> True or false? $x^2 + y^2 = 10$ has radius 10. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Radius $\sqrt{10}$.
>
>
> ### Question 7-7
> True or false? The centre of $(x - 2)^2 + (y + 3)^2 = 4$ is $(2, -3)$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Read signs carefully.
>
>
> ### Question 7-8
> Find the exact distance between $A(4, 3)$ and $B(8, -1)$. [2]
>
> > [!mine]- Worked answer
> > $AB = \sqrt{(4)^2 + (-4)^2}$
> > $= \sqrt{32} = 4 \sqrt{2}$
> > **Answer: $4 \sqrt{2}$**
>
>
> ### Question 7-9
> Find the equation of the line through $(3, -2)$ and $(-6, 1)$. [3]
>
> > [!mine]- Worked answer
> > $m = \dfrac{1 - (-2)}{-6 - (3)} = - \frac{1}{3}$
> > $y - (-2) = - \frac{1}{3}(x - (3))$
> > $y = - \frac{x}{3} - 1$
> > **Answer: $y = - \frac{x}{3} - 1$**
>
>
> ### Question 7-10
> Find the equation of the perpendicular bisector of $A(-6, 7)$ and $B(-8, 9)$. [4]
>
> > [!mine]- Worked answer
> > Midpoint $(-7, 8)$
> > Gradient $AB = -1$, so the perpendicular gradient is $1$
> > $y = x + 15$
> > **Answer: $y = x + 15$**
>
>
> ### Question 7-11
> The circle $C$ has equation $x^{2} - 14 x + y^{2} + 2 y + 14 = 0$. Find its centre and radius. (Type centre-x, centre-y, radius.) [3]
>
> > [!mine]- Worked answer
> > Complete the square: $(x  - 7)^2 + (y  + 1)^2 = 36$
> > Centre $(7, -1)$, radius $\sqrt{36} = 6$
> > **Answer: $(7, -1),\ r = 6$**
>
>
> ### Question 7-12
> The circle $(x  + 5)^2 + (y  + 0)^2 = 25$ passes through $P(-1, 3)$. Find the equation of the tangent at $P$. [4]
>
> > [!mine]- Worked answer
> > Radius gradient from $(-5, 0)$ to $P$: $\frac{3}{4}$
> > The tangent is perpendicular to the radius.
> > $4 x + 3 y - 5 = 0$
> > **Answer: $4 x + 3 y - 5 = 0$**
>
>
> ### Question 7-13
> Find the equation of the circle with centre $(-5, -4)$ that passes through $(-4, -6)$. [3]
>
> > [!mine]- Worked answer
> > $r^2 = (-4 - (-5))^2 + (-6 - (-4))^2 = 5$
> > $(x  + 5)^2 + (y  + 4)^2 = 5$
> > **Answer: $(x  + 5)^2 + (y  + 4)^2 = 5$**
>
>
> ### Question 7-14
> Find the exact distance between $A(5, 3)$ and $B(5, 4)$. [2]
>
> > [!mine]- Worked answer
> > $AB = \sqrt{(0)^2 + (1)^2}$
> > $= \sqrt{1} = 1$
> > **Answer: $1$**
>
>
> ### Question 7-15
> Find the equation of the line through $(2, -2)$ and $(8, 6)$. [3]
>
> > [!mine]- Worked answer
> > $m = \dfrac{6 - (-2)}{8 - (2)} = \frac{4}{3}$
> > $y - (-2) = \frac{4}{3}(x - (2))$
> > $y = \frac{4 x}{3} - \frac{14}{3}$
> > **Answer: $y = \frac{4 x}{3} - \frac{14}{3}$**
>
>
> ### Question 7-16
> Find the equation of the perpendicular bisector of $A(0, -5)$ and $B(-6, 3)$. [4]
>
> > [!mine]- Worked answer
> > Midpoint $(-3, -1)$
> > Gradient $AB = - \frac{4}{3}$, so the perpendicular gradient is $\frac{3}{4}$
> > $y = \frac{3 x}{4} + \frac{5}{4}$
> > **Answer: $y = \frac{3 x}{4} + \frac{5}{4}$**
>
>
> ### Question 7-17
> The circle $C$ has equation $x^{2} + 8 x + y^{2} + 8 y - 17 = 0$. Find its centre and radius. (Type centre-x, centre-y, radius.) [3]
>
> > [!mine]- Worked answer
> > Complete the square: $(x  + 4)^2 + (y  + 4)^2 = 49$
> > Centre $(-4, -4)$, radius $\sqrt{49} = 7$
> > **Answer: $(-4, -4),\ r = 7$**
>
>
> ### Question 7-18
> The circle $(x  - 1)^2 + (y  + 3)^2 = 25$ passes through $P(1, 2)$. Find the equation of the tangent at $P$. [4]
>
> > [!mine]- Worked answer
> > Radius gradient from $(1, -3)$ to $P$: undefined (vertical)
> > The tangent is perpendicular to the radius.
> > $5 y - 10 = 0$
> > **Answer: $5 y - 10 = 0$**
>
>
> ### Question 7-19
> Find the equation of the circle with centre $(1, -1)$ that passes through $(3, 4)$. [3]
>
> > [!mine]- Worked answer
> > $r^2 = (3 - (1))^2 + (4 - (-1))^2 = 29$
> > $(x  - 1)^2 + (y  + 1)^2 = 29$
> > **Answer: $(x  - 1)^2 + (y  + 1)^2 = 29$**
>
>
> ### Question 7-20
> Find the exact distance between $A(-8, 8)$ and $B(-6, 3)$. [2]
>
> > [!mine]- Worked answer
> > $AB = \sqrt{(2)^2 + (-5)^2}$
> > $= \sqrt{29} = \sqrt{29}$
> > **Answer: $\sqrt{29}$**
>
>
> ### Question 7-21
> Find the equation of the line through $(1, -6)$ and $(-4, 7)$. [3]
>
> > [!mine]- Worked answer
> > $m = \dfrac{7 - (-6)}{-4 - (1)} = - \frac{13}{5}$
> > $y - (-6) = - \frac{13}{5}(x - (1))$
> > $y = - \frac{13 x}{5} - \frac{17}{5}$
> > **Answer: $y = - \frac{13 x}{5} - \frac{17}{5}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
