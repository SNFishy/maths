---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 44
page: "questions"
tags: ["oc/ch44", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 44"]]})
```

> [!tabs]
> [[44 Source Notes|Source]] [[44 Simple Notes|Simple]] [[44 Derivations|Proofs]] [[44 Flashcards|Flashcards]] **Questions** [[44 Exam Paper|Paper]] [[44 Definitions|Defs]] [[44 Equations|Eqns]] [[43 Practice Questions|◀ 43]] [[45 Practice Questions|45 ▶]]

# 44 · Practice Questions

> [!lede]
> 12 questions for chapter 44

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 44})
```

> [!list]- Show all 12 questions as one long list (for searching or printing)
> ### Question 44-1
> Solve $y' + \dfrac{y}{x} = 4x$ for $x > 0$ with $y(1) = 4$. [4]
>
> > [!mine]- Worked answer
> > Integrating factor $x$
> > $(xy)' = 4x^2$
> > $y = \frac{4 \left(x^{3} + 2\right)}{3 x}$
> > **Answer: $y = \frac{4 \left(x^{3} + 2\right)}{3 x}$**
>
>
> ### Question 44-2
> Use Euler's method with step $h = 0.1$ to estimate $y(0.2)$ for $y' = x^{2} - y$, $y(0) = 2$. Give 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $y_{n+1} = y_n + h f(x_n, y_n)$
> > After 2 steps: $1.6210$
> > **Answer: $1.6210$**
>
>
> ### Question 44-3
> Find the particular solution of $y''  - 3y'  + 2y = 8$ that is constant. [2]
>
> > [!mine]- Worked answer
> > Try $y = k$: $2k = 8$
> > General solution $y = Ae^{2x} + Be^{1x} + 4$
> > **Answer: $y = 4$**
>
>
> ### Question 44-4
> By Newton's law of cooling, $\dfrac{dT}{dt} = -k(T - 23)$. A drink cools from $93$°C to $66$°C in $9$ minutes. How long from the start until it reaches $33$°C? (3 s.f.) [4]
>
> > [!mine]- Worked answer
> > $T = 23 + 70e^{-kt}$
> > $k = 0.05414$
> > $t = 35.9$ min
> > **Answer: $35.9$**
>
>
> ### Question 44-5
> Solve $y' + \dfrac{y}{x} = 4x$ for $x > 0$ with $y(1) = 1$. [4]
>
> > [!mine]- Worked answer
> > Integrating factor $x$
> > $(xy)' = 4x^2$
> > $y = \frac{4 x^{3} - 1}{3 x}$
> > **Answer: $y = \frac{4 x^{3} - 1}{3 x}$**
>
>
> ### Question 44-6
> Use Euler's method with step $h = 0.2$ to estimate $y(0.4)$ for $y' = x y$, $y(0) = 2$. Give 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $y_{n+1} = y_n + h f(x_n, y_n)$
> > After 2 steps: $2.0800$
> > **Answer: $2.0800$**
>
>
> ### Question 44-7
> Find the particular solution of $y''  - y'  - 6y = 7$ that is constant. [2]
>
> > [!mine]- Worked answer
> > Try $y = k$: $-6k = 7$
> > General solution $y = Ae^{3x} + Be^{-2x} + - \frac{7}{6}$
> > **Answer: $y = - \frac{7}{6}$**
>
>
> ### Question 44-8
> By Newton's law of cooling, $\dfrac{dT}{dt} = -k(T - 17)$. A drink cools from $84$°C to $52$°C in $16$ minutes. How long from the start until it reaches $22$°C? (3 s.f.) [4]
>
> > [!mine]- Worked answer
> > $T = 17 + 67e^{-kt}$
> > $k = 0.04058$
> > $t = 63.9$ min
> > **Answer: $63.9$**
>
>
> ### Question 44-9
> Solve $y' + \dfrac{y}{x} = 4x$ for $x > 0$ with $y(1) = 4$. [4]
>
> > [!mine]- Worked answer
> > Integrating factor $x$
> > $(xy)' = 4x^2$
> > $y = \frac{4 \left(x^{3} + 2\right)}{3 x}$
> > **Answer: $y = \frac{4 \left(x^{3} + 2\right)}{3 x}$**
>
>
> ### Question 44-10
> Use Euler's method with step $h = 0.5$ to estimate $y(1)$ for $y' = x + 2 y$, $y(0) = 2$. Give 4 d.p. [3]
>
> > [!mine]- Worked answer
> > $y_{n+1} = y_n + h f(x_n, y_n)$
> > After 2 steps: $8.2500$
> > **Answer: $8.2500$**
>
>
> ### Question 44-11
> Find the particular solution of $y''  + 2y'  - 3y = 6$ that is constant. [2]
>
> > [!mine]- Worked answer
> > Try $y = k$: $-3k = 6$
> > General solution $y = Ae^{-3x} + Be^{1x} + -2$
> > **Answer: $y = -2$**
>
>
> ### Question 44-12
> By Newton's law of cooling, $\dfrac{dT}{dt} = -k(T - 20)$. A drink cools from $95$°C to $45$°C in $12$ minutes. How long from the start until it reaches $32$°C? (3 s.f.) [4]
>
> > [!mine]- Worked answer
> > $T = 20 + 75e^{-kt}$
> > $k = 0.09155$
> > $t = 20.0$ min
> > **Answer: $20.0$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
