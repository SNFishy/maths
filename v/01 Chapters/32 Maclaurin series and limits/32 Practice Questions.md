---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 32
page: "questions"
tags: ["oc/ch32", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> [[32 Source Notes|Source]] [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] **Questions** [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Practice Questions|◀ 31]] [[33 Practice Questions|33 ▶]]

# 32 · Practice Questions

> [!lede]
> 16 questions for chapter 32

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 9 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 32})
```

> [!list]- Show all 16 questions as one long list (for searching or printing)
> ### Question 32-1
> Find the Maclaurin series of $\ln(1 + 2x)$ up to $x^3$ and state its validity. [3]
>
> > [!mine]- Mark scheme
> > - $2x - \frac{(2x)^2}{2} + \frac{(2x)^3}{3}$ ✓
> > - $2x - 2x^2 + \frac83x^3$ ✓
> > - $-\frac12 < x \le \frac12$ ✓
>
>
> ### Question 32-2
> Why does $\sin x$ have only odd powers in its series? [2]
>
> > [!mine]- Model answer
> > $\sin$ is an odd function, $\sin(-x) = -\sin x$, so even-power terms (which are unchanged by $x \to -x$) must vanish.
>
>
> ### Question 32-3
> Why does the series for $\ln(1 + x)$ stop working at $x = 2$? [3]
>
> > [!mine]- Model answer
> > The terms $\frac{x^r}{r}$ grow without bound when $|x| > 1$, so the series diverges outside its interval of convergence.
>
>
> ### Question 32-4
> True or false? Every function has a Maclaurin series. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** E.g. $\ln x$ is undefined at 0.
>
>
> ### Question 32-5
> True or false? The Maclaurin series for $e^x$ converges for all real $x$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The factorial dominates.
>
>
> ### Question 32-6
> True or false? $\cos x \approx 1 - \frac{x^2}{2}$ for small $x$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** First two terms.
>
>
> ### Question 32-7
> True or false? $\int_0^1\frac{dx}{x}$ converges. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\ln x \to -\infty$ as $x \to 0^+$.
>
>
> ### Question 32-8
> Find the Maclaurin series of $\ln{\left(1 - x \right)}$ up to and including the $x^3$ term. [4]
>
> > [!mine]- Worked answer
> > $f(x) = f(0) + f'(0)x + \dfrac{f''(0)}{2!}x^2 + \dfrac{f'''(0)}{3!}x^3 + \cdots$
> > $= - x - \frac{x^{2}}{2} - \frac{x^{3}}{3}$
> > **Answer: $- x - \frac{x^{2}}{2} - \frac{x^{3}}{3}$**
>
>
> ### Question 32-9
> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{\ln{\left(x + 1 \right)}}{x}$. [3]
>
> > [!mine]- Worked answer
> > Replace each function by its series and cancel the lowest power of $x$.
> > $= 1$
> > **Answer: $1$**
>
>
> ### Question 32-10
> For which values of $x$ is the Maclaurin series of $\dfrac{1}{1 - 5x}$ valid? Type the inequality. [2]
>
> > [!mine]- Worked answer
> > Geometric series: valid for $|u| < 1$
> > with $u = 5x$.
> > **Answer: $|x| < \frac{1}{5}$**
>
>
> ### Question 32-11
> Find the Maclaurin series of $e^{x} \sin{\left(x \right)}$ up to and including the $x^3$ term. [4]
>
> > [!mine]- Worked answer
> > $f(x) = f(0) + f'(0)x + \dfrac{f''(0)}{2!}x^2 + \dfrac{f'''(0)}{3!}x^3 + \cdots$
> > $= x + x^{2} + \frac{x^{3}}{3}$
> > **Answer: $x + x^{2} + \frac{x^{3}}{3}$**
>
>
> ### Question 32-12
> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{1 - \cos{\left(2 x \right)}}{x^{2}}$. [3]
>
> > [!mine]- Worked answer
> > Replace each function by its series and cancel the lowest power of $x$.
> > $= 2$
> > **Answer: $2$**
>
>
> ### Question 32-13
> For which values of $x$ is the Maclaurin series of $\dfrac{1}{1 - 3x}$ valid? Type the inequality. [2]
>
> > [!mine]- Worked answer
> > Geometric series: valid for $|u| < 1$
> > with $u = 3x$.
> > **Answer: $|x| < \frac{1}{3}$**
>
>
> ### Question 32-14
> Find the Maclaurin series of $\cos{\left(x \right)}$ up to and including the $x^3$ term. [4]
>
> > [!mine]- Worked answer
> > $f(x) = f(0) + f'(0)x + \dfrac{f''(0)}{2!}x^2 + \dfrac{f'''(0)}{3!}x^3 + \cdots$
> > $= 1 - \frac{x^{2}}{2}$
> > **Answer: $1 - \frac{x^{2}}{2}$**
>
>
> ### Question 32-15
> Use Maclaurin series to find $\displaystyle\lim_{x \to 0} \frac{e^{x} - 1}{\sin{\left(3 x \right)}}$. [3]
>
> > [!mine]- Worked answer
> > Replace each function by its series and cancel the lowest power of $x$.
> > $= \frac{1}{3}$
> > **Answer: $\frac{1}{3}$**
>
>
> ### Question 32-16
> For which values of $x$ is the Maclaurin series of $\ln(1 + 5x)$ valid? Type the inequality. [2]
>
> > [!mine]- Worked answer
> > $\ln(1 + u)$ is valid for $-1 < u \le 1$
> > with $u = 5x$.
> > **Answer: $-\frac{1}{5} < x \le \frac{1}{5}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
