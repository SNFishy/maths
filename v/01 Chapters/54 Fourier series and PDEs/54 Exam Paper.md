---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 54
page: "paper"
paper: "CH54"
marks: 54
type: "paper"
markscheme: "54 Mark Scheme"
chapters: [54]
tags: ["oc/paper", "oc/ch54"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 54"]]})
```

> [!tabs]
> [[54 Source Notes|Source]] [[54 Simple Notes|Simple]] [[54 Derivations|Proofs]] [[54 Flashcards|Flashcards]] [[54 Practice Questions|Questions]] **Paper** [[54 Mark Scheme|Mark scheme]] [[54 Definitions|Defs]] [[54 Equations|Eqns]] [[53 Exam Paper|◀ 53]] [[55 Exam Paper|55 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/54 Fourier series and PDEs/54 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH54 · Chapter paper
> **Chapter 54: Fourier series and PDEs**
> Time allowed: **1 hour** · Total: **54 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - Give non-exact numerical answers to **3 significant figures** unless the question says otherwise. *Exact* means surds, π, e, ln and fractions, not decimals.
> - Typing maths: `3/4`, `sqrt(2)`, `pi`, `e^(2x)`, `ln(3)`, `x^2 - 4x + 1`, `y = 2x + 3`, `x < -1 or x > 4`. Separate several answers with commas: `x = 2, x = -3`. Vectors and points: `(1, -2, 3)`.
> - Put your final answer on the last line of each box.
>
> When you finish, mark it with [[54 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/54 Fourier series and PDEs/54 Exam Paper.md", "code": "CH54", "mins": 60, "qs": [[1, 10], [2, 10], [3, 10], [4, 10], [5, 10], [6, 4]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH54", "paper": "01 Chapters/54 Fourier series and PDEs/54 Exam Paper.md", "marks": 54, "mins": 60, "chapter": 54})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH54", "where": "paper", "marks": 54, "ms": "01 Chapters/54 Fourier series and PDEs/54 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/54 Fourier series and PDEs/54 Exam Paper.md", "ms": "01 Chapters/54 Fourier series and PDEs/54 Mark Scheme.md", "code": "CH54", "marks": 54})
```

<span class="xq">1</span> This question is about **parseval and series sums**.

<span class="xp">(a)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^2}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For $u_t = u_{xx}$ on $0 < x < \pi$ with $u = 0$ at both ends, the mode $\sin\dfrac{3\pi x}{\pi}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For $f(x) = x$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **heat equation**.

<span class="xp">(a)</span> For $u_t = 2u_{xx}$ on $0 < x < 1$ with $u = 0$ at both ends, the mode $\sin\dfrac{4\pi x}{1}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use d'Alembert's formula for $u_{tt} = 9u_{xx}$ with $u(x, 0) = \sin{\left(x \right)}$ and $u_t(x, 0) = 0$ to find $u(0, 2)$ (4 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{1}{n^4}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **fourier coefficients**.

<span class="xp">(a)</span> For $f(x) = |x|$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $a_{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n+1}}{n^2}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For $u_t = u_{xx}$ on $0 < x < \pi$ with $u = 0$ at both ends, the mode $\sin\dfrac{3\pi x}{\pi}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **parseval and series sums**.

<span class="xp">(a)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n+1}}{n^2}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Use d'Alembert's formula for $u_{tt} = 16u_{xx}$ with $u(x, 0) = \sin{\left(x \right)}$ and $u_t(x, 0) = 0$ to find $u(1, 2)$ (4 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> For $u_t = \frac{1}{2}u_{xx}$ on $0 < x < 1$ with $u = 0$ at both ends, the mode $\sin\dfrac{3\pi x}{1}$ decays like $e^{-\lambda t}$. Find $\lambda$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **wave equation**.

<span class="xp">(a)</span> Use d'Alembert's formula for $u_{tt} = 4u_{xx}$ with $u(x, 0) = \frac{1}{x^{2} + 1}$ and $u_t(x, 0) = 0$ to find $u(1, 2)$ (4 s.f.). <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> For $f(x) = x$ on $(-\pi, \pi)$ extended $2\pi$-periodically, find the Fourier coefficient $b_{2}$. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Use Fourier series to find the exact value of $\displaystyle\sum_{n=1}^\infty \frac{(-1)^{n+1}}{n^2}$. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain and interpret**. Write in full sentences.

<span class="xp">(a)</span> Explain what the Fourier series of the square wave converges to at $x = 0$, and describe the Gibbs phenomenon. <span class="xm">[4]</span>

> [!answerlines|4]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
