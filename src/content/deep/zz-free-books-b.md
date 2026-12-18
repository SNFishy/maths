@@ 32
> reading: OpenStax *Calculus Volume 2*, sections 6.3 (Taylor and Maclaurin series) and 6.4 (working with Taylor series); Boelkins, *Active Calculus*, section 8.5
## 32.6 How accurate is a Taylor polynomial? (after OpenStax 6.3)
A Maclaurin polynomial is only useful if you know how far it is from the real function. OpenStax gives **Taylor's theorem with remainder**: if $p_n$ is the degree-$n$ Taylor polynomial of $f$ about $a$, then
$$f(x) - p_n(x) = R_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x - a)^{n+1}$$
for some $c$ between $a$ and $x$. You never find $c$; you bound $|f^{(n+1)}|$ on the interval instead, which gives
$$|R_n(x)| \le \frac{M}{(n+1)!}|x - a|^{n+1}, \qquad M = \max |f^{(n+1)}|.$$
The factorial in the denominator is why Taylor polynomials get good so quickly.

> [!example] Estimating $\sqrt{e}$
> Take $p_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}$ for $e^x$. Then $p_3(0.5) = 1 + 0.5 + 0.125 + 0.0208\overline{3} = 1.6458\overline{3}$.
> Every derivative of $e^x$ is $e^x$, which is at most $e^{0.5} < 2$ on $[0, 0.5]$, so $|R_3(0.5)| \le \dfrac{2}{4!}(0.5)^4 \approx 0.0052$.
> The true value is $e^{0.5} = 1.64872\ldots$, an error of about $0.0029$, inside the bound. ✓

@@ 33
> reading: OpenStax *Calculus Volume 2*, section 7.4 (area and arc length in polar coordinates)
## 33.5 Area in polar coordinates, step by step (after OpenStax 7.4)
OpenStax builds the polar area formula from thin **sectors** instead of rectangles. A sector of radius $r$ and angle $\Delta\theta$ has area $\frac12 r^2 \Delta\theta$, so adding them up and taking the limit gives
$$A = \frac12 \int_\alpha^\beta r^2 \, d\theta.$$
The hard part is almost never the integral. It is choosing $\alpha$ and $\beta$, so always **sketch the curve first** and find where $r = 0$ (where the curve passes through the pole).

> [!example] The cardioid $r = 1 + \cos\theta$
> The curve is traced once for $0 \le \theta \le 2\pi$.
> $A = \frac12 \int_0^{2\pi} (1 + \cos\theta)^2 \, d\theta = \frac12 \int_0^{2\pi} \left(1 + 2\cos\theta + \tfrac12 + \tfrac12\cos 2\theta\right) d\theta = \frac12 \cdot 3\pi = \dfrac{3\pi}{2}$.

> [!example] One petal of $r = \sin 2\theta$
> $r = 0$ at $\theta = 0$ and $\theta = \frac{\pi}{2}$, so one petal is $0 \le \theta \le \frac{\pi}{2}$.
> $A = \frac12 \int_0^{\pi/2} \sin^2 2\theta \, d\theta = \frac14 \int_0^{\pi/2} (1 - \cos 4\theta) \, d\theta = \dfrac{\pi}{8}$.

@@ 35
> reading: OpenStax *Calculus Volume 2*, section 3.7 (improper integrals)
## 35.6 Improper integrals (after OpenStax 3.7)
An integral is **improper** when the interval is infinite or the integrand blows up inside it. OpenStax's rule is to replace the bad point with a letter and take a limit:
$$\int_1^\infty f(x)\,dx = \lim_{t \to \infty} \int_1^t f(x)\,dx, \qquad \int_0^1 f(x)\,dx = \lim_{t \to 0^+} \int_t^1 f(x)\,dx.$$
If the limit exists the integral **converges**; otherwise it **diverges**. The family to memorise is $\int_1^\infty \frac{1}{x^p}\,dx$, which converges exactly when $p > 1$.

> [!example] Three quick cases
> $\int_1^\infty \frac{1}{x^2}\,dx = \lim_{t\to\infty}\left[-\frac1x\right]_1^t = \lim_{t\to\infty}\left(1 - \frac1t\right) = 1$.
> $\int_1^\infty \frac{1}{x}\,dx = \lim_{t\to\infty} \ln t$, which is infinite, so it diverges.
> $\int_0^1 \frac{1}{\sqrt{x}}\,dx = \lim_{t\to 0^+}\left[2\sqrt{x}\right]_t^1 = 2$, even though the integrand is unbounded.

