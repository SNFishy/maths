---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 33
page: "questions"
tags: ["oc/ch33", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] **Questions** [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Practice Questions|◀ 32]] [[34 Practice Questions|34 ▶]]

# 33 · Practice Questions

> [!lede]
> 16 questions for chapter 33

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 9 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 33})
```

> [!list]- Show all 16 questions as one long list (for searching or printing)
> ### Question 33-1
> Find the area of one petal of $r = \sin2\theta$. [4]
>
> > [!mine]- Mark scheme
> > - one petal for $0 \le \theta \le \frac\pi2$ ✓
> > - $\frac12\int_0^{\pi/2}\sin^22\theta\,d\theta$ ✓
> > - $= \frac14\int_0^{\pi/2}(1 - \cos4\theta)d\theta$ ✓
> > - $= \frac\pi8$ ✓
>
>
> ### Question 33-2
> Why is the polar area element $\frac12r^2d\theta$? [2]
>
> > [!mine]- Model answer
> > A thin slice is nearly a sector of radius $r$ and angle $d\theta$, whose area is $\frac12r^2d\theta$.
>
>
> ### Question 33-3
> Why does the curve meet the pole tangentially along $\theta = \alpha$ when $r(\alpha) = 0$? [2]
>
> > [!mine]- Model answer
> > Near the pole the points lie at angle close to $\alpha$, so the curve approaches the pole along that direction.
>
>
> ### Question 33-4
> True or false? $\theta = \frac\pi4$ is a circle. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is a half-line.
>
>
> ### Question 33-5
> True or false? $r = \theta$ is a spiral. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $r$ grows with $\theta$.
>
>
> ### Question 33-6
> True or false? Polar area uses $\int r\,d\theta$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It uses $\frac12\int r^2d\theta$.
>
>
> ### Question 33-7
> True or false? $(r, \theta)$ and $(r, \theta + 2\pi)$ are the same point. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** A full turn.
>
>
> ### Question 33-8
> Convert the polar point $\left(7, \frac{3 \pi}{4}\right)$ to Cartesian coordinates. [2]
>
> > [!mine]- Worked answer
> > $x = r\cos\theta$, $y = r\sin\theta$
> > $(- \frac{7 \sqrt{2}}{2}, \frac{7 \sqrt{2}}{2})$
> > **Answer: $(- \frac{7 \sqrt{2}}{2}, \frac{7 \sqrt{2}}{2})$**
>
>
> ### Question 33-9
> Find the area enclosed by the curve $r = 3 \sin{\left(2 \theta \right)}$ for $0 \le \theta \le \frac{\pi}{2}$. [4]
>
> > [!mine]- Worked answer
> > $A = \tfrac12\displaystyle\int r^2\,d\theta$
> > $= \frac{9 \pi}{8}$
> > **Answer: $\frac{9 \pi}{8}$**
>
>
> ### Question 33-10
> Find the Cartesian equation of $r\sin\theta = 4$. [1]
>
> > [!mine]- Worked answer
> > $y = r\sin\theta$
> > $y = 4$
> > **Answer: $y = 4$**
>
>
> ### Question 33-11
> Convert the polar point $\left(5, \frac{2 \pi}{3}\right)$ to Cartesian coordinates. [2]
>
> > [!mine]- Worked answer
> > $x = r\cos\theta$, $y = r\sin\theta$
> > $(- \frac{5}{2}, \frac{5 \sqrt{3}}{2})$
> > **Answer: $(- \frac{5}{2}, \frac{5 \sqrt{3}}{2})$**
>
>
> ### Question 33-12
> Find the area enclosed by the curve $r = 5 \sin{\left(2 \theta \right)}$ for $0 \le \theta \le \frac{\pi}{2}$. [4]
>
> > [!mine]- Worked answer
> > $A = \tfrac12\displaystyle\int r^2\,d\theta$
> > $= \frac{25 \pi}{8}$
> > **Answer: $\frac{25 \pi}{8}$**
>
>
> ### Question 33-13
> Find the Cartesian equation of $r\sin\theta = 6$. [1]
>
> > [!mine]- Worked answer
> > $y = r\sin\theta$
> > $y = 6$
> > **Answer: $y = 6$**
>
>
> ### Question 33-14
> Convert the polar point $\left(7, \pi\right)$ to Cartesian coordinates. [2]
>
> > [!mine]- Worked answer
> > $x = r\cos\theta$, $y = r\sin\theta$
> > $(-7, 0)$
> > **Answer: $(-7, 0)$**
>
>
> ### Question 33-15
> Find the area enclosed by the curve $r = \sin{\left(2 \theta \right)}$ for $0 \le \theta \le \frac{\pi}{2}$. [4]
>
> > [!mine]- Worked answer
> > $A = \tfrac12\displaystyle\int r^2\,d\theta$
> > $= \frac{\pi}{8}$
> > **Answer: $\frac{\pi}{8}$**
>
>
> ### Question 33-16
> Find the Cartesian equation of $r = 12\cos\theta$. [2]
>
> > [!mine]- Worked answer
> > Multiply by $r$: $r^2 = 12r\cos\theta$
> > $x^{2} + y^{2} = 12x$
> > **Answer: $x^{2} - 12 x + y^{2} = 0$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
