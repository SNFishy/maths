---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 10
page: "questions"
tags: ["oc/ch10", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] **Questions** [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Practice Questions|◀ 9]] [[11 Practice Questions|11 ▶]]

# 10 · Practice Questions

> [!lede]
> 21 questions for chapter 10

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 10})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 10-1
> The mass of a substance is $m = 80e^{-0.03t}$. Find when it has fallen to 20. [3]
>
> > [!mine]- Mark scheme
> > - $20 = 80e^{-0.03t}$ so $e^{-0.03t} = \frac14$ ✓
> > - $-0.03t = \ln\frac14$ ✓
> > - $t = 46.2$ ✓
>
>
> ### Question 10-2
> Why must you check solutions of log equations? [3]
>
> > [!mine]- Model answer
> > Combining logs can introduce solutions that make an original log's argument zero or negative, where the log is undefined. Those must be rejected.
>
>
> ### Question 10-3
> Why does plotting $\log y$ against $\log x$ give a line for $y = ax^n$? [4]
>
> > [!mine]- Model answer
> > Taking logs gives $\log y = n\log x + \log a$, which has the form $Y = mX + c$ with $Y = \log y$ and $X = \log x$. So the gradient is $n$ and the intercept $\log a$.
>
>
> ### Question 10-4
> True or false? $\ln 0 = 1$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\ln 0$ is undefined; $\ln 1 = 0$.
>
>
> ### Question 10-5
> True or false? $e^{\ln 7} = 7$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $e^x$ and $\ln x$ are inverses.
>
>
> ### Question 10-6
> True or false? $\log(2x) = 2\log x$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\log 2x = \log 2 + \log x$; $2\log x = \log x^2$.
>
>
> ### Question 10-7
> True or false? The graph of $y = 2^x$ never reaches the $x$-axis. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $2^x > 0$ for all $x$.
>
>
> ### Question 10-8
> Solve $2^x = 141$, giving $x$ to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > Take logs: $x\log 2 = \log 141$
> > $x = \dfrac{\log 141}{\log 2} = 7.14$
> > **Answer: $7.14$**
>
>
> ### Question 10-9
> Evaluate $\log_{5} 10 - \log_{5} 2 + 3\log_{5} 5$. [2]
>
> > [!mine]- Worked answer
> > $\log_{5} \dfrac{10}{2} = \log_{5} 5 = 1$
> > $+ 3 = 4$
> > **Answer: $4$**
>
>
> ### Question 10-10
> Solve $\log_{2}(x + 2) - \log_{2} x = \log_{2} 3$. [3]
>
> > [!mine]- Worked answer
> > $\log_{2}\dfrac{x + 2}{x} = \log_{2} 3$
> > $x + 2 = 3x$
> > $x = 1$
> > **Answer: $1$**
>
>
> ### Question 10-11
> A quantity is modelled by $P = 120e^{-0.07t}$. Find the value of $t$ when $P = 60$. Give 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $60 = 120e^{-0.07t}$
> > $-0.07t = \ln\dfrac{60}{120}$
> > $t = 9.90$
> > **Answer: $9.90$**
>
>
> ### Question 10-12
> $N = 80e^{kt}$. When $t = 5$, $N = 240$. Find $k$ to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > $240 = 80e^{5k}$
> > $k = \dfrac{1}{5}\ln\dfrac{240}{80} = 0.220$
> > **Answer: $0.220$**
>
>
> ### Question 10-13
> Data are modelled by $y = ab^x$. A graph of $\log_{10} y$ against $x$ is a straight line with gradient $0.0792$ and intercept $-0.3010$. Find $b$ to 3 s.f. [2]
>
> > [!mine]- Worked answer
> > $\log y = \log a + x\log b$
> > $\log b = 0.0792$
> > $b = 10^{0.0792} = 1.2$
> > **Answer: $1.2$**
>
>
> ### Question 10-14
> Solve $\ln(4x + 8) = 4$, giving the exact answer. [2]
>
> > [!mine]- Worked answer
> > $4x + 8 = e^{4}$
> > $x = -2 + \frac{e^{4}}{4}$
> > **Answer: $-2 + \frac{e^{4}}{4}$**
>
>
> ### Question 10-15
> Solve $2^x = 115$, giving $x$ to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > Take logs: $x\log 2 = \log 115$
> > $x = \dfrac{\log 115}{\log 2} = 6.85$
> > **Answer: $6.85$**
>
>
> ### Question 10-16
> Evaluate $\log_{2} 64 - \log_{2} 4 + 2\log_{2} 2$. [2]
>
> > [!mine]- Worked answer
> > $\log_{2} \dfrac{64}{4} = \log_{2} 16 = 4$
> > $+ 2 = 6$
> > **Answer: $6$**
>
>
> ### Question 10-17
> Solve $\log_{10}(x + 1) - \log_{10} x = \log_{10} 6$. [3]
>
> > [!mine]- Worked answer
> > $\log_{10}\dfrac{x + 1}{x} = \log_{10} 6$
> > $x + 1 = 6x$
> > $x = \frac{1}{5}$
> > **Answer: $\frac{1}{5}$**
>
>
> ### Question 10-18
> A quantity is modelled by $P = 2500e^{0.05t}$. Find the value of $t$ when $P = 5000$. Give 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $5000 = 2500e^{0.05t}$
> > $0.05t = \ln\dfrac{5000}{2500}$
> > $t = 13.9$
> > **Answer: $13.9$**
>
>
> ### Question 10-19
> $N = 20e^{kt}$. When $t = 4$, $N = 40$. Find $k$ to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > $40 = 20e^{4k}$
> > $k = \dfrac{1}{4}\ln\dfrac{40}{20} = 0.173$
> > **Answer: $0.173$**
>
>
> ### Question 10-20
> Data are modelled by $y = ab^x$. A graph of $\log_{10} y$ against $x$ is a straight line with gradient $-0.0969$ and intercept $0.1761$. Find $b$ to 3 s.f. [2]
>
> > [!mine]- Worked answer
> > $\log y = \log a + x\log b$
> > $\log b = -0.0969$
> > $b = 10^{-0.0969} = 0.8$
> > **Answer: $0.8$**
>
>
> ### Question 10-21
> Solve $\ln(2x + 8) = 3$, giving the exact answer. [2]
>
> > [!mine]- Worked answer
> > $2x + 8 = e^{3}$
> > $x = -4 + \frac{e^{3}}{2}$
> > **Answer: $-4 + \frac{e^{3}}{2}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
