---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 10
page: "source"
tags: ["oc/ch10", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> **Source** [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] [[10 Flashcards|Flashcards]] [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Source Notes|◀ 9]] [[11 Source Notes|11 ▶]]

# 10 · Exponentials and logarithms

> [!lede]
> The full notes for chapter 10, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 10 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the Cambridge Pure Mathematics 1 text and the Pearson Edexcel AS Pure Year 1 text, with worked examples and exam links.
>
> **Read alongside:** Edexcel Pure Year 1, chapter 14; M103 notes (Edelstein-Keshet), the exponential growth and decay examples.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 10})
```

## Contents
[[#10.1 Exponential functions|10.1]] · [[#10.2 Logarithms|10.2]] · [[#10.3 Solving equations|10.3]] · [[#10.4 Logs and straight lines|10.4]]

## 10.1 Exponential functions

> [!sec]- Read 10.1
> $y = a^x$ ($a > 0$) passes through $(0, 1)$, is always positive and has asymptote $y = 0$. The special base $e \approx 2.718$ has the property that the gradient of $e^x$ equals $e^x$; $e^{kx}$ has gradient $ke^{kx}$. **Exponential growth** $y = Ae^{kt}$ ($k > 0$) and **decay** ($k < 0$) model populations, money, cooling and radioactivity.
>
> What makes $e$ special: of all the curves $y = a^x$, the one through $(0, 1)$ with gradient exactly $1$ there is $y = e^x$, and then its gradient everywhere equals its height. Any exponential can be rewritten with base $e$: $a^x = e^{x\ln a}$. In models, $y = Ae^{kt}$ grows when $k > 0$ and decays when $k < 0$; $A$ is the value at $t = 0$, and the rate of change $\frac{dy}{dt} = ky$ is proportional to the amount present.
>
> > [!example] A radioactive sample halves every $5$ years. Find $k$ in $m = m_0e^{-kt}$
> > $\frac12 = e^{-5k} \Rightarrow k = \frac{\ln 2}{5} = 0.139$ per year. After $12$ years, $m = m_0e^{-12k} = 0.189m_0$.
>
> Models have limits: exponential growth cannot continue forever (resources run out), so comment on this when asked to evaluate a model.


## 10.2 Logarithms

> [!sec]- Read 10.2
> $\log_a x = y \iff a^y = x$. So $\log_a$ answers "what power of $a$ gives $x$?". The **natural logarithm** is $\ln x = \log_e x$. $\ln x$ is the reflection of $e^x$ in $y = x$; it is defined only for $x > 0$.
>
> **Laws of logarithms**:
> - $\log_a xy = \log_a x + \log_a y$;
> - $\log_a \frac xy = \log_a x - \log_a y$;
> - $\log_a x^k = k\log_a x$;
> - $\log_a a = 1$, $\log_a 1 = 0$.
>
> The laws of logs are the laws of indices read backwards: multiplying numbers adds their powers, so logs turn products into sums. Use them to combine or split logs, but note $\log(x + y)$ does not simplify. The change of base formula $\log_a x = \dfrac{\log_b x}{\log_b a}$ lets a calculator find any log.
>
> > [!example] Write $2\log_3 6 - \log_3 4$ as a single number
> > $\log_3 36 - \log_3 4 = \log_3 9 = 2$.
>
> > [!example] Solve $\log_x 64 = 3$
> > $x^3 = 64$, so $x = 4$.


## 10.3 Solving equations

> [!sec]- Read 10.3
> To solve $a^x = b$, take logs: $x = \frac{\ln b}{\ln a}$. For $3^{2x+1} = 7$: $(2x + 1)\ln3 = \ln7$. Equations like $e^{2x} - 5e^x + 6 = 0$ are quadratics in $e^x$. Equations in logs are solved by combining into one log and then undoing it.
>
> > [!example] Solve $\log_2(x + 3) + \log_2 x = 2$
> > $\log_2 x(x + 3) = 2 \Rightarrow x^2 + 3x = 4 \Rightarrow (x + 4)(x - 1) = 0$. Reject $x = -4$ (log of a negative). $x = 1$.
>
> Solving checklist: (1) get the exponential term alone; (2) take $\ln$ of both sides; (3) use $\ln a^b = b\ln a$ to bring the unknown down; (4) solve. For equations in logs: combine into a single log on each side, then "exponentiate". Check every answer in the original equation, because logs need positive arguments.
>
> > [!example] Solve $5^{2x} = 3^{x + 1}$
> > $2x\ln5 = (x + 1)\ln3 \Rightarrow x(2\ln5 - \ln3) = \ln3 \Rightarrow x = \frac{\ln3}{\ln\frac{25}3} = 0.518$.
>
> > [!example] Solve $e^{2x} - 4e^x - 5 = 0$
> > $(e^x - 5)(e^x + 1) = 0$. $e^x = -1$ is impossible, so $x = \ln 5$.


## 10.4 Logs and straight lines

> [!sec]- Read 10.4
> - If $y = ax^n$ then $\log y = \log a + n\log x$: plot $\log y$ against $\log x$, gradient $n$, intercept $\log a$.
> - If $y = kb^x$ then $\log y = \log k + x\log b$: plot $\log y$ against $x$, gradient $\log b$, intercept $\log k$.
>
> This is how you test a model against data and estimate its constants.
>
> > [!example] Estimating a power law
> > Data for $y$ against $x$ give a straight line when $\log_{10}y$ is plotted against $\log_{10}x$, passing through $(0, 0.48)$ and $(2, 3.48)$. Gradient $n = 1.5$, intercept $\log_{10}a = 0.48$ so $a = 10^{0.48} \approx 3.0$. Model: $y = 3x^{1.5}$.
>
> To decide which model fits, look at which plot is straight: $\log y$ against $\log x$ straight ⇒ power law; $\log y$ against $x$ straight ⇒ exponential.

## Key Terms

[[10 Definitions#Exponential function|exponential function]], [[10 Definitions#Logarithm|logarithm]], [[10 Definitions#Natural logarithm|natural logarithm]], [[10 Definitions#Exponential growth|exponential growth]], [[10 Definitions#Exponential decay|exponential decay]], [[10 Definitions#Half-life|half-life]]

## Summary

$\log_a x$ undoes $a^x$; the log laws turn products into sums, solve $a^x = b$, and turn exponential models into straight lines.

---
Worked problems are in [[10 Practice Questions]] and the chapter paper is [[10 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 10})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 10, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
