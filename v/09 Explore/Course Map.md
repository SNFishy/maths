---
cssclasses: ["oc-wide", "oc-tool", "oc-explore", "oc-site"]
tags: ["oc/explore"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] **[[Explore|Explore]]** [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Explore", "Explore"], [null, "Course Map"]]})
```

> [!subnav]
> [[Explore|Overview]] [[Chapter Mind Maps|Mind Maps]] **Course Map** [[Study Ambience|Ambience]]

# Course Map

> [!lede]
> How the chapters build on each other, from A-level to the third year of a degree.

## A-level Pure Mathematics (chapters 1–19)
| Chapter | In one line | Builds on |
|---|---|---|
| [[01 Source Notes\|1 · Proof]] | A proof is a chain of logical steps from things you know to the result; A-level uses deduction, exhaustion, contradiction and counter-examples. |  |
| [[02 Source Notes\|2 · Indices and surds]] | The laws of indices let you simplify powers, including negative and fractional ones, and surds are exact square roots that you simplify and rationalise. | [[01 Source Notes\|1]] |
| [[03 Source Notes\|3 · Quadratics]] | A quadratic can be solved by factorising, completing the square or the formula; its discriminant counts the roots and its vertex comes from the completed square. | [[02 Source Notes\|2]] |
| [[04 Source Notes\|4 · Equations and inequalities]] | Solve simultaneous equations by elimination or substitution, solve linear and quadratic inequalities with a sketch, and show solution sets as regions. | [[03 Source Notes\|3]] |
| [[05 Source Notes\|5 · Polynomials and the factor theorem]] | Polynomials are expanded, divided and factorised; the factor theorem says $(x - a)$ is a factor exactly when $f(a) = 0$. | [[03 Source Notes\|3]] |
| [[06 Source Notes\|6 · Graphs and transformations]] | Know the shapes of standard graphs and how translations, stretches and reflections change them: changes inside $f$ act on $x$ the opposite way, changes outside act on $y$ as written. | [[03 Source Notes\|3]], [[05 Source Notes\|5]] |
| [[07 Source Notes\|7 · Straight lines and circles]] | Lines are $y - y_1 = m(x - x_1)$ with perpendicular gradients multiplying to $-1$; circles are $(x - a)^2 + (y - b)^2 = r^2$, and a tangent is perpendicular to the radius. | [[03 Source Notes\|3]], [[04 Source Notes\|4]] |
| [[08 Source Notes\|8 · The binomial expansion]] | $(a + b)^n = \sum \binom nr a^{n-r}b^r$, with coefficients from Pascal's triangle or $\binom nr = \frac{n!}{r!(n-r)!}$. | [[02 Source Notes\|2]] |
| [[09 Source Notes\|9 · Trigonometry]] | Use the sine and cosine rules and $\frac12ab\sin C$ in any triangle, know the graphs and exact values of sin, cos and tan, and solve trig equations in a range. | [[03 Source Notes\|3]] |
| [[10 Source Notes\|10 · Exponentials and logarithms]] | $\log_a x$ undoes $a^x$; the log laws turn products into sums, solve $a^x = b$, and turn exponential models into straight lines. | [[02 Source Notes\|2]], [[06 Source Notes\|6]] |
| [[11 Source Notes\|11 · Differentiation]] | The derivative $\frac{dy}{dx}$ is the gradient of a curve; differentiate powers term by term to find tangents, normals and stationary points. | [[02 Source Notes\|2]], [[06 Source Notes\|6]], [[07 Source Notes\|7]] |
| [[12 Source Notes\|12 · Integration]] | Integration reverses differentiation; definite integrals give the signed area under a curve. | [[11 Source Notes\|11]] |
| [[13 Source Notes\|13 · Vectors]] | Vectors have size and direction; add them nose to tail, scale them, and use position vectors to solve geometry problems. | [[07 Source Notes\|7]] |
| [[14 Source Notes\|14 · Functions and modulus]] | A function maps each input to one output; know domain and range, compose and invert functions, and handle the modulus. | [[06 Source Notes\|6]] |
| [[15 Source Notes\|15 · Sequences and series]] | Arithmetic sequences add a constant, geometric ones multiply by a constant; sigma notation and sum formulas add them up. | [[02 Source Notes\|2]], [[04 Source Notes\|4]] |
| [[16 Source Notes\|16 · Radians and trigonometric identities]] | Measure angles in radians, then use reciprocal, compound and double angle identities and $R\cos(x - \alpha)$ to simplify and solve. | [[09 Source Notes\|9]], [[14 Source Notes\|14]] |
| [[17 Source Notes\|17 · Further differentiation]] | The chain, product and quotient rules, plus derivatives of $e^x$, $\ln x$ and trig functions, let you differentiate almost anything. | [[11 Source Notes\|11]], [[10 Source Notes\|10]], [[16 Source Notes\|16]] |
| [[18 Source Notes\|18 · Further integration]] | Integrate standard functions, then use substitution, integration by parts and partial fractions; find volumes and solve separable differential equations. | [[12 Source Notes\|12]], [[17 Source Notes\|17]] |
| [[19 Source Notes\|19 · Parametric equations and numerical methods]] | Describe curves with a parameter, differentiate and integrate parametrically, and find roots and areas numerically. | [[17 Source Notes\|17]], [[18 Source Notes\|18]] |

## A-level Statistics (chapters 20–23)
| Chapter | In one line | Builds on |
|---|---|---|
| [[20 Source Notes\|20 · Sampling and data]] | Choose a fair sample, summarise data by location and spread, read charts, and spot outliers and correlation. |  |
| [[21 Source Notes\|21 · Probability]] | Combine probabilities with the addition and multiplication rules, using Venn diagrams, tree diagrams and conditional probability. | [[20 Source Notes\|20]] |
| [[22 Source Notes\|22 · The binomial distribution and hypothesis testing]] | $B(n, p)$ counts successes in $n$ independent trials; hypothesis tests decide whether data are surprising under $H_0$. | [[21 Source Notes\|21]], [[08 Source Notes\|8]] |
| [[23 Source Notes\|23 · The normal distribution]] | $N(\mu, \sigma^2)$ is the bell curve; standardise with $Z = \frac{X - \mu}{\sigma}$, approximate binomials, and test means. | [[22 Source Notes\|22]] |

## A-level Mechanics (chapters 24–27)
| Chapter | In one line | Builds on |
|---|---|---|
| [[24 Source Notes\|24 · Kinematics]] | Describe motion with displacement, velocity and acceleration; use suvat for constant acceleration and calculus otherwise. | [[11 Source Notes\|11]], [[12 Source Notes\|12]], [[13 Source Notes\|13]] |
| [[25 Source Notes\|25 · Forces and Newton's laws]] | Draw a force diagram, resolve, and apply $F = ma$ to particles, connected particles and pulleys. | [[24 Source Notes\|24]], [[13 Source Notes\|13]] |
| [[26 Source Notes\|26 · Projectiles]] | Treat horizontal and vertical motion separately: constant horizontal velocity, constant downward acceleration $g$. | [[24 Source Notes\|24]], [[16 Source Notes\|16]] |
| [[27 Source Notes\|27 · Moments and friction]] | Friction opposes motion up to $\mu R$; moments measure turning, and a rigid body in equilibrium has zero resultant force and zero total moment. | [[25 Source Notes\|25]] |

## A-level Further Mathematics (chapters 28–36)
| Chapter | In one line | Builds on |
|---|---|---|
| [[28 Source Notes\|28 · Complex numbers]] | $i^2 = -1$ extends the reals; work in Cartesian, modulus–argument and exponential form, use Argand diagrams, de Moivre and roots of unity. | [[03 Source Notes\|3]], [[16 Source Notes\|16]] |
| [[29 Source Notes\|29 · Matrices]] | Matrices store linear maps; multiply, find determinants and inverses, and use them for transformations and simultaneous equations. | [[13 Source Notes\|13]] |
| [[30 Source Notes\|30 · Induction, series and roots of polynomials]] | Prove statements for all $n$ by induction, sum series with standard results and the method of differences, and link roots to coefficients. | [[01 Source Notes\|1]], [[15 Source Notes\|15]], [[05 Source Notes\|5]] |
| [[31 Source Notes\|31 · Further vectors]] | Use the scalar and vector products to find angles, normals, lines and planes in 3D, and distances between them. | [[13 Source Notes\|13]], [[29 Source Notes\|29]] |
| [[32 Source Notes\|32 · Maclaurin series and limits]] | Approximate functions by polynomials built from their derivatives at 0, combine standard series, and use them to find limits. | [[17 Source Notes\|17]], [[15 Source Notes\|15]] |
| [[33 Source Notes\|33 · Polar coordinates]] | Describe points by distance $r$ and angle $\theta$; sketch polar curves and find areas with $\frac12\int r^2d\theta$. | [[16 Source Notes\|16]], [[18 Source Notes\|18]] |
| [[34 Source Notes\|34 · Hyperbolic functions]] | $\sinh$, $\cosh$ and $\tanh$ are built from $e^x$; they have identities like trig, logarithmic inverses, and simple derivatives. | [[10 Source Notes\|10]], [[17 Source Notes\|17]] |
| [[35 Source Notes\|35 · Further calculus]] | Integrate with inverse trig and hyperbolic results, find volumes about either axis, mean values, arc lengths and surface areas. | [[18 Source Notes\|18]], [[34 Source Notes\|34]] |
| [[36 Source Notes\|36 · Differential equations]] | Solve first-order equations with integrating factors and second-order linear equations with the auxiliary equation; model oscillations and coupled systems. | [[18 Source Notes\|18]], [[28 Source Notes\|28]], [[34 Source Notes\|34]] |

## University Year 1 (chapters 37–46)
| Chapter | In one line | Builds on |
|---|---|---|
| [[37 Source Notes\|37 · Logic, sets and proof]] | The language of university maths: propositions, quantifiers, sets, functions and relations, and how to write proofs with them. | [[01 Source Notes\|1]], [[14 Source Notes\|14]] |
| [[38 Source Notes\|38 · Sequences and limits]] | The $\varepsilon$–$N$ definition makes "tends to" precise; use algebra of limits, the squeeze theorem, monotone convergence and completeness. | [[37 Source Notes\|37]], [[15 Source Notes\|15]] |
| [[39 Source Notes\|39 · Series and convergence]] | An infinite series converges if its partial sums do; test with comparison, ratio, root, integral and alternating series tests, and find radii of convergence. | [[38 Source Notes\|38]], [[32 Source Notes\|32]] |
| [[40 Source Notes\|40 · Continuity, differentiability and the mean value theorem]] | Make continuity and derivatives precise, then use the intermediate value theorem, Rolle, the mean value theorem, L'Hôpital and Taylor's theorem. | [[38 Source Notes\|38]], [[32 Source Notes\|32]] |
| [[41 Source Notes\|41 · Integration techniques and applications]] | Riemann sums define the integral; trig substitutions, partial fractions and numerical rules handle hard integrals; improper integrals and applications follow. | [[35 Source Notes\|35]], [[40 Source Notes\|40]] |
| [[42 Source Notes\|42 · Linear systems and vector spaces]] | Solve linear systems by row reduction, then generalise to vector spaces: span, independence, basis, dimension, rank and nullity. | [[29 Source Notes\|29]], [[37 Source Notes\|37]] |
| [[43 Source Notes\|43 · Eigenvalues and diagonalisation]] | Eigenvectors are directions a matrix only stretches; find them from the characteristic polynomial and use them to diagonalise, take powers and solve systems. | [[42 Source Notes\|42]] |
| [[44 Source Notes\|44 · Ordinary differential equations]] | Classify ODEs, solve exact and Bernoulli equations, use variation of parameters, solve linear systems with eigenvalues, and analyse phase planes. | [[36 Source Notes\|36]], [[43 Source Notes\|43]] |
| [[45 Source Notes\|45 · Probability and random variables]] | Build probability from axioms, then work with discrete and continuous random variables, their expectation, variance and standard distributions. | [[21 Source Notes\|21]], [[23 Source Notes\|23]], [[41 Source Notes\|41]] |
| [[46 Source Notes\|46 · Groups]] | A group is a set with an associative operation, identity and inverses; study subgroups, orders, Lagrange's theorem, homomorphisms and symmetry. | [[37 Source Notes\|37]], [[29 Source Notes\|29]] |

## University Year 2 (chapters 47–55)
| Chapter | In one line | Builds on |
|---|---|---|
| [[47 Source Notes\|47 · Multivariable calculus]] | Partial derivatives, gradients and the multivariable chain rule; classify critical points with the Hessian, optimise with Lagrange multipliers, and evaluate double and triple integrals. | [[17 Source Notes\|17]], [[41 Source Notes\|41]], [[43 Source Notes\|43]] |
| [[48 Source Notes\|48 · Vector calculus]] | Div, grad and curl; line and surface integrals; and the theorems of Green, Stokes and Gauss that link them. | [[47 Source Notes\|47]], [[31 Source Notes\|31]] |
| [[49 Source Notes\|49 · Complex analysis]] | Holomorphic functions satisfy the Cauchy–Riemann equations; contour integrals, Cauchy's theorem, Laurent series and residues evaluate hard real integrals. | [[28 Source Notes\|28]], [[39 Source Notes\|39]], [[48 Source Notes\|48]] |
| [[50 Source Notes\|50 · Inner product spaces]] | Inner products give lengths and angles in any vector space; use orthonormal bases, Gram–Schmidt, projections, least squares and the spectral theorem. | [[42 Source Notes\|42]], [[43 Source Notes\|43]] |
| [[51 Source Notes\|51 · Rings and fields]] | Rings have addition and multiplication; study integral domains, ideals, quotient rings, Euclidean domains, polynomial rings and fields. | [[46 Source Notes\|46]] |
| [[52 Source Notes\|52 · Joint distributions and limit theorems]] | Handle several random variables with joint, marginal and conditional distributions, covariance and correlation; then the law of large numbers and central limit theorem. | [[45 Source Notes\|45]], [[47 Source Notes\|47]] |
| [[53 Source Notes\|53 · Statistical inference]] | Estimate parameters with good estimators, build confidence intervals, and test hypotheses with $z$, $t$, $\chi^2$ and $F$ tests, understanding errors and power. | [[52 Source Notes\|52]], [[23 Source Notes\|23]] |
| [[54 Source Notes\|54 · Fourier series and PDEs]] | Write periodic functions as sums of sines and cosines, then solve the heat, wave and Laplace equations by separation of variables. | [[41 Source Notes\|41]], [[44 Source Notes\|44]], [[50 Source Notes\|50]] |
| [[55 Source Notes\|55 · Numerical analysis]] | Understand floating-point error, analyse convergence of root-finders, interpolate with polynomials, integrate numerically and solve ODEs and linear systems on a computer. | [[19 Source Notes\|19]], [[40 Source Notes\|40]], [[42 Source Notes\|42]] |

## University Year 3 (chapters 56–62)
| Chapter | In one line | Builds on |
|---|---|---|
| [[56 Source Notes\|56 · Metric spaces and topology]] | Generalise distance: open and closed sets, convergence, continuity, completeness, compactness and connectedness in metric and topological spaces. | [[38 Source Notes\|38]], [[40 Source Notes\|40]] |
| [[57 Source Notes\|57 · Measure and integration]] | Lebesgue measure assigns size to sets; the Lebesgue integral handles limits well, via the monotone and dominated convergence theorems, and leads to $L^p$ spaces. | [[41 Source Notes\|41]], [[56 Source Notes\|56]] |
| [[58 Source Notes\|58 · Galois theory]] | Field extensions, degrees and minimal polynomials; the Galois group of a polynomial and the correspondence between subgroups and intermediate fields, leading to insolvability of the quintic. | [[51 Source Notes\|51]], [[46 Source Notes\|46]] |
| [[59 Source Notes\|59 · Likelihood theory]] | Maximum likelihood estimation, the score and Fisher information, the Cramér–Rao bound, asymptotic normality of the MLE, and likelihood ratio tests. | [[53 Source Notes\|53]], [[47 Source Notes\|47]] |
| [[60 Source Notes\|60 · Bayesian statistics]] | Treat parameters as random: combine a prior with the likelihood to get a posterior, use conjugate families, credible intervals, predictive distributions, Bayes factors and MCMC. | [[59 Source Notes\|59]], [[45 Source Notes\|45]] |
| [[61 Source Notes\|61 · Linear models]] | Fit $\mathbf y = X\boldsymbol\beta + \boldsymbol\varepsilon$ by least squares; know the distribution of the estimates, test and compare models, check assumptions and extend to GLMs. | [[50 Source Notes\|50]], [[53 Source Notes\|53]] |
| [[62 Source Notes\|62 · Markov chains and stochastic processes]] | Markov chains move by a transition matrix; classify states, find stationary distributions, hitting probabilities and limits, then meet Poisson processes and continuous-time chains. | [[45 Source Notes\|45]], [[43 Source Notes\|43]] |

> [!pagefoot]
> [[Explore|← Back to Explore]] [[00 Home|⌂ Home]]
