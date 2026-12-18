---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 40
page: "source"
tags: ["oc/ch40", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 40"]]})
```

> [!tabs]
> **Source** [[40 Simple Notes|Simple]] [[40 Derivations|Proofs]] [[40 Flashcards|Flashcards]] [[40 Practice Questions|Questions]] [[40 Exam Paper|Paper]] [[40 Definitions|Defs]] [[40 Equations|Eqns]] [[39 Source Notes|◀ 39]] [[41 Source Notes|41 ▶]]

# 40 · Continuity, differentiability and the mean value theorem

> [!lede]
> The full notes for chapter 40, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 40 · Source Notes
> Written for this site from the Open University M103 text, the CLP-2 text and standard first-year analysis courses, with worked examples and exam links.
>
> **Read alongside:** OpenStax *Calculus Volume 1*, section 4.4 (the Mean Value Theorem)

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 40})
```

## Contents
[[#40.1 Limits of functions and continuity|40.1]] · [[#40.2 Big theorems on continuity|40.2]] · [[#40.3 Differentiability|40.3]] · [[#40.4 Rolle and the mean value theorem|40.4]] · [[#40.5 L'Hôpital and Taylor|40.5]] · [[#40.6 The Mean Value Theorem in pictures (after OpenStax 4.4)|40.6]]

## 40.1 Limits of functions and continuity

> [!sec]- Read 40.1
> $\lim_{x\to a}f(x) = L$ means: $\forall\varepsilon > 0\ \exists\delta > 0$: $0 < |x - a| < \delta \Rightarrow |f(x) - L| < \varepsilon$. $f$ is **continuous** at $a$ if $\lim_{x\to a}f(x) = f(a)$. Equivalently, $x_n \to a \Rightarrow f(x_n) \to f(a)$. Sums, products, quotients and compositions of continuous functions are continuous.
>
> $\lim_{x\to a}f(x) = L$ means: $\forall\varepsilon > 0\ \exists\delta > 0$ with $0 < |x - a| < \delta \Rightarrow |f(x) - L| < \varepsilon$. Equivalently (**sequential criterion**), $f(x_n) \to L$ for every sequence $x_n \to a$ with $x_n \ne a$. The sequential form is the easy way to show a limit **does not** exist.
>
> > [!example] $\sin\frac1x$ has no limit at $0$
> > $x_n = \frac{1}{n\pi} \to 0$ gives $f(x_n) = 0$, but $x_n = \frac{1}{2n\pi + \pi/2}$ gives $f(x_n) = 1$. Different limits, so no limit. By contrast $x\sin\frac1x \to 0$ by squeezing between $\pm|x|$.
>
> > [!example] $\varepsilon$–$\delta$ for $x^2$ at $3$
> > $|x^2 - 9| = |x - 3||x + 3|$. If $|x - 3| < 1$ then $|x + 3| < 7$, so take $\delta = \min(1, \frac\varepsilon7)$.


## 40.2 Big theorems on continuity

> [!sec]- Read 40.2
> **Intermediate value theorem (IVT)**: if $f$ is continuous on $[a, b]$ and $k$ lies between $f(a)$ and $f(b)$, then $f(c) = k$ for some $c$. **Extreme value theorem**: a continuous function on a closed bounded interval is bounded and attains its max and min.
>
> **Intermediate value theorem**: continuous on $[a, b]$ and $k$ between $f(a)$ and $f(b)$ ⇒ some $c$ has $f(c) = k$. **Extreme value theorem**: continuous on a closed bounded interval ⇒ bounded and attains its max and min. Both fail without the hypotheses: $\frac1x$ on $(0, 1]$ is unbounded.
>
> > [!example] Fixed points
> > Any continuous $f: [0, 1] \to [0, 1]$ has a fixed point: $g(x) = f(x) - x$ has $g(0) \ge 0 \ge g(1)$, so $g(c) = 0$ for some $c$ by the IVT.


## 40.3 Differentiability

> [!sec]- Read 40.3
> $f'(a) = \lim_{h\to0}\frac{f(a + h) - f(a)}{h}$ if it exists. Differentiable ⇒ continuous, but not conversely: $|x|$ is continuous but not differentiable at 0.
>
> Differentiable ⇒ continuous, but not conversely ($|x|$ at $0$). A derivative need not be continuous: $f(x) = x^2\sin\frac1x$ ($f(0) = 0$) has $f'(0) = \lim h\sin\frac1h = 0$, yet $f'(x) = 2x\sin\frac1x - \cos\frac1x$ has no limit at $0$.


## 40.4 Rolle and the mean value theorem

> [!sec]- Read 40.4
> **Rolle**: if $f$ is continuous on $[a, b]$, differentiable on $(a, b)$ and $f(a) = f(b)$, then $f'(c) = 0$ for some $c \in (a, b)$. **MVT**: under the same conditions without $f(a) = f(b)$, $f'(c) = \frac{f(b) - f(a)}{b - a}$. Consequences: $f' = 0$ ⇒ constant; $f' > 0$ ⇒ strictly increasing; inequalities like $|\sin x - \sin y| \le |x - y|$.
>
> **Rolle**: $f$ continuous on $[a, b]$, differentiable inside, $f(a) = f(b)$ ⇒ $f'(c) = 0$ somewhere. **MVT**: $f'(c) = \frac{f(b) - f(a)}{b - a}$ for some $c$. Consequences: $f' = 0$ on an interval ⇒ $f$ constant; $f' > 0$ ⇒ strictly increasing; $|f'| \le M$ ⇒ $|f(x) - f(y)| \le M|x - y|$.
>
> > [!example] $|\sin x - \sin y| \le |x - y|$
> > By the MVT, $\sin x - \sin y = \cos c\,(x - y)$ and $|\cos c| \le 1$. ∎
>
> > [!example] $x^5 + x - 1 = 0$ has exactly one real root
> > At least one by the IVT ($f(0) = -1$, $f(1) = 1$). If there were two, Rolle would give $f'(c) = 5c^4 + 1 = 0$, impossible. ∎


## 40.5 L'Hôpital and Taylor

> [!sec]- Read 40.5
> **L'Hôpital's rule**: for $\frac00$ or $\frac\infty\infty$ forms, $\lim\frac fg = \lim\frac{f'}{g'}$ if the latter exists. **Taylor's theorem**: $f(x) = \sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x - a)^k + R_n$ with Lagrange remainder $R_n = \frac{f^{(n+1)}(\xi)}{(n + 1)!}(x - a)^{n+1}$ for some $\xi$ between $a$ and $x$.
>
> > [!example] Bound the error in $e^{0.1} \approx 1.105$
> > Using terms to $x^2$, $R_2 = \frac{e^\xi}{6}(0.1)^3 < \frac{e^{0.1}}{6000} < 0.0002$.
>
> **Taylor's theorem with remainder**: $f(x) = \sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x - a)^k + \frac{f^{(n+1)}(\xi)}{(n + 1)!}(x - a)^{n+1}$ for some $\xi$ between $a$ and $x$. This gives error bounds.
>
> > [!example] How accurate is $\sin x \approx x - \frac{x^3}{6}$ for $|x| \le 0.5$?
> > The next derivative term is the $x^5$ one (the $x^4$ coefficient is $0$), so the error is at most $\frac{|x|^5}{5!} \le \frac{0.5^5}{120} = 2.6\times10^{-4}$.
>
> **L'Hôpital**: for $\frac00$ or $\frac\infty\infty$ forms, $\lim\frac fg = \lim\frac{f'}{g'}$ if the latter exists. Check the form before using it every time.


## 40.6 The Mean Value Theorem in pictures (after OpenStax 4.4)

> [!sec]- Read 40.6
> OpenStax states the theorem first as a picture: if $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, then somewhere the tangent is **parallel to the chord**:
> $$f'(c) = \frac{f(b) - f(a)}{b - a} \quad \text{for some } c \in (a, b).$$
> In motion terms, if your average speed on a journey was 50 mph, at some instant your speedometer read exactly 50 mph. The theorem's real power is its consequences: if $f' = 0$ everywhere then $f$ is constant, and if $f' > 0$ then $f$ is increasing.
>
> > [!example] Finding $c$
> > $f(x) = x^3$ on $[0, 2]$. Chord gradient $= \dfrac{8 - 0}{2} = 4$. Solve $3c^2 = 4$: $c = \dfrac{2}{\sqrt3} \approx 1.155$, which is inside $(0, 2)$. ✓

## Key Terms

[[40 Definitions#Continuous function|continuous function]], [[40 Definitions#Intermediate value theorem|intermediate value theorem]], [[40 Definitions#Extreme value theorem|extreme value theorem]], [[40 Definitions#Differentiable|differentiable]], [[40 Definitions#Rolle's theorem|rolle's theorem]], [[40 Definitions#Mean value theorem|mean value theorem]], [[40 Definitions#L'Hôpital's rule|l'hôpital's rule]]

## Summary

Make continuity and derivatives precise, then use the intermediate value theorem, Rolle, the mean value theorem, L'Hôpital and Taylor's theorem.

---
Worked problems are in [[40 Practice Questions]] and the chapter paper is [[40 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 40})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 40, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
