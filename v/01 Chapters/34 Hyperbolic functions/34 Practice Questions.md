---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 34
page: "questions"
tags: ["oc/ch34", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 34"]]})
```

> [!tabs]
> [[34 Source Notes|Source]] [[34 Simple Notes|Simple]] [[34 Derivations|Proofs]] [[34 Flashcards|Flashcards]] **Questions** [[34 Exam Paper|Paper]] [[34 Definitions|Defs]] [[34 Equations|Eqns]] [[33 Practice Questions|◀ 33]] [[35 Practice Questions|35 ▶]]

# 34 · Practice Questions

> [!lede]
> 19 questions for chapter 34

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 34})
```

> [!list]- Show all 19 questions as one long list (for searching or printing)
> ### Question 34-1
> Solve $3\cosh x - \sinh x = 3$, giving exact answers. [4]
>
> > [!mine]- Mark scheme
> > - $\frac32(e^x + e^{-x}) - \frac12(e^x - e^{-x}) = 3$ ✓
> > - $e^x + 2e^{-x} = 3$ so $e^{2x} - 3e^x + 2 = 0$ ✓
> > - $e^x = 1$ or $2$ ✓
> > - $x = 0$ or $\ln2$ ✓
>
>
> ### Question 34-2
> Why does $\cosh^2x - \sinh^2x = 1$? [2]
>
> > [!mine]- Model answer
> > $(\cosh x + \sinh x)(\cosh x - \sinh x) = e^x\cdot e^{-x} = 1$.
>
>
> ### Question 34-3
> Why does $\cosh x = k$ ($k > 1$) have two solutions? [2]
>
> > [!mine]- Model answer
> > $\cosh$ is even, so if $x$ is a solution so is $-x$.
>
>
> ### Question 34-4
> True or false? $\sinh$ is an odd function. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\sinh(-x) = -\sinh x$.
>
>
> ### Question 34-5
> True or false? $\cosh x \ge 1$ for all real $x$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Minimum at 0.
>
>
> ### Question 34-6
> True or false? $\cosh2x = \cosh^2x - \sinh^2x$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That equals 1; $\cosh2x = \cosh^2x + \sinh^2x$.
>
>
> ### Question 34-7
> True or false? $\operatorname{artanh}1$ is defined. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Needs $|x| < 1$.
>
>
> ### Question 34-8
> Find the exact value of $\tanh(\ln{\left(\frac{3}{2} \right)})$. [2]
>
> > [!mine]- Worked answer
> > $\tanh x = \dfrac{e^{2x} - 1}{e^{2x} + 1}$
> > $= \frac{5}{13}$
> > **Answer: $\frac{5}{13}$**
>
>
> ### Question 34-9
> Find $\operatorname{arcosh}\,\frac{5}{4}$ in logarithmic form. [2]
>
> > [!mine]- Worked answer
> > $\operatorname{arcosh}\,x = \ln\left(x + \sqrt{x^2 - 1}\right)$
> > $= \ln{\left(2 \right)}$
> > **Answer: $\ln{\left(2 \right)}$**
>
>
> ### Question 34-10
> Solve $\cosh x = \frac{13}{12}$, giving exact answers. [3]
>
> > [!mine]- Worked answer
> > $x = \pm\operatorname{arcosh}$ of the value
> > $x = \pm\ln\left(\frac{13}{12} + \sqrt{\frac{25}{144}}\right)$
> > **Answer: $\ln{\left(\frac{3}{2} \right)}, - \ln{\left(3 \right)} + \ln{\left(2 \right)}$**
>
>
> ### Question 34-11
> Differentiate $\sinh{\left(3 x \right)}$. [1]
>
> > [!mine]- Worked answer
> > $= 3 \cosh{\left(3 x \right)}$
> > **Answer: $3 \cosh{\left(3 x \right)}$**
>
>
> ### Question 34-12
> Find the exact value of $\tanh(\ln{\left(\frac{3}{2} \right)})$. [2]
>
> > [!mine]- Worked answer
> > $\tanh x = \dfrac{e^{2x} - 1}{e^{2x} + 1}$
> > $= \frac{5}{13}$
> > **Answer: $\frac{5}{13}$**
>
>
> ### Question 34-13
> Find $\operatorname{arsinh}\,3$ in logarithmic form. [2]
>
> > [!mine]- Worked answer
> > $\operatorname{arsinh}\,x = \ln\left(x + \sqrt{x^2 + 1}\right)$
> > $= \ln{\left(3 + \sqrt{10} \right)}$
> > **Answer: $\ln{\left(3 + \sqrt{10} \right)}$**
>
>
> ### Question 34-14
> Solve $\cosh x = \frac{5}{3}$, giving exact answers. [3]
>
> > [!mine]- Worked answer
> > $x = \pm\operatorname{arcosh}$ of the value
> > $x = \pm\ln\left(\frac{5}{3} + \sqrt{\frac{16}{9}}\right)$
> > **Answer: $\ln{\left(3 \right)}, - \ln{\left(3 \right)}$**
>
>
> ### Question 34-15
> Differentiate $\tanh{\left(x \right)}$. [1]
>
> > [!mine]- Worked answer
> > $= 1 - \tanh^{2}{\left(x \right)}$
> > **Answer: $1 - \tanh^{2}{\left(x \right)}$**
>
>
> ### Question 34-16
> Find the exact value of $\cosh(\ln{\left(5 \right)})$. [2]
>
> > [!mine]- Worked answer
> > $\cosh x = \tfrac12(e^x + e^{-x})$
> > $= \frac{13}{5}$
> > **Answer: $\frac{13}{5}$**
>
>
> ### Question 34-17
> Find $\operatorname{arcosh}\,2$ in logarithmic form. [2]
>
> > [!mine]- Worked answer
> > $\operatorname{arcosh}\,x = \ln\left(x + \sqrt{x^2 - 1}\right)$
> > $= \ln{\left(\sqrt{3} + 2 \right)}$
> > **Answer: $\ln{\left(\sqrt{3} + 2 \right)}$**
>
>
> ### Question 34-18
> Solve $\cosh x = \frac{5}{4}$, giving exact answers. [3]
>
> > [!mine]- Worked answer
> > $x = \pm\operatorname{arcosh}$ of the value
> > $x = \pm\ln\left(\frac{5}{4} + \sqrt{\frac{9}{16}}\right)$
> > **Answer: $\ln{\left(2 \right)}, - \ln{\left(2 \right)}$**
>
>
> ### Question 34-19
> Differentiate $\cosh{\left(2 x \right)}$. [1]
>
> > [!mine]- Worked answer
> > $= 2 \sinh{\left(2 x \right)}$
> > **Answer: $2 \sinh{\left(2 x \right)}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
