---
cssclasses: ["oc-wide", "oc-site", "oc-datasheet"]
tags: ["oc/datasheet"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] **[[Look Up|Look Up]]** [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Look Up", "Look Up"], [null, "Formula Book"]]})
```

> [!subnav]
> [[Look Up|Overview]] **Formula Book** [[Statistical Tables|Tables]] [[Spec Checklist|Spec]] [[All Equations|Formulae]] [[All Definitions|Definitions]]

# Formula Book

> [!lede]
> The formulae you are given in the exam, plus the key results for Further Maths and each university year, with the chapter that teaches each one.

> [!about]- How this page works
> The A-level part follows the kind of formulae booklet OCR gives in its exams; check the official booklet for your exam. Anything not here (for example the standard derivatives of sin, cos, eˣ and ln x) must be learnt.

## Pure: algebra and functions
| Result | Formula | Chapter |
|---|---|---|
| Quadratic formula | $x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ | [[03 Equations\|3]] |
| Laws of logarithms | $\log_a x + \log_a y = \log_a(xy),\ \ k\log_a x = \log_a x^k$ | [[10 Equations\|10]] |
| Change of base | $\log_a x = \frac{\log_b x}{\log_b a}$ | [[10 Equations\|10]] |
| Exponential | $a^x = e^{x\ln a}$ | [[10 Equations\|10]] |

## Pure: series
| Result | Formula | Chapter |
|---|---|---|
| Binomial (n a positive integer) | $(a+b)^n = a^n + \binom n1 a^{n-1}b + \cdots + \binom nr a^{n-r}b^r + \cdots + b^n$ | [[08 Equations\|8]] |
| Binomial (general n, |x| < 1) | $(1+x)^n = 1 + nx + \frac{n(n-1)}{2!}x^2 + \cdots$ | [[15 Equations\|15]] |
| Arithmetic series | $S_n = \tfrac12 n(a + l) = \tfrac12 n\{2a + (n-1)d\}$ | [[15 Equations\|15]] |
| Geometric series | $S_n = \frac{a(1-r^n)}{1-r},\quad S_\infty = \frac{a}{1-r}\ (\vert r\vert  < 1)$ | [[15 Equations\|15]] |

## Pure: trigonometry
| Result | Formula | Chapter |
|---|---|---|
| Sine rule | $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$ | [[09 Equations\|9]] |
| Cosine rule | $a^2 = b^2 + c^2 - 2bc\cos A$ | [[09 Equations\|9]] |
| Area of a triangle | $\tfrac12 ab\sin C$ | [[09 Equations\|9]] |
| Compound angles | $\sin(A \pm B) = \sin A\cos B \pm \cos A\sin B$ | [[16 Equations\|16]] |
|  | $\cos(A \pm B) = \cos A\cos B \mp \sin A\sin B$ | [[16 Equations\|16]] |
|  | $\tan(A \pm B) = \frac{\tan A \pm \tan B}{1 \mp \tan A\tan B}$ | [[16 Equations\|16]] |
| Small angles | $\sin\theta \approx \theta,\ \cos\theta \approx 1 - \tfrac12\theta^2,\ \tan\theta \approx \theta$ | [[16 Equations\|16]] |
| Arc and sector | $s = r\theta,\quad A = \tfrac12 r^2\theta$ | [[16 Equations\|16]] |

## Pure: calculus
| Result | Formula | Chapter |
|---|---|---|
| Differentiation from first principles | $f'(x) = \lim_{h\to0}\frac{f(x+h) - f(x)}{h}$ | [[11 Equations\|11]] |
| Product rule | $\frac{d}{dx}(uv) = u\frac{dv}{dx} + v\frac{du}{dx}$ | [[17 Equations\|17]] |
| Quotient rule | $\frac{d}{dx}\left(\frac uv\right) = \frac{v\frac{du}{dx} - u\frac{dv}{dx}}{v^2}$ | [[17 Equations\|17]] |
| Chain rule | $\frac{dy}{dx} = \frac{dy}{du}\frac{du}{dx}$ | [[17 Equations\|17]] |
| Integration by parts | $\int u\frac{dv}{dx}dx = uv - \int v\frac{du}{dx}dx$ | [[18 Equations\|18]] |
|  | $\int \frac{f'(x)}{f(x)}dx = \ln\vert f(x)\vert  + c$ | [[18 Equations\|18]] |
| Derivatives | $\tan kx \to k\sec^2 kx,\ \sec x \to \sec x\tan x,\ \cot x \to -\csc^2 x,\ \csc x \to -\csc x\cot x$ | [[17 Equations\|17]] |

## Pure: numerical methods
| Result | Formula | Chapter |
|---|---|---|
| Trapezium rule | $\int_a^b y\,dx \approx \tfrac12 h\{(y_0 + y_n) + 2(y_1 + \cdots + y_{n-1})\},\ h = \frac{b-a}{n}$ | [[19 Equations\|19]] |
| Newton–Raphson | $x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}$ | [[19 Equations\|19]] |

## Statistics
| Result | Formula | Chapter |
|---|---|---|
| Probability | $P(A \cup B) = P(A) + P(B) - P(A \cap B),\quad P(A \mid B) = \frac{P(A\cap B)}{P(B)}$ | [[21 Equations\|21]] |
| Binomial | $P(X = x) = \binom nx p^x(1-p)^{n-x},\ E(X) = np,\ \mathrm{Var}(X) = np(1-p)$ | [[22 Equations\|22]] |
| Standard normal | $Z = \frac{X - \mu}{\sigma} \sim N(0, 1)$ | [[23 Equations\|23]] |
| Sample mean | $\bar X \sim N\left(\mu, \frac{\sigma^2}{n}\right)$ | [[23 Equations\|23]] |
| Variance | $\sigma^2 = \frac{\sum x^2}{n} - \bar x^2$ | [[20 Equations\|20]] |
| Product moment correlation | $r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}$ | [[20 Equations\|20]] |

## Mechanics
| Result | Formula | Chapter |
|---|---|---|
| Constant acceleration | $v = u + at,\ s = ut + \tfrac12at^2,\ s = \tfrac12(u+v)t,\ v^2 = u^2 + 2as,\ s = vt - \tfrac12at^2$ | [[24 Equations\|24]] |
| Newton's second law | $F = ma$ | [[25 Equations\|25]] |
| Weight | $W = mg,\ g = 9.8\ \text{m s}^{-2}$ | [[25 Equations\|25]] |
| Friction | $F \le \mu R$ | [[27 Equations\|27]] |
| Moments | $M = Fd$ | [[27 Equations\|27]] |
| Variable acceleration | $v = \frac{dr}{dt},\ a = \frac{dv}{dt},\ r = \int v\,dt$ | [[24 Equations\|24]] |

## Further Maths
| Result | Formula | Chapter |
|---|---|---|
| Summations | $\sum_{r=1}^n r^2 = \tfrac16 n(n+1)(2n+1),\quad \sum_{r=1}^n r^3 = \tfrac14 n^2(n+1)^2$ | [[30 Equations\|30]] |
| Maclaurin series | $f(x) = f(0) + xf'(0) + \frac{x^2}{2!}f''(0) + \cdots$ | [[32 Equations\|32]] |
|  | $e^x = \sum \frac{x^r}{r!},\ \ln(1+x) = \sum (-1)^{r+1}\frac{x^r}{r},\ \sin x = \sum (-1)^r\frac{x^{2r+1}}{(2r+1)!}$ | [[32 Equations\|32]] |
| De Moivre | $\{r(\cos\theta + i\sin\theta)\}^n = r^n(\cos n\theta + i\sin n\theta)$ | [[28 Equations\|28]] |
| Roots of unity | $z^n = 1 \Rightarrow z = e^{2\pi ik/n},\ k = 0, \ldots, n-1$ | [[28 Equations\|28]] |
| Polar area | $A = \tfrac12\int_\alpha^\beta r^2\,d\theta$ | [[33 Equations\|33]] |
| Hyperbolic | $\cosh^2 x - \sinh^2 x = 1,\ \operatorname{arsinh} x = \ln(x + \sqrt{x^2+1})$ | [[34 Equations\|34]] |
| Volumes of revolution | $V = \pi\int y^2\,dx$ | [[35 Equations\|35]] |
| Standard integrals | $\int\frac{dx}{a^2+x^2} = \frac1a\arctan\frac xa,\ \int\frac{dx}{\sqrt{a^2-x^2}} = \arcsin\frac xa$ | [[35 Equations\|35]] |
| Vector product | $\mathbf a\times\mathbf b = \vert \mathbf a\vert \vert \mathbf b\vert \sin\theta\,\hat{\mathbf n}$ | [[31 Equations\|31]] |
| Line and plane | $\mathbf r = \mathbf a + \lambda\mathbf d,\quad \mathbf r\cdot\mathbf n = p$ | [[31 Equations\|31]] |

## University: analysis and algebra
| Result | Formula | Chapter |
|---|---|---|
| Taylor with remainder | $f(x) = \sum_{k=0}^{n}\frac{f^{(k)}(a)}{k!}(x-a)^k + \frac{f^{(n+1)}(\xi)}{(n+1)!}(x-a)^{n+1}$ | [[40 Equations\|40]] |
| Mean value theorem | $f'(\xi) = \frac{f(b) - f(a)}{b - a}$ | [[40 Equations\|40]] |
| Ratio test | $\lim\left\vert \frac{a_{n+1}}{a_n}\right\vert  < 1 \Rightarrow \sum a_n \text{ converges}$ | [[39 Equations\|39]] |
| Characteristic polynomial | $\det(A - \lambda I) = 0$ | [[43 Equations\|43]] |
| Diagonalisation | $A = PDP^{-1},\ A^n = PD^nP^{-1}$ | [[43 Equations\|43]] |
| Lagrange's theorem | $\vert H\vert  \text{ divides } \vert G\vert$ | [[46 Equations\|46]] |
| Projection | $\mathrm{proj}_{\mathbf u}\mathbf v = \frac{\langle\mathbf v, \mathbf u\rangle}{\langle\mathbf u, \mathbf u\rangle}\mathbf u$ | [[50 Equations\|50]] |
| Least squares | $X^TX\hat{\boldsymbol\beta} = X^T\mathbf y$ | [[61 Equations\|61]] |

## University: vector calculus and complex analysis
| Result | Formula | Chapter |
|---|---|---|
| Divergence theorem | $\iiint_V \nabla\cdot\mathbf F\,dV = \oiint_S \mathbf F\cdot d\mathbf S$ | [[48 Equations\|48]] |
| Stokes' theorem | $\iint_S (\nabla\times\mathbf F)\cdot d\mathbf S = \oint_C \mathbf F\cdot d\mathbf r$ | [[48 Equations\|48]] |
| Jacobian (polar) | $dA = r\,dr\,d\theta$ | [[47 Equations\|47]] |
| Cauchy–Riemann | $u_x = v_y,\ u_y = -v_x$ | [[49 Equations\|49]] |
| Residue theorem | $\oint_C f\,dz = 2\pi i\sum \mathrm{Res}$ | [[49 Equations\|49]] |
| Simple pole | $\mathrm{Res}_{z=a}f = \lim_{z\to a}(z - a)f(z)$ | [[49 Equations\|49]] |
| Fourier series | $a_n = \frac1\pi\int_{-\pi}^{\pi}f(x)\cos nx\,dx,\ b_n = \frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,dx$ | [[54 Equations\|54]] |

## University: probability and statistics
| Result | Formula | Chapter |
|---|---|---|
| Expectation and variance | $E[aX + b] = aE[X] + b,\ \mathrm{Var}(X) = E[X^2] - E[X]^2$ | [[45 Equations\|45]] |
| Covariance | $\mathrm{Cov}(X,Y) = E[XY] - E[X]E[Y]$ | [[52 Equations\|52]] |
| MGF | $M_X(t) = E[e^{tX}],\ E[X^k] = M^{(k)}(0)$ | [[52 Equations\|52]] |
| Chebyshev | $P(\vert X - \mu\vert  \ge k\sigma) \le \frac{1}{k^2}$ | [[52 Equations\|52]] |
| CLT | $\frac{\bar X - \mu}{\sigma/\sqrt n} \to N(0,1)$ | [[52 Equations\|52]] |
| Fisher information | $I(\theta) = -E\left[\frac{\partial^2 \ell}{\partial\theta^2}\right]$ | [[59 Equations\|59]] |
| Cramér–Rao | $\mathrm{Var}(\hat\theta) \ge \frac{1}{nI(\theta)}$ | [[59 Equations\|59]] |
| Bayes | $\pi(\theta\mid x) \propto f(x\mid\theta)\,\pi(\theta)$ | [[60 Equations\|60]] |
| Stationary distribution | $\boldsymbol\pi P = \boldsymbol\pi,\ \sum\pi_i = 1$ | [[62 Equations\|62]] |

> [!pagefoot]
> [[Look Up|← Back to Look Up]] [[00 Home|⌂ Home]]
