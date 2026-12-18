---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 10
page: "flashcards"
tags: ["oc/ch10", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 10"]]})
```

> [!tabs]
> [[10 Source Notes|Source]] [[10 Simple Notes|Simple]] [[10 Derivations|Proofs]] **Flashcards** [[10 Practice Questions|Questions]] [[10 Exam Paper|Paper]] [[10 Definitions|Defs]] [[10 Equations|Eqns]] [[09 Flashcards|◀ 9]] [[11 Flashcards|11 ▶]]

# 10 · Flashcards

> [!lede]
> 45 flashcards for chapter 10. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch10/definitions
Define: Exponential function::A function $a^x$ with constant base $a > 0$; the base $e$ gives the exponential function $e^x$.
Define: Logarithm::$\log_a x$ is the power to which $a$ must be raised to give $x$.
Define: Natural logarithm::$\ln x = \log_e x$, the inverse of $e^x$.
Define: Exponential growth::Growth where the rate is proportional to the size, $y = Ae^{kt}$ with $k > 0$.
Define: Exponential decay::Decrease where the rate is proportional to the size, $y = Ae^{-kt}$ with $k > 0$.
Define: Half-life::The time for an exponentially decaying quantity to halve, $\frac{\ln 2}{k}$.

## Name the term
#flashcards/oc/ch10/terms
Which term means: A function $a^x$ with constant base $a > 0$; the base $e$ gives the exponential function $e^x$.::Exponential function
Which term means: $\log_a x$ is the power to which $a$ must be raised to give $x$.::Logarithm
Which term means: $\ln x = \log_e x$, the inverse of $e^x$.::Natural logarithm
Which term means: Growth where the rate is proportional to the size, $y = Ae^{kt}$ with $k > 0$.::Exponential growth
Which term means: Decrease where the rate is proportional to the size, $y = Ae^{-kt}$ with $k > 0$.::Exponential decay
Which term means: The time for an exponentially decaying quantity to halve, $\frac{\ln 2}{k}$.::Half-life

## Equations
#flashcards/oc/ch10/equations
Write the equation for: Definition of a logarithm::$\log_a x = y \iff a^y = x$
In $\log_a x = y \iff a^y = x$, what does each symbol mean?::$a > 0$, $a \ne 1$, $x > 0$.
When do you use: Definition of a logarithm?::Use it to switch between log and index form.
Write the equation for: Laws of logarithms::$\log_a xy = \log_a x + \log_a y, \quad \log_a\frac xy = \log_a x - \log_a y, \quad \log_a x^k = k\log_a x$
In $\log_a xy = \log_a x + \log_a y, \quad \log_a\frac xy = \log_a x - \log_a y, \quad \log_a x^k = k\log_a x$, what does each symbol mean?::$x, y > 0$.
When do you use: Laws of logarithms?::Use them to combine or split logs and to bring powers down.
Write the equation for: Exponential model::$y = Ae^{kt}$
In $y = Ae^{kt}$, what does each symbol mean?::$A$ is the initial value and $k$ the growth rate constant.
When do you use: Exponential model?::Use it for growth ($k > 0$) and decay ($k < 0$).
Write the equation for: Log-linear forms::$y = ax^n \Rightarrow \log y = \log a + n\log x; \qquad y = kb^x \Rightarrow \log y = \log k + x\log b$
In $y = ax^n \Rightarrow \log y = \log a + n\log x; \qquad y = kb^x \Rightarrow \log y = \log k + x\log b$, what does each symbol mean?::$a, n, k, b$ are constants.
When do you use: Log-linear forms?::Use them to find constants from a straight-line graph.

## Key facts
#flashcards/oc/ch10/facts
$\log_3 81 =$?::4.
$\ln e^5 =$?::5.
$\log 20 + \log 5 =$? (base 10)::$\log 100 = 2$.
Solve $5^x = 12$.::$x = \frac{\ln 12}{\ln 5} \approx 1.54$.
What graph is straight for $y = ax^n$?::$\log y$ against $\log x$.
Half-life when $N = N_0e^{-0.1t}$?::$\frac{\ln2}{0.1} \approx 6.93$.

## Explain why
#flashcards/oc/ch10/why
Why must you check solutions of log equations?::Combining logs can introduce solutions that make an original log's argument zero or negative, where the log is undefined. Those must be rejected.
Why does plotting $\log y$ against $\log x$ give a line for $y = ax^n$?::Taking logs gives $\log y = n\log x + \log a$, which has the form $Y = mX + c$ with $Y = \log y$ and $X = \log x$. So the gradient is $n$ and the intercept $\log a$.

## True or false
#flashcards/oc/ch10/truefalse
True or false: $\ln 0 = 1$.::False. $\ln 0$ is undefined; $\ln 1 = 0$.
True or false: $e^{\ln 7} = 7$.::True. $e^x$ and $\ln x$ are inverses.
True or false: $\log(2x) = 2\log x$.::False. $\log 2x = \log 2 + \log x$; $2\log x = \log x^2$.
True or false: The graph of $y = 2^x$ never reaches the $x$-axis.::True. $2^x > 0$ for all $x$.

## Quick questions
#flashcards/oc/ch10/mcq
Solve $e^{2x} = 9$.::$\ln 3$ ($2x = \ln 9 = 2\ln 3$.)
$\log_a 8 - \log_a 2 + \log_a 4 =$::$4\log_a 2$ ($\log_a 16 = 4\log_a 2$.)

## Cause and effect
#flashcards/oc/ch10/cause
What does this lead to: Taking logs of $a^x = b$?::The power comes down: $x\ln a = \ln b$
What does this lead to: $k < 0$ in $Ae^{kt}$?::The quantity decays
What does this lead to: A straight line of $\log y$ against $x$?::$y = kb^x$ is a good model
What does this lead to: A solution makes $\log(x - 3)$ have $x - 3 < 0$?::That solution is rejected

## Common mistakes
#flashcards/oc/ch10/mistakes
What is wrong with: "$\ln(a + b) = \ln a + \ln b$."::$\ln a + \ln b = \ln(ab)$; $\ln(a + b)$ doesn't split.
What is wrong with: "$\frac{\log 9}{\log 3} = \log 3$."::It equals $\log_3 9 = 2$.

## Sequences
#flashcards/oc/ch10/order
Put in order: Fitting $y = kb^x$ to data::Take $\log$ of every $y$ value → Plot $\log y$ against $x$ → Draw the line of best fit → Read the gradient $\log b$ and intercept $\log k$ → Find $b$ and $k$ by undoing the logs

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