@@ 36
> reading: OpenStax *Calculus Volume 2*, sections 4.2 (direction fields and numerical methods) and 4.4 (the logistic equation); Boelkins, *Active Calculus*, sections 7.2–7.3
## 36.6 Slope fields and Euler's method (after OpenStax 4.2 and *Active Calculus* 7.3)
A first-order equation $\frac{dy}{dx} = f(x, y)$ tells you the gradient of the solution at every point. Drawing a short line of that gradient at each grid point gives a **slope field**, and any solution curve follows the lines. This is how you see what solutions do before you can solve the equation.

**Euler's method** turns the same idea into numbers: from $(x_n, y_n)$ step along the tangent,
$$x_{n+1} = x_n + h, \qquad y_{n+1} = y_n + h\,f(x_n, y_n).$$
Smaller $h$ gives a better answer, and halving $h$ roughly halves the error.

> [!example] Two Euler steps
> $\frac{dy}{dx} = x + y$, $y(0) = 1$, $h = 0.1$.
> $y_1 = 1 + 0.1(0 + 1) = 1.1$, then $y_2 = 1.1 + 0.1(0.1 + 1.1) = 1.22$.
> The exact solution is $y = 2e^x - x - 1$, so $y(0.2) = 1.2428\ldots$. Euler is too low, because the solution curve bends upwards away from each tangent line.

@@ 44
> reading: OpenStax *Calculus Volume 2*, section 4.4 (the logistic equation)
## 44.6 The logistic equation (after OpenStax 4.4)
Exponential growth $P' = kP$ ignores crowding. The **logistic** model adds a carrying capacity $K$:
$$\frac{dP}{dt} = kP\left(1 - \frac{P}{K}\right).$$
The equilibria are $P = 0$ (unstable) and $P = K$ (stable). Separating variables and using partial fractions gives
$$P(t) = \frac{K}{1 + A e^{-kt}}, \qquad A = \frac{K - P_0}{P_0}.$$
Growth is fastest when $P = \frac{K}{2}$, the point of inflection of the S-shaped curve.

> [!example] When does the population reach half capacity?
> $k = 0.5$, $K = 1000$, $P(0) = 100$, so $A = 9$ and $P = \dfrac{1000}{1 + 9e^{-0.5t}}$.
> $P = 500$ when $9e^{-0.5t} = 1$, so $t = 2\ln 9 \approx 4.39$.

@@ 37
> reading: Hammack, *Book of Proof* (3rd ed.), chapters 1 (sets), 2 (logic) and 10 (induction)
## 37.7 Writing proofs that read well (after *Book of Proof*)
*Book of Proof* is as much about **writing** as about logic. Its main rules, in short:

- Start each proof by saying what you assume and what you will show. "Suppose $n$ is odd. We show $n^2$ is odd."
- Introduce every letter before you use it: "Let $k \in \mathbb{Z}$ with $n = 2k + 1$."
- Write in sentences. Symbols like $\Rightarrow$ and $\therefore$ are not a substitute for "so" and "therefore".
- For set equality $A = B$, prove **two** inclusions: $A \subseteq B$ and $B \subseteq A$.
- For induction, state the statement $P(n)$ clearly, then the base case, then the inductive step, and say where you used the hypothesis.

> [!example] Induction: $1 + 3 + 5 + \dots + (2n - 1) = n^2$
> Let $P(n)$ be the statement. $P(1)$: $1 = 1^2$. ✓
> Assume $P(k)$, that is $1 + 3 + \dots + (2k - 1) = k^2$. Adding the next odd number, $1 + 3 + \dots + (2k - 1) + (2k + 1) = k^2 + 2k + 1 = (k + 1)^2$, which is $P(k + 1)$.
> By induction, $P(n)$ holds for every $n \ge 1$. ∎

> [!example] Set equality by two inclusions: $A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$
> If $x$ is in the left side then $x \in A$ and $x$ is in $B$ or $C$; in the first case $x \in A \cap B$, in the second $x \in A \cap C$. So the left side is inside the right side.
> If $x$ is in the right side then $x \in A$ in both cases, and $x \in B$ or $x \in C$, so $x \in B \cup C$. So the right side is inside the left side. ∎

