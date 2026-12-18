---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 17
page: "questions"
tags: ["oc/ch17", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 17"]]})
```

> [!tabs]
> [[17 Source Notes|Source]] [[17 Simple Notes|Simple]] [[17 Derivations|Proofs]] [[17 Flashcards|Flashcards]] **Questions** [[17 Exam Paper|Paper]] [[17 Definitions|Defs]] [[17 Equations|Eqns]] [[16 Practice Questions|◀ 16]] [[18 Practice Questions|18 ▶]]

# 17 · Practice Questions

> [!lede]
> 21 questions for chapter 17

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 17})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 17-1
> Find $\frac{dy}{dx}$ for $x^2 + xy + y^2 = 7$. [4]
>
> > [!mine]- Mark scheme
> > - $2x$ ✓
> > - $y + x\frac{dy}{dx}$ ✓
> > - $2y\frac{dy}{dx}$ ✓
> > - $\frac{dy}{dx} = -\frac{2x + y}{x + 2y}$ ✓
>
>
> ### Question 17-2
> Why does $\ln(3x)$ have the same derivative as $\ln x$? [2]
>
> > [!mine]- Model answer
> > $\ln 3x = \ln3 + \ln x$, and $\ln 3$ is a constant whose derivative is zero.
>
>
> ### Question 17-3
> Why does $\frac{d}{dx}y^2 = 2y\frac{dy}{dx}$? [2]
>
> > [!mine]- Model answer
> > $y$ depends on $x$, so $y^2$ is a composite; the chain rule gives $2y \times \frac{dy}{dx}$.
>
>
> ### Question 17-4
> True or false? $\frac{d}{dx}e^{x^2} = e^{x^2}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Chain rule: $2xe^{x^2}$.
>
>
> ### Question 17-5
> True or false? $\frac{d}{dx}\cos x = -\sin x$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Standard result.
>
>
> ### Question 17-6
> True or false? The quotient rule numerator is $uv' - u'v$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is $u'v - uv'$.
>
>
> ### Question 17-7
> True or false? $\frac{dx}{dy} = 1\big/\frac{dy}{dx}$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** When $\frac{dy}{dx} \ne 0$.
>
>
> ### Question 17-8
> Differentiate $y = e^{x^{2} + 4}$. [2]
>
> > [!mine]- Worked answer
> > Chain rule: $\dfrac{dy}{dx} = \dfrac{dy}{du}\times\dfrac{du}{dx}$
> > $= 2 x e^{x^{2} + 4}$
> > **Answer: $2 x e^{x^{2} + 4}$**
>
>
> ### Question 17-9
> Differentiate $y = x^{3} e^{- 2 x}$. [3]
>
> > [!mine]- Worked answer
> > Product rule: $\dfrac{d}{dx}(uv) = u'v + uv'$
> > $u = x^{3}$, $v = e^{- 2 x}$
> > $= - 2 x^{3} e^{- 2 x} + 3 x^{2} e^{- 2 x}$
> > **Answer: $- 2 x^{3} e^{- 2 x} + 3 x^{2} e^{- 2 x}$**
>
>
> ### Question 17-10
> Differentiate $y = \frac{e^{x}}{x^{2} + 1}$. [3]
>
> > [!mine]- Worked answer
> > Quotient rule: $\dfrac{d}{dx}\dfrac{u}{v} = \dfrac{u'v - uv'}{v^2}$
> > $= \frac{\left(x - 1\right)^{2} e^{x}}{\left(x^{2} + 1\right)^{2}}$
> > **Answer: $\frac{\left(x - 1\right)^{2} e^{x}}{\left(x^{2} + 1\right)^{2}}$**
>
>
> ### Question 17-11
> Find the gradient of $y = \left(x + 3\right)^{3}$ when $x = 0$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = 3 \left(x + 3\right)^{2}$
> > $= 27$
> > **Answer: $27$**
>
>
> ### Question 17-12
> The curve $2 x^{2} + x y + 2 y^{2} = 5$ passes through $(1, 1)$. Find $\dfrac{dy}{dx}$ at this point. [4]
>
> > [!mine]- Worked answer
> > Differentiate implicitly: $4 x + y + (x + 4 y)\dfrac{dy}{dx} = 0$
> > Substitute $(1, 1)$
> > $\dfrac{dy}{dx} = -1$
> > **Answer: $-1$**
>
>
> ### Question 17-13
> A curve has parametric equations $x = t^{2}$, $y = \frac{1}{t}$. Find $\dfrac{dy}{dx}$ when $t = 1$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = \dfrac{dy/dt}{dx/dt} = \dfrac{- \frac{1}{t^{2}}}{2 t}$
> > At $t = 1$: $- \frac{1}{2}$
> > **Answer: $- \frac{1}{2}$**
>
>
> ### Question 17-14
> A spherical balloon is inflated at $4$ cm³ s⁻¹. Find the rate at which the radius increases when the radius is $14$ cm (3 s.f.). [4]
>
> > [!mine]- Worked answer
> > $V = \tfrac43\pi r^3$, $\dfrac{dV}{dr} = 4\pi r^2$
> > $\dfrac{dr}{dt} = \dfrac{dV/dt}{4\pi r^2} = \dfrac{4}{4\pi(14)^2}$
> > $= 0.00162$ cm s⁻¹
> > **Answer: $0.00162$**
>
>
> ### Question 17-15
> Differentiate $y = \sec{\left(x \right)}$. [2]
>
> > [!mine]- Worked answer
> > Standard result.
> > $\dfrac{dy}{dx} = \tan{\left(x \right)} \sec{\left(x \right)}$
> > **Answer: $\tan{\left(x \right)} \sec{\left(x \right)}$**
>
>
> ### Question 17-16
> Differentiate $y = \ln{\left(- 3 x - 1 \right)}$. [2]
>
> > [!mine]- Worked answer
> > Chain rule: $\dfrac{dy}{dx} = \dfrac{dy}{du}\times\dfrac{du}{dx}$
> > $= - \frac{3}{- 3 x - 1}$
> > **Answer: $\frac{3}{3 x + 1}$**
>
>
> ### Question 17-17
> Differentiate $y = x^{3} \cos{\left(2 x \right)}$. [3]
>
> > [!mine]- Worked answer
> > Product rule: $\dfrac{d}{dx}(uv) = u'v + uv'$
> > $u = x^{3}$, $v = \cos{\left(2 x \right)}$
> > $= - 2 x^{3} \sin{\left(2 x \right)} + 3 x^{2} \cos{\left(2 x \right)}$
> > **Answer: $- 2 x^{3} \sin{\left(2 x \right)} + 3 x^{2} \cos{\left(2 x \right)}$**
>
>
> ### Question 17-18
> Differentiate $y = \frac{x - 1}{\ln{\left(x \right)}}$. [3]
>
> > [!mine]- Worked answer
> > Quotient rule: $\dfrac{d}{dx}\dfrac{u}{v} = \dfrac{u'v - uv'}{v^2}$
> > $= \frac{x \ln{\left(x \right)} - x + 1}{x \ln{\left(x \right)}^{2}}$
> > **Answer: $\frac{x \ln{\left(x \right)} - x + 1}{x \ln{\left(x \right)}^{2}}$**
>
>
> ### Question 17-19
> Find the gradient of $y = \left(x + 5\right)^{2}$ when $x = 3$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = 2 x + 10$
> > $= 16$
> > **Answer: $16$**
>
>
> ### Question 17-20
> The curve $3 x^{2} - 3 x y + y^{2} = 13$ passes through $(-3, -2)$. Find $\dfrac{dy}{dx}$ at this point. [4]
>
> > [!mine]- Worked answer
> > Differentiate implicitly: $6 x - 3 y + (- 3 x + 2 y)\dfrac{dy}{dx} = 0$
> > Substitute $(-3, -2)$
> > $\dfrac{dy}{dx} = \frac{12}{5}$
> > **Answer: $\frac{12}{5}$**
>
>
> ### Question 17-21
> A curve has parametric equations $x = 2 t$, $y = \frac{1}{t}$. Find $\dfrac{dy}{dx}$ when $t = 1$. [3]
>
> > [!mine]- Worked answer
> > $\dfrac{dy}{dx} = \dfrac{dy/dt}{dx/dt} = \dfrac{- \frac{1}{t^{2}}}{2}$
> > At $t = 1$: $- \frac{1}{2}$
> > **Answer: $- \frac{1}{2}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
