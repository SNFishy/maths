---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 32
page: "source"
tags: ["oc/ch32", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 32"]]})
```

> [!tabs]
> **Source** [[32 Simple Notes|Simple]] [[32 Derivations|Proofs]] [[32 Flashcards|Flashcards]] [[32 Practice Questions|Questions]] [[32 Exam Paper|Paper]] [[32 Definitions|Defs]] [[32 Equations|Eqns]] [[31 Source Notes|◀ 31]] [[33 Source Notes|33 ▶]]

# 32 · Maclaurin series and limits

> [!lede]
> The full notes for chapter 32, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 32 · Source Notes
> Written for this site from the OCR A-level Further Mathematics specification (H245) and the CLP-2 integral calculus text, with worked examples and exam links.
>
> **Read alongside:** CLP-2, sections 3.6 (Taylor series) and 3.7 (optional: computing with Taylor series); M103 notes (Edelstein-Keshet), the chapter on Taylor series.; OpenStax *Calculus Volume 2*, sections 6.3 (Taylor and Maclaurin series) and 6.4 (working with Taylor series); Boelkins, *Active Calculus*, section 8.5

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 32})
```

## Contents
[[#32.1 Maclaurin series|32.1]] · [[#32.2 Standard series|32.2]] · [[#32.3 Combining series|32.3]] · [[#32.4 Limits|32.4]] · [[#32.5 Improper integrals|32.5]] · [[#32.6 How accurate is a Taylor polynomial? (after OpenStax 6.3)|32.6]]

## 32.1 Maclaurin series

> [!sec]- Read 32.1
> If $f$ can be differentiated repeatedly at 0, $f(x) = f(0) + f'(0)x + \frac{f''(0)}{2!}x^2 + \cdots + \frac{f^{(r)}(0)}{r!}x^r + \cdots$, valid for $x$ in some **interval of convergence**. Truncating gives a polynomial approximation near $x = 0$.
>
> **Why the formula**: if $f(x) = a_0 + a_1x + a_2x^2 + \cdots$, differentiating $r$ times and putting $x = 0$ leaves $f^{(r)}(0) = r!\,a_r$. So the coefficients are forced. The first few terms give a polynomial that matches $f$'s value, slope, curvature, ... at $0$, so it is a good approximation near $0$.
>
> > [!example] Maclaurin series of $\ln(1 + x)$ from scratch
> > $f = \ln(1 + x)$, $f' = (1 + x)^{-1}$, $f'' = -(1 + x)^{-2}$, $f''' = 2(1 + x)^{-3}$, $f^{(4)} = -6(1 + x)^{-4}$. At $0$: $0, 1, -1, 2, -6$. Series $x - \frac{x^2}2 + \frac{x^3}3 - \frac{x^4}4 + \cdots$, valid for $-1 < x \le 1$.


## 32.2 Standard series

> [!sec]- Read 32.2
> $e^x = \sum\frac{x^r}{r!}$ (all $x$); $\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots$; $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \cdots$ (all $x$); $\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$ ($-1 < x \le 1$); $(1 + x)^n = 1 + nx + \frac{n(n - 1)}{2!}x^2 + \cdots$ ($|x| < 1$).
>
> The validity ranges matter: $e^x$, $\sin x$, $\cos x$ converge for every $x$; $\ln(1 + x)$ only for $-1 < x \le 1$; $(1 + x)^n$ for non-integer $n$ only for $|x| < 1$. Putting $x = 1$ in the log series gives the alternating harmonic sum $1 - \frac12 + \frac13 - \cdots = \ln2$.


## 32.3 Combining series

> [!sec]- Read 32.3
> Substitute ($e^{2x}$: replace $x$ by $2x$), multiply series (e.g. $e^x\sin x$), differentiate or integrate term by term. Validity changes with substitution: $\ln(1 + 3x)$ needs $-\frac13 < x \le \frac13$.
>
> > [!example] $e^x\cos x$ up to $x^3$
> > $(1 + x + \frac{x^2}2 + \frac{x^3}6)(1 - \frac{x^2}2) = 1 + x - \frac{x^3}{3} + \cdots$.
>
> > [!example] Series for $e^x\cos x$ up to $x^4$
> > $(1 + x + \frac{x^2}2 + \frac{x^3}6 + \frac{x^4}{24})(1 - \frac{x^2}2 + \frac{x^4}{24})$. Collect: $1 + x + (\frac12 - \frac12)x^2 + (\frac16 - \frac12)x^3 + (\frac1{24} - \frac14 + \frac1{24})x^4 = 1 + x - \frac{x^3}3 - \frac{x^4}6$.
>
> > [!example] Series for $\ln\left(\frac{1 + x}{1 - x}\right)$
> > $\ln(1 + x) - \ln(1 - x) = 2\left(x + \frac{x^3}3 + \frac{x^5}5 + \cdots\right)$ for $|x| < 1$. With $x = \frac13$ this gives $\ln2 = 2(\frac13 + \frac1{81} + \frac{1}{1215} + \cdots) \approx 0.6930$, converging far faster than the series at $x = 1$.


## 32.4 Limits

> [!sec]- Read 32.4
> Series turn awkward limits into polynomials: $\frac{\sin x}{x} = 1 - \frac{x^2}{6} + \cdots \to 1$; $\frac{1 - \cos x}{x^2} \to \frac12$. Also know $x^ke^{-x} \to 0$ as $x \to \infty$ and $x^k\ln x \to 0$ as $x \to 0^+$ ($k > 0$).
>
> > [!example] $\displaystyle\lim_{x\to0}\frac{e^x - 1 - x}{x\sin x}$
> > Top $= \frac{x^2}2 + \frac{x^3}6 + \cdots$, bottom $= x^2 - \frac{x^4}6 + \cdots$. Divide by $x^2$: $\frac{\frac12 + \frac x6 + \cdots}{1 - \cdots} \to \frac12$.
>
> Standard growth facts: $x^ke^{-x} \to 0$ as $x \to \infty$ (exponentials beat powers) and $x^k\ln x \to 0$ as $x \to 0^+$ for $k > 0$ (powers beat logs).


## 32.5 Improper integrals

> [!sec]- Read 32.5
> An integral with an infinite limit or an unbounded integrand is **improper**; evaluate it as a limit, e.g. $\int_1^\infty\frac{dx}{x^2} = \lim_{t\to\infty}\left(1 - \frac1t\right) = 1$. It **converges** if the limit exists.
>
> > [!example] $\displaystyle\int_0^1\frac{dx}{\sqrt x}$ and $\int_0^\infty xe^{-x}\,dx$
> > $\int_t^1x^{-1/2}dx = 2 - 2\sqrt t \to 2$ as $t \to 0^+$: converges to $2$.
> > $\int_0^t xe^{-x}dx = 1 - (t + 1)e^{-t} \to 1$ as $t \to \infty$.
> > But $\int_1^\infty\frac{dx}{x} = \lim\ln t$ diverges. In general $\int_1^\infty x^{-p}dx$ converges iff $p > 1$, and $\int_0^1x^{-p}dx$ converges iff $p < 1$.


## 32.6 How accurate is a Taylor polynomial? (after OpenStax 6.3)

> [!sec]- Read 32.6
> A Maclaurin polynomial is only useful if you know how far it is from the real function. OpenStax gives **Taylor's theorem with remainder**: if $p_n$ is the degree-$n$ Taylor polynomial of $f$ about $a$, then
> $$f(x) - p_n(x) = R_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$$
> for some $c$ between $a$ and $x$. You never find $c$; you bound $|f^{(n+1)}|$ on the interval instead, which gives
> $$|R_n(x)| \le \frac{M}{(n+1)!}|x - a|^{n+1}, \qquad M = \max |f^{(n+1)}|.$$
> The factorial in the denominator is why Taylor polynomials get good so quickly.
>
> > [!example] Estimating $\sqrt{e}$
> > Take $p_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}$ for $e^x$. Then $p_3(0.5) = 1 + 0.5 + 0.125 + 0.0208\overline{3} = 1.6458\overline{3}$.
> > Every derivative of $e^x$ is $e^x$, which is at most $e^{0.5} < 2$ on $[0, 0.5]$, so $|R_3(0.5)| \le \dfrac{2}{4!}(0.5)^4 \approx 0.0052$.
> > The true value is $e^{0.5} = 1.64872\ldots$, an error of about $0.0029$, inside the bound. ✓

## Key Terms

[[32 Definitions#Maclaurin series|maclaurin series]], [[32 Definitions#Interval of convergence|interval of convergence]], [[32 Definitions#Taylor series|taylor series]], [[32 Definitions#Improper integral|improper integral]], [[32 Definitions#Limit|limit]]

## Summary

Approximate functions by polynomials built from their derivatives at 0, combine standard series, and use them to find limits.

---
Worked problems are in [[32 Practice Questions]] and the chapter paper is [[32 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 32})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 32, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
