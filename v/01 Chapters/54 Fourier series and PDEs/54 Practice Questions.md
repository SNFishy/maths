---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 54
page: "questions"
tags: ["oc/ch54", "oc/questions"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] [[54 Simple Notes|Simple]] [[54 Derivations|Proofs]] [[54 Flashcards|Flashcards]] **Questions** [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Practice Questions|◀ 53]] [[55 Practice Questions|55 ▶]]

# 54 · Practice Questions

> [!lede]
> 12 questions for chapter 54

> [!about]- How this page works
> 0 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 54})
```

> [!list]- Show all 12 questions as one long list (for searching or printing)
> ### Question 54-1
> For $f(x) = |x|$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $a_{3}$. [3]
>
> > [!mine]- Worked answer
> > $a_n = \frac1\pi\int_{-\pi}^{\pi} f\cos nx\,dx$
> > $= - \frac{4}{9 \pi}$
> > **Answer: $- \frac{4}{9 \pi}$**
>
>
> ### Question 54-2
> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^2}$. [4]
>
> > [!mine]- Worked answer
> > Parseval with $f(x) = x$
> > $= \frac{\pi^{2}}{6}$
> > **Answer: $\frac{\pi^{2}}{6}$**
>
>
> ### Question 54-3
> For $u_t = \frac{1}{2}u_{xx}$ on $0 < x < 2$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{2}$ decays like $e^{-\lambda t}$. Find $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Separate variables: $T' = -k(n\pi/L)^2 T$
> > $\lambda = 2 \pi^{2}$
> > **Answer: $2 \pi^{2}$**
>
>
> ### Question 54-4
> Use d'Alembert's formula for $u_{tt} = 16u_{xx}$ with $u(x, 0) = \sin{\left(x \right)}$ and $u_t(x, 0) = 0$ to find $u(2, 0.5)$ (4 s.f.). [3]
>
> > [!mine]- Worked answer
> > $u = \tfrac12[f(x + 4t) + f(x - 4t)]$
> > $= -0.3784$
> > **Answer: $-0.3784$**
>
>
> ### Question 54-5
> For $f(x) = x$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{5}$. [3]
>
> > [!mine]- Worked answer
> > $b_n = \frac1\pi\int_{-\pi}^{\pi} f\sin nx\,dx$
> > $= \frac{2}{5}$
> > **Answer: $\frac{2}{5}$**
>
>
> ### Question 54-6
> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^4}$. [4]
>
> > [!mine]- Worked answer
> > Parseval with $f(x) = x^2$
> > $= \frac{\pi^{4}}{90}$
> > **Answer: $\frac{\pi^{4}}{90}$**
>
>
> ### Question 54-7
> For $u_t = 2u_{xx}$ on $0 < x < 2$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{2}$ decays like $e^{-\lambda t}$. Find $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Separate variables: $T' = -k(n\pi/L)^2 T$
> > $\lambda = 8 \pi^{2}$
> > **Answer: $8 \pi^{2}$**
>
>
> ### Question 54-8
> Use d'Alembert's formula for $u_{tt} = u_{xx}$ with $u(x, 0) = e^{- x^{2}}$ and $u_t(x, 0) = 0$ to find $u(2, 2)$ (4 s.f.). [3]
>
> > [!mine]- Worked answer
> > $u = \tfrac12[f(x + 1t) + f(x - 1t)]$
> > $= 0.5000$
> > **Answer: $0.5000$**
>
>
> ### Question 54-9
> For $f(x) = \operatorname{sgn}(x)$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{1}$. [3]
>
> > [!mine]- Worked answer
> > $b_n = \frac1\pi\int_{-\pi}^{\pi} f\sin nx\,dx$
> > $= \frac{4}{\pi}$
> > **Answer: $\frac{4}{\pi}$**
>
>
> ### Question 54-10
> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^2}$. [4]
>
> > [!mine]- Worked answer
> > Parseval with $f(x) = x$
> > $= \frac{\pi^{2}}{6}$
> > **Answer: $\frac{\pi^{2}}{6}$**
>
>
> ### Question 54-11
> For $u_t = \frac{1}{2}u_{xx}$ on $0 < x < \pi$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{\pi}$ decays like $e^{-\lambda t}$. Find $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Separate variables: $T' = -k(n\pi/L)^2 T$
> > $\lambda = 8$
> > **Answer: $8$**
>
>
> ### Question 54-12
> Use d'Alembert's formula for $u_{tt} = 16u_{xx}$ with $u(x, 0) = \frac{1}{x^{2} + 1}$ and $u_t(x, 0) = 0$ to find $u(0, 0.5)$ (4 s.f.). [3]
>
> > [!mine]- Worked answer
> > $u = \tfrac12[f(x + 4t) + f(x - 4t)]$
> > $= 0.2$
> > **Answer: $0.2$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