@@ 39
> reading: OpenStax *Calculus Volume 2*, sections 5.3–5.6 (divergence, integral, comparison, alternating, ratio and root tests)
## 39.6 Choosing a convergence test (after OpenStax 5.6)
OpenStax ends its series chapter with a strategy. Ask in this order:

1. Do the terms tend to $0$? If not, the series **diverges** (the divergence test). If they do, you learn nothing yet.
2. Is it a known type? Geometric $\sum r^n$ converges when $|r| < 1$; a $p$-series $\sum \frac{1}{n^p}$ when $p > 1$.
3. Does it look like a known type? Use **comparison** or **limit comparison**.
4. Factorials or $n$th powers? Use the **ratio test**: $L = \lim \left|\frac{a_{n+1}}{a_n}\right|$; $L < 1$ converges, $L > 1$ diverges, $L = 1$ tells you nothing.
5. Signs alternate? Use the **alternating series test**.

> [!example] Two ratio tests
> $\sum \dfrac{n}{2^n}$: $\dfrac{a_{n+1}}{a_n} = \dfrac{n + 1}{2n} \to \dfrac12 < 1$, so it converges (its sum is in fact $2$).
> $\sum \dfrac{n!}{n^n}$: $\dfrac{a_{n+1}}{a_n} = \left(\dfrac{n}{n + 1}\right)^n \to \dfrac1e < 1$, so it converges too.

@@ 40
> reading: OpenStax *Calculus Volume 1*, section 4.4 (the Mean Value Theorem)
## 40.6 The Mean Value Theorem in pictures (after OpenStax 4.4)
OpenStax states the theorem first as a picture: if $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, then somewhere the tangent is **parallel to the chord**:
$$f'(c) = \frac{f(b) - f(a)}{b - a} \quad \text{for some } c \in (a, b).$$
In motion terms, if your average speed on a journey was 50 mph, at some instant your speedometer read exactly 50 mph. The theorem's real power is its consequences: if $f' = 0$ everywhere then $f$ is constant, and if $f' > 0$ then $f$ is increasing.

> [!example] Finding $c$
> $f(x) = x^3$ on $[0, 2]$. Chord gradient $= \dfrac{8 - 0}{2} = 4$. Solve $3c^2 = 4$: $c = \dfrac{2}{\sqrt3} \approx 1.155$, which is inside $(0, 2)$. ✓

@@ 47
> reading: OpenStax *Calculus Volume 3*, section 4.8 (Lagrange multipliers)
## 47.6 Lagrange multipliers (after OpenStax 4.8)
To find the largest or smallest value of $f(x, y)$ on a curve $g(x, y) = k$, OpenStax uses the picture of level curves: at the best point the level curve of $f$ just touches the constraint, so the two gradients are parallel:
$$\nabla f = \lambda \nabla g, \qquad g(x, y) = k.$$
That is three equations in $x$, $y$ and $\lambda$. Solve them, then compare $f$ at every point you find.

> [!example] Biggest rectangle with a fixed fence
> Maximise $f = xy$ subject to $x + 2y = 10$ (a field against a wall, so one long side needs no fence).
> $\nabla f = (y, x)$ and $\nabla g = (1, 2)$, so $y = \lambda$ and $x = 2\lambda$, giving $x = 2y$.
> Then $4y = 10$, so $y = 2.5$, $x = 5$ and the largest area is $12.5$.

@@ 48
> reading: OpenStax *Calculus Volume 3*, section 6.4 (Green's theorem)
## 48.6 Green's theorem as a shortcut (after OpenStax 6.4)
For a simple closed curve $C$ traced anticlockwise around a region $D$,
$$\oint_C P\,dx + Q\,dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA.$$
OpenStax uses it both ways: to turn a hard line integral into an easy double integral, and to find **areas** from a boundary alone, since choosing $P = -\frac{y}{2}$, $Q = \frac{x}{2}$ gives
$$\text{Area}(D) = \frac12 \oint_C x\,dy - y\,dx.$$

> [!example] Area of an ellipse from its boundary
> Parametrise $x = a\cos t$, $y = b\sin t$, $0 \le t \le 2\pi$. Then $x\,dy - y\,dx = ab\cos^2 t\,dt + ab\sin^2 t\,dt = ab\,dt$.
> Area $= \frac12 \int_0^{2\pi} ab\,dt = \pi ab$.
