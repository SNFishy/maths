---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 18
page: "source"
tags: ["oc/ch18", "oc/source"]
---

> [!site]
> [[00 Home|∑ Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> **Source** [[18 Simple Notes|Simple]] [[18 Derivations|Proofs]] [[18 Flashcards|Flashcards]] [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Source Notes|◀ 17]] [[19 Source Notes|19 ▶]]

# 18 · Further integration

> [!lede]
> The full notes for chapter 18, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 18 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240) and the Pure Mathematics texts, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 18})
```

## Contents
[[#18.1 Standard integrals|18.1]] · [[#18.2 Using identities|18.2]] · [[#18.3 Integration by substitution|18.3]] · [[#18.4 Integration by parts|18.4]] · [[#18.5 Partial fractions|18.5]] · [[#18.6 Volumes and differential equations|18.6]]

## 18.1 Standard integrals

> [!sec]- Read 18.1
> $\int e^{kx}dx = \frac1ke^{kx} + c$, $\int\frac1x dx = \ln|x| + c$, $\int\cos kx\,dx = \frac1k\sin kx + c$, $\int\sin kx\,dx = -\frac1k\cos kx + c$, $\int\sec^2kx\,dx = \frac1k\tan kx + c$. Reverse chain rule: $\int\frac{f'(x)}{f(x)}dx = \ln|f(x)| + c$ and $\int f'(x)(f(x))^n dx = \frac{(f(x))^{n+1}}{n+1} + c$.


## 18.2 Using identities

> [!sec]- Read 18.2
> Use $\cos^2x = \frac12(1 + \cos2x)$ and $\sin^2x = \frac12(1 - \cos2x)$ to integrate squares; $\tan^2x = \sec^2x - 1$.


## 18.3 Integration by substitution

> [!sec]- Read 18.3
> Choose $u = g(x)$, replace $dx$ using $\frac{du}{dx}$, change the limits, integrate in $u$.
>
> > [!example] $\int_0^1 x(x^2 + 1)^3dx$
> > $u = x^2 + 1$, $du = 2x\,dx$, limits 1 to 2: $\frac12\int_1^2u^3du = \frac18[u^4]_1^2 = \frac{15}8$.


## 18.4 Integration by parts

> [!sec]- Read 18.4
> $\int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx$. Choose $u$ to be what gets simpler when differentiated (LATE: logs, algebra, trig, exponentials). For $\int\ln x\,dx$ take $u = \ln x$, $\frac{dv}{dx} = 1$.


## 18.5 Partial fractions

> [!sec]- Read 18.5
> Split $\frac{px + q}{(x - a)(x - b)} = \frac{A}{x - a} + \frac{B}{x - b}$, then each part integrates to a log. A repeated factor $(x - a)^2$ needs $\frac{A}{x - a} + \frac{B}{(x - a)^2}$.


## 18.6 Volumes and differential equations

> [!sec]- Read 18.6
> Volume of revolution about the $x$-axis: $V = \pi\int_a^b y^2dx$. A **separable** differential equation $\frac{dy}{dx} = f(x)g(y)$ is solved by $\int\frac{1}{g(y)}dy = \int f(x)\,dx$. Use initial conditions to find the constant.

## Key Terms

[[18 Definitions#Reverse chain rule|reverse chain rule]], [[18 Definitions#Integration by substitution|integration by substitution]], [[18 Definitions#Integration by parts|integration by parts]], [[18 Definitions#Partial fractions|partial fractions]], [[18 Definitions#Volume of revolution|volume of revolution]], [[18 Definitions#Separable differential equation|separable differential equation]]

## Summary

Integrate standard functions, then use substitution, integration by parts and partial fractions; find volumes and solve separable differential equations.

---
Worked problems are in [[18 Practice Questions]] and the chapter paper is [[18 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 18})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
