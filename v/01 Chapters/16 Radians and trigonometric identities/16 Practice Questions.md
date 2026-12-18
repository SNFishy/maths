---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 16
page: "questions"
tags: ["oc/ch16", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] **Questions** [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Practice Questions|◀ 15]] [[17 Practice Questions|17 ▶]]

# 16 · Practice Questions

> [!lede]
> 21 questions for chapter 16

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 16})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 16-1
> Express $\sin x + \sqrt3\cos x$ in the form $R\sin(x + \alpha)$ and state its maximum. [3]
>
> > [!mine]- Mark scheme
> > - $R = 2$ ✓
> > - $\alpha = \frac\pi3$ ✓
> > - maximum 2 ✓
>
>
> ### Question 16-2
> Why must calculus with trig use radians? [2]
>
> > [!mine]- Model answer
> > $\frac{d}{dx}\sin x = \cos x$ relies on $\frac{\sin h}{h} \to 1$, which is only true when $h$ is in radians.
>
>
> ### Question 16-3
> Why is the maximum of $a\sin x + b\cos x$ equal to $\sqrt{a^2 + b^2}$? [2]
>
> > [!mine]- Model answer
> > It equals $R\sin(x + \alpha)$ and $\sin$ has maximum 1.
>
>
> ### Question 16-4
> True or false? $\cos 2A = 1 - 2\cos^2A$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is $1 - 2\sin^2A$ or $2\cos^2A - 1$.
>
>
> ### Question 16-5
> True or false? $\sec x$ is undefined at $x = \frac\pi2$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\cos\frac\pi2 = 0$.
>
>
> ### Question 16-6
> True or false? $\arccos$ has range $[0, \pi]$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Restricted to make it a function.
>
>
> ### Question 16-7
> True or false? $\tan(A + B) = \tan A + \tan B$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Divide by $1 - \tan A\tan B$.
>
>
> ### Question 16-8
> A sector has radius $7$ cm and angle $0.6$ radians. Find its area. [2]
>
> > [!mine]- Worked answer
> > $A = \tfrac12 r^2\theta$
> > $= 14.7$
> > **Answer: $14.7$**
>
>
> ### Question 16-9
> Convert $30°$ to radians, as an exact multiple of $\pi$. [1]
>
> > [!mine]- Worked answer
> > $\times\dfrac{\pi}{180}$
> > $= \frac{\pi}{6}$
> > **Answer: $\frac{\pi}{6}$**
>
>
> ### Question 16-10
> Solve $\cos\,x = \frac{1}{2}$ for $0 \le x < 2\pi$, giving exact answers. [3]
>
> > [!mine]- Worked answer
> > Principal value $\frac{\pi}{3}$
> > $x = \frac{\pi}{3}, \frac{5 \pi}{3}$
> > **Answer: $\frac{\pi}{3}, \frac{5 \pi}{3}$**
>
>
> ### Question 16-11
> Use a compound angle formula to find the exact value of $\cos(45° + 30°)$. [3]
>
> > [!mine]- Worked answer
> > $\cos(A + B) = \cos A\cos B - \sin A\sin B$
> > $= \frac{- \sqrt{2} + \sqrt{6}}{4}$
> > **Answer: $\frac{- \sqrt{2} + \sqrt{6}}{4}$**
>
>
> ### Question 16-12
> Express $3\cos x + 8\sin x$ in the form $R\cos(x - \alpha)$ with $R > 0$ and $0° < \alpha < 90°$. Type $R$, then $\alpha$ in degrees to 1 d.p. [4]
>
> > [!mine]- Worked answer
> > $R\cos\alpha = 3$, $R\sin\alpha = 8$
> > $R = \sqrt{3^2 + 8^2} = \sqrt{73}$
> > $\tan\alpha = \dfrac{8}{3}$, so $\alpha = 69.4°$
> > **Answer: $R = \sqrt{73},\ \alpha = 69.4°$**
>
>
> ### Question 16-13
> $x$ is acute and $\sin x = \frac{8}{17}$. Find the exact value of $\cos 2x$. [2]
>
> > [!mine]- Worked answer
> > $\cos 2x = 1 - 2\sin^2 x$
> > $= \frac{161}{289}$
> > **Answer: $\frac{161}{289}$**
>
>
> ### Question 16-14
> Use small angle approximations to find the limit of $\dfrac{1 - \cos 2x}{x\sin 4x}$ as $x \to 0$. [3]
>
> > [!mine]- Worked answer
> > $\cos 2x \approx 1 - \dfrac{(2x)^2}{2}$ and $\sin 4x \approx 4x$
> > $\dfrac{4x^2/2}{4x^2} = \frac{1}{2}$
> > **Answer: $\frac{1}{2}$**
>
>
> ### Question 16-15
> A sector has radius $20$ cm and angle $2.5$ radians. Find its area. [2]
>
> > [!mine]- Worked answer
> > $A = \tfrac12 r^2\theta$
> > $= 500$
> > **Answer: $500$**
>
>
> ### Question 16-16
> Convert $330°$ to radians, as an exact multiple of $\pi$. [1]
>
> > [!mine]- Worked answer
> > $\times\dfrac{\pi}{180}$
> > $= \frac{11 \pi}{6}$
> > **Answer: $\frac{11 \pi}{6}$**
>
>
> ### Question 16-17
> Solve $\sin\,x = \frac{\sqrt{2}}{2}$ for $0 \le x < 2\pi$, giving exact answers. [3]
>
> > [!mine]- Worked answer
> > Principal value $\frac{\pi}{4}$
> > $x = \frac{\pi}{4}, \frac{3 \pi}{4}$
> > **Answer: $\frac{\pi}{4}, \frac{3 \pi}{4}$**
>
>
> ### Question 16-18
> Use a compound angle formula to find the exact value of $\cos(135° + 30°)$. [3]
>
> > [!mine]- Worked answer
> > $\cos(A + B) = \cos A\cos B - \sin A\sin B$
> > $= \frac{- \sqrt{6} - \sqrt{2}}{4}$
> > **Answer: $\frac{- \sqrt{6} - \sqrt{2}}{4}$**
>
>
> ### Question 16-19
> Express $2\cos x + 8\sin x$ in the form $R\cos(x - \alpha)$ with $R > 0$ and $0° < \alpha < 90°$. Type $R$, then $\alpha$ in degrees to 1 d.p. [4]
>
> > [!mine]- Worked answer
> > $R\cos\alpha = 2$, $R\sin\alpha = 8$
> > $R = \sqrt{2^2 + 8^2} = 2 \sqrt{17}$
> > $\tan\alpha = \dfrac{8}{2}$, so $\alpha = 76.0°$
> > **Answer: $R = 2 \sqrt{17},\ \alpha = 76.0°$**
>
>
> ### Question 16-20
> $x$ is acute and $\sin x = \frac{2}{3}$. Find the exact value of $\sin 2x$. [2]
>
> > [!mine]- Worked answer
> > $\cos x = \sqrt{1 - \frac{4}{9}} = \frac{\sqrt{5}}{3}$
> > $= \frac{4 \sqrt{5}}{9}$
> > **Answer: $\frac{4 \sqrt{5}}{9}$**
>
>
> ### Question 16-21
> Use small angle approximations to find the limit of $\dfrac{1 - \cos x}{x\sin 4x}$ as $x \to 0$. [3]
>
> > [!mine]- Worked answer
> > $\cos 1x \approx 1 - \dfrac{(1x)^2}{2}$ and $\sin 4x \approx 4x$
> > $\dfrac{1x^2/2}{4x^2} = \frac{1}{8}$
> > **Answer: $\frac{1}{8}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
