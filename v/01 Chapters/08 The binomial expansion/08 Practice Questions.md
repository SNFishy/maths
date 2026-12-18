---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 8
page: "questions"
tags: ["oc/ch08", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 8"]]})
```

> [!tabs]
> [[08 Source Notes|Source]] [[08 Simple Notes|Simple]] [[08 Derivations|Proofs]] [[08 Flashcards|Flashcards]] **Questions** [[08 Exam Paper|Paper]] [[08 Definitions|Defs]] [[08 Equations|Eqns]] [[07 Practice Questions|◀ 7]] [[09 Practice Questions|9 ▶]]

# 8 · Practice Questions

> [!lede]
> 19 questions for chapter 8

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 8})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 8-1
> Use the first three terms of $(1 + x)^8$ to estimate $1.01^8$. [3]
>
> > [!mine]- Mark scheme
> > - $(1 + x)^8 \approx 1 + 8x + 28x^2$ ✓
> > - $x = 0.01$ ✓
> > - $1 + 0.08 + 0.0028 = 1.0828$ ✓
>
>
> ### Question 8-2
> Why is $\binom nr$ the coefficient of $a^{n-r}b^r$? [3]
>
> > [!mine]- Model answer
> > Expanding $n$ brackets, each term picks $a$ or $b$ from every bracket. The terms with $r$ $b$'s correspond to choosing which $r$ brackets give $b$, and there are $\binom nr$ ways.
>
>
> ### Question 8-3
> Why does the approximation $(1 + x)^n \approx 1 + nx$ need $x$ small? [3]
>
> > [!mine]- Model answer
> > The later terms contain $x^2, x^3, \ldots$, which are tiny when $x$ is small, so dropping them changes the value very little.
>
>
> ### Question 8-4
> True or false? $\binom{10}{3} = \binom{10}{7}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Choosing 3 to take is the same as choosing 7 to leave.
>
>
> ### Question 8-5
> True or false? $(1 + x)^4 = 1 + 4x + 4x^2 + 4x^3 + x^4$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Coefficients are 1, 4, 6, 4, 1.
>
>
> ### Question 8-6
> True or false? The sum of the coefficients of $(1 + x)^n$ is $2^n$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Put $x = 1$.
>
>
> ### Question 8-7
> True or false? $0! = 0$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $0! = 1$.
>
>
> ### Question 8-8
> Evaluate $\dbinom{8}{3}$. [1]
>
> > [!mine]- Worked answer
> > $\dfrac{8!}{3!\,5!} = 56$
> > **Answer: $56$**
>
>
> ### Question 8-9
> Find the coefficient of $x^{4}$ in the expansion of $(2 + x)^{8}$. [3]
>
> > [!mine]- Worked answer
> > The term is $\dbinom{8}{4}(2)^{4}(1x)^{4}$
> > $= 70 \times 16 \times 1$
> > $= 1120$
> > **Answer: $1120$**
>
>
> ### Question 8-10
> Find the first three terms, in ascending powers of $x$, of $(3 - x)^{9}$. [3]
>
> > [!mine]- Worked answer
> > $(3)^{9} + \dbinom{9}{1}(3)^{8}(-1x) + \dbinom{9}{2}(3)^{7}(-1x)^2$
> > $= 19683 - 59049 x + 78732 x^{2}$
> > **Answer: $19683 - 59049 x + 78732 x^{2}$**
>
>
> ### Question 8-11
> Expand $(1 + \frac{1}{2}x)^{-1}$ in ascending powers of $x$ up to and including the $x^2$ term, and state the values of $x$ for which it is valid. [4]
>
> > [!mine]- Worked answer
> > $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = -1$, $u = \frac{1}{2}x$
> > $= \frac{x^{2}}{4} - \frac{x}{2} + 1$
> > Valid for $|\frac{1}{2}x| < 1$, i.e. $|x| < 2$
> > **Answer: $1 - \frac{x}{2} + \frac{x^{2}}{4},\ |x| < 2$**
>
>
> ### Question 8-12
> Evaluate $\dbinom{15}{6}$. [1]
>
> > [!mine]- Worked answer
> > $\dfrac{15!}{6!\,9!} = 5005$
> > **Answer: $5005$**
>
>
> ### Question 8-13
> Find the coefficient of $x^{2}$ in the expansion of $(-1 - 2x)^{4}$. [3]
>
> > [!mine]- Worked answer
> > The term is $\dbinom{4}{2}(-1)^{2}(-2x)^{2}$
> > $= 6 \times 1 \times 4$
> > $= 24$
> > **Answer: $24$**
>
>
> ### Question 8-14
> Find the first three terms, in ascending powers of $x$, of $(1 - x)^{4}$. [3]
>
> > [!mine]- Worked answer
> > $(1)^{4} + \dbinom{4}{1}(1)^{3}(-1x) + \dbinom{4}{2}(1)^{2}(-1x)^2$
> > $= 1 - 4 x + 6 x^{2}$
> > **Answer: $1 - 4 x + 6 x^{2}$**
>
>
> ### Question 8-15
> Expand $(1 + 2x)^{\frac{1}{2}}$ in ascending powers of $x$ up to and including the $x^2$ term, and state the values of $x$ for which it is valid. [4]
>
> > [!mine]- Worked answer
> > $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = \frac{1}{2}$, $u = 2x$
> > $= - \frac{x^{2}}{2} + x + 1$
> > Valid for $|2x| < 1$, i.e. $|x| < \frac{1}{2}$
> > **Answer: $1 + x - \frac{x^{2}}{2},\ |x| < \frac{1}{2}$**
>
>
> ### Question 8-16
> Evaluate $\dbinom{8}{2}$. [1]
>
> > [!mine]- Worked answer
> > $\dfrac{8!}{2!\,6!} = 28$
> > **Answer: $28$**
>
>
> ### Question 8-17
> Find the coefficient of $x^{2}$ in the expansion of $(-2 + \frac{1}{2}x)^{10}$. [3]
>
> > [!mine]- Worked answer
> > The term is $\dbinom{10}{2}(-2)^{8}(\frac{1}{2}x)^{2}$
> > $= 45 \times 256 \times \frac{1}{4}$
> > $= 2880$
> > **Answer: $2880$**
>
>
> ### Question 8-18
> Find the first three terms, in ascending powers of $x$, of $(2 + x)^{7}$. [3]
>
> > [!mine]- Worked answer
> > $(2)^{7} + \dbinom{7}{1}(2)^{6}(1x) + \dbinom{7}{2}(2)^{5}(1x)^2$
> > $= 128 + 448 x + 672 x^{2}$
> > **Answer: $128 + 448 x + 672 x^{2}$**
>
>
> ### Question 8-19
> Expand $(1 - 4x)^{\frac{3}{2}}$ in ascending powers of $x$ up to and including the $x^2$ term, and state the values of $x$ for which it is valid. [4]
>
> > [!mine]- Worked answer
> > $(1 + u)^n \approx 1 + nu + \dfrac{n(n-1)}{2}u^2$ with $n = \frac{3}{2}$, $u = -4x$
> > $= 6 x^{2} - 6 x + 1$
> > Valid for $|-4x| < 1$, i.e. $|x| < \frac{1}{4}$
> > **Answer: $1 - 6 x + 6 x^{2},\ |x| < \frac{1}{4}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
