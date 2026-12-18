---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 54
page: "questions"
tags: ["oc/ch54", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] [[54 Simple Notes|Simple]] [[54 Derivations|Proofs]] [[54 Flashcards|Flashcards]] **Questions** [[54 Exam Paper|Paper]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Practice Questions|◀ 53]] [[55 Practice Questions|55 ▶]]

# 54 · Practice Questions

> [!lede]
> 19 questions for chapter 54

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 54})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 54-1
> Find the Fourier sine series of $f(x) = 1$ on $(0, \pi)$. [4]
>
> > [!mine]- Mark scheme
> > - $b_n = \frac2\pi\int_0^\pi\sin nx\,dx$ ✓
> > - $= \frac{2}{n\pi}(1 - (-1)^n)$ ✓
> > - $b_n = \frac{4}{n\pi}$ for odd $n$, 0 for even ✓
> > - $1 = \frac4\pi\left(\sin x + \frac{\sin3x}{3} + \cdots\right)$ ✓
>
>
> ### Question 54-2
> Why can we find each Fourier coefficient separately? [2]
>
> > [!mine]- Model answer
> > The functions $\sin\frac{n\pi x}{L}$ and $\cos\frac{m\pi x}{L}$ are orthogonal, so integrating $f$ against one of them kills every other term.
>
>
> ### Question 54-3
> Why do high-frequency modes vanish quickly in the heat equation? [2]
>
> > [!mine]- Model answer
> > Mode $n$ decays like $e^{-kn^2t}$, and $n^2$ grows fast, so sharp features smooth out first.
>
>
> ### Question 54-4
> True or false? Every continuous periodic function's Fourier series converges at every point. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** There are continuous counterexamples; piecewise smooth suffices.
>
>
> ### Question 54-5
> True or false? At a jump the Fourier series converges to the average. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Dirichlet's theorem.
>
>
> ### Question 54-6
> True or false? The wave equation's solutions decay in time. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Without damping they oscillate forever.
>
>
> ### Question 54-7
> True or false? Harmonic functions satisfy the maximum principle. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Maxima occur on the boundary.
>
>
> ### Question 54-8
> For $f(x) = |x|$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $a_{3}$. [3]
>
> > [!mine]- Worked answer
> > $a_n = \frac1\pi\int_{-\pi}^{\pi} f\cos nx\,dx$
> > $= - \frac{4}{9 \pi}$
> > **Answer: $- \frac{4}{9 \pi}$**
>
>
> ### Question 54-9
> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^2}$. [4]
>
> > [!mine]- Worked answer
> > Parseval with $f(x) = x$
> > $= \frac{\pi^{2}}{6}$
> > **Answer: $\frac{\pi^{2}}{6}$**
>
>
> ### Question 54-10
> For $u_t = \frac{1}{2}u_{xx}$ on $0 < x < 2$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{2}$ decays like $e^{-\lambda t}$. Find $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Separate variables: $T' = -k(n\pi/L)^2 T$
> > $\lambda = 2 \pi^{2}$
> > **Answer: $2 \pi^{2}$**
>
>
> ### Question 54-11
> Use d'Alembert's formula for $u_{tt} = 16u_{xx}$ with $u(x, 0) = \sin{\left(x \right)}$ and $u_t(x, 0) = 0$ to find $u(2, 0.5)$ (4 s.f.). [3]
>
> > [!mine]- Worked answer
> > $u = \tfrac12[f(x + 4t) + f(x - 4t)]$
> > $= -0.3784$
> > **Answer: $-0.3784$**
>
>
> ### Question 54-12
> For $f(x) = x$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{5}$. [3]
>
> > [!mine]- Worked answer
> > $b_n = \frac1\pi\int_{-\pi}^{\pi} f\sin nx\,dx$
> > $= \frac{2}{5}$
> > **Answer: $\frac{2}{5}$**
>
>
> ### Question 54-13
> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^4}$. [4]
>
> > [!mine]- Worked answer
> > Parseval with $f(x) = x^2$
> > $= \frac{\pi^{4}}{90}$
> > **Answer: $\frac{\pi^{4}}{90}$**
>
>
> ### Question 54-14
> For $u_t = 2u_{xx}$ on $0 < x < 2$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{2}$ decays like $e^{-\lambda t}$. Find $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Separate variables: $T' = -k(n\pi/L)^2 T$
> > $\lambda = 8 \pi^{2}$
> > **Answer: $8 \pi^{2}$**
>
>
> ### Question 54-15
> Use d'Alembert's formula for $u_{tt} = u_{xx}$ with $u(x, 0) = e^{- x^{2}}$ and $u_t(x, 0) = 0$ to find $u(2, 2)$ (4 s.f.). [3]
>
> > [!mine]- Worked answer
> > $u = \tfrac12[f(x + 1t) + f(x - 1t)]$
> > $= 0.5000$
> > **Answer: $0.5000$**
>
>
> ### Question 54-16
> For $f(x) = \operatorname{sgn}(x)$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{1}$. [3]
>
> > [!mine]- Worked answer
> > $b_n = \frac1\pi\int_{-\pi}^{\pi} f\sin nx\,dx$
> > $= \frac{4}{\pi}$
> > **Answer: $\frac{4}{\pi}$**
>
>
> ### Question 54-17
> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^2}$. [4]
>
> > [!mine]- Worked answer
> > Parseval with $f(x) = x$
> > $= \frac{\pi^{2}}{6}$
> > **Answer: $\frac{\pi^{2}}{6}$**
>
>
> ### Question 54-18
> For $u_t = \frac{1}{2}u_{xx}$ on $0 < x < \pi$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{\pi}$ decays like $e^{-\lambda t}$. Find $\lambda$. [3]
>
> > [!mine]- Worked answer
> > Separate variables: $T' = -k(n\pi/L)^2 T$
> > $\lambda = 8$
> > **Answer: $8$**
>
>
> ### Question 54-19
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
