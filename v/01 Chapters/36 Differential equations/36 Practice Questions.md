---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 36
page: "questions"
tags: ["oc/ch36", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 36"]]})
```

> [!tabs]
> [[36 Source Notes|Source]] [[36 Simple Notes|Simple]] [[36 Derivations|Proofs]] [[36 Flashcards|Flashcards]] **Questions** [[36 Exam Paper|Paper]] [[36 Definitions|Defs]] [[36 Equations|Eqns]] [[35 Practice Questions|◀ 35]] [[37 Practice Questions|37 ▶]]

# 36 · Practice Questions

> [!lede]
> 12 questions for chapter 36

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 36})
```

> [!list]- Show all 12 questions as one long list (for searching or printing)
> ### Question 36-1
> Solve $\dfrac{dy}{dx} + 3 y = 2$ with $y = 0$ when $x = 0$. [5]
>
> > [!mine]- Worked answer
> > Integrating factor $e^{3x}$
> > $\dfrac{d}{dx}(ye^{3x}) = 2e^{3x}$
> > $y = \frac{2}{3} - \frac{2 e^{- 3 x}}{3}$
> > **Answer: $y = \frac{2}{3} - \frac{2 e^{- 3 x}}{3}$**
>
>
> ### Question 36-2
> Solve $\dfrac{d^2y}{dx^2}  + 4\dfrac{dy}{dx}  + 4y = 0$ given $y(0) = 1$ and $y'(0) = 2$. [6]
>
> > [!mine]- Worked answer
> > Auxiliary equation $m^2  + 4m  + 4 = 0$
> > General solution $y = (A + Bx)e^{-2x}$
> > Use the initial conditions: $y = \left(4 x + 1\right) e^{- 2 x}$
> > **Answer: $y = \left(4 x + 1\right) e^{- 2 x}$**
>
>
> ### Question 36-3
> A particle moves with $\ddot x = -0.25x$ and amplitude $5$ m. Find its period (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $\omega = 0.5$
> > $T = \dfrac{2\pi}{\omega}$
> > $= 12.6$
> > **Answer: $12.6$**
>
>
> ### Question 36-4
> Find a particular integral of $y'' + y' + y = e^{2 x}$. [4]
>
> > [!mine]- Worked answer
> > Try the same form as the right-hand side.
> > Substitute and compare coefficients.
> > $y = \frac{e^{2 x}}{7}$
> > **Answer: $y = \frac{e^{2 x}}{7}$**
>
>
> ### Question 36-5
> Solve $\dfrac{dy}{dx} + y = 2$ with $y = 1$ when $x = 0$. [5]
>
> > [!mine]- Worked answer
> > Integrating factor $e^{1x}$
> > $\dfrac{d}{dx}(ye^{1x}) = 2e^{1x}$
> > $y = 2 - e^{- x}$
> > **Answer: $y = 2 - e^{- x}$**
>
>
> ### Question 36-6
> Solve $\dfrac{d^2y}{dx^2}  - 2\dfrac{dy}{dx}  + 1y = 0$ given $y(0) = -2$ and $y'(0) = 0$. [6]
>
> > [!mine]- Worked answer
> > Auxiliary equation $m^2  - 2m  + 1 = 0$
> > General solution $y = (A + Bx)e^{1x}$
> > Use the initial conditions: $y = \left(2 x - 2\right) e^{x}$
> > **Answer: $y = \left(2 x - 2\right) e^{x}$**
>
>
> ### Question 36-7
> A particle moves with $\ddot x = -16x$ and amplitude $8$ m. Find its period (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $\omega = 4$
> > $T = \dfrac{2\pi}{\omega}$
> > $= 1.57$
> > **Answer: $1.57$**
>
>
> ### Question 36-8
> Find a particular integral of $y'' + y' + 5 y = x + 2$. [4]
>
> > [!mine]- Worked answer
> > Try the same form as the right-hand side.
> > Substitute and compare coefficients.
> > $y = \frac{x}{5} + \frac{9}{25}$
> > **Answer: $y = \frac{x}{5} + \frac{9}{25}$**
>
>
> ### Question 36-9
> Solve $\dfrac{dy}{dx} + 4 y = 5$ with $y = 2$ when $x = 0$. [5]
>
> > [!mine]- Worked answer
> > Integrating factor $e^{4x}$
> > $\dfrac{d}{dx}(ye^{4x}) = 5e^{4x}$
> > $y = \frac{5}{4} + \frac{3 e^{- 4 x}}{4}$
> > **Answer: $y = \frac{5}{4} + \frac{3 e^{- 4 x}}{4}$**
>
>
> ### Question 36-10
> Solve $\dfrac{d^2y}{dx^2}  - 2\dfrac{dy}{dx}  + 1y = 0$ given $y(0) = 1$ and $y'(0) = 1$. [6]
>
> > [!mine]- Worked answer
> > Auxiliary equation $m^2  - 2m  + 1 = 0$
> > General solution $y = (A + Bx)e^{1x}$
> > Use the initial conditions: $y = e^{x}$
> > **Answer: $y = e^{x}$**
>
>
> ### Question 36-11
> A particle moves with $\ddot x = -x$ and amplitude $1$ m. Find its period (3 s.f.). [2]
>
> > [!mine]- Worked answer
> > $\omega = 1$
> > $T = \dfrac{2\pi}{\omega}$
> > $= 6.28$
> > **Answer: $6.28$**
>
>
> ### Question 36-12
> Find a particular integral of $y'' + y' + y = 3$. [4]
>
> > [!mine]- Worked answer
> > Try the same form as the right-hand side.
> > Substitute and compare coefficients.
> > $y = 3$
> > **Answer: $y = 3$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
