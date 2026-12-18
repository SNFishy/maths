@@ 1
> reading: Hammack, *Book of Proof* (3rd ed.), chapters 4 (direct proof), 5 (contrapositive) and 6 (contradiction)
## 1.7 Choosing a method (after *Book of Proof*)
Hammack's advice is to decide the method **before** you start writing, by looking at the shape of the statement.

- **Direct proof** of $P \Rightarrow Q$: assume $P$, use definitions, arrive at $Q$. Best when $P$ gives you something to work with, such as "$n$ is odd", which you can rewrite as $n = 2k + 1$.
- **Contrapositive**: prove $\lnot Q \Rightarrow \lnot P$ instead. It is logically the same statement. Use it when $\lnot Q$ is easier to work with than $P$, typically when $Q$ says something *is not* true ("$n$ is not divisible by 3") or when $P$ involves a square or product.
- **Contradiction**: assume the statement is false and reach something impossible. Use it for statements with no obvious "if" part, like "$\sqrt2$ is irrational" or "there are infinitely many primes".

The most useful habit from the book: **write the definitions out in symbols before you start.** "Even" means $n = 2k$ for some integer $k$; "$a \mid b$" means $b = ak$ for some integer $k$. Most short proofs are just definitions joined together.

> [!example] Contrapositive: if $n^2$ is even then $n$ is even
> A direct proof stalls, because $n^2 = 2k$ tells you nothing obvious about $n$. The contrapositive is "if $n$ is odd then $n^2$ is odd". Let $n = 2k + 1$. Then $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, which is odd. Since the contrapositive is true, so is the original. ∎

> [!example] Direct proof with divisibility: if $a \mid b$ and $b \mid c$ then $a \mid c$
> Write out the definitions: $b = ak$ and $c = bm$ for integers $k, m$. Then $c = (ak)m = a(km)$, and $km$ is an integer, so $a \mid c$. ∎

> [!example] Contradiction: no integers $a, b$ satisfy $18a + 6b = 1$
> Suppose they did. The left side is $6(3a + b)$, a multiple of $6$, but $1$ is not a multiple of $6$. Contradiction, so no such integers exist. ∎

@@ 11
> reading: Boelkins, *Active Calculus*, sections 1.1–1.5 and 2.1; OpenStax *Calculus Volume 1*, sections 3.1–3.4
## 11.6 The derivative as a rate of change (after *Active Calculus* and OpenStax)
*Active Calculus* starts not with rules but with a ball thrown upwards. If its height is $s(t)$ metres after $t$ seconds, the **average velocity** on $[a, a + h]$ is
$$\frac{s(a + h) - s(a)}{h},$$
the gradient of the chord. Shrinking $h$ towards $0$ gives the **instantaneous velocity** $s'(a)$: the gradient of the tangent. That limit is the definition of the derivative, and every rule in this chapter is a shortcut for it.

Two readings of the same number are worth keeping apart. **Graphically**, $f'(a)$ is the gradient of the tangent at $x = a$. **In context**, it is a rate with units: if $C(x)$ is the cost in pounds of $x$ kilograms, then $C'(10) = 3.5$ means that at $10$ kg the cost is rising by about £$3.50$ per extra kilogram. OpenStax calls this the derivative "as a rate of change" and uses it for marginal cost and population growth.

The second derivative tells you how the rate itself is changing: for motion, $s''(t)$ is acceleration; on a graph, $f'' > 0$ means the curve bends upwards (concave up).

> [!example] Average and instantaneous velocity
> A ball's height is $s(t) = 20t - 5t^2$. Average velocity on $[1, 1 + h]$:
> $\dfrac{s(1 + h) - s(1)}{h} = \dfrac{20(1 + h) - 5(1 + h)^2 - 15}{h} = \dfrac{10h - 5h^2}{h} = 10 - 5h$.
> As $h \to 0$ this tends to $10$, so the velocity at $t = 1$ is $10$ m/s. Check with the rule: $s'(t) = 20 - 10t$, $s'(1) = 10$. ✓

> [!example] Reading a derivative with units
> The temperature of a cup of tea is $T(t)$ °C after $t$ minutes, and $T'(5) = -2.4$. This says that at $t = 5$ the tea is cooling at $2.4$ °C per minute. Estimate the temperature at $t = 5.5$ if $T(5) = 71$: $T(5.5) \approx 71 + 0.5 \times (-2.4) = 69.8$ °C. This "rate × small change" estimate is the tangent-line approximation of *Active Calculus* 1.8.

@@ 12
> reading: Boelkins, *Active Calculus*, sections 4.1–4.4; OpenStax *Calculus Volume 1*, sections 5.1–5.3
## 12.5 Riemann sums and the Fundamental Theorem (after *Active Calculus*)
*Active Calculus* introduces integration through distance travelled. If a car's velocity is constant, distance is velocity × time: the area of a rectangle under the velocity graph. If velocity changes, cut the time into small pieces, treat velocity as constant on each and add up the rectangles. That sum is a **Riemann sum**:
$$\sum_{i=1}^{n} f(x_i)\,\Delta x, \qquad \Delta x = \frac{b - a}{n}.$$
Using left ends, right ends or midpoints gives slightly different totals; as $n \to \infty$ they all approach the same number, $\displaystyle\int_a^b f(x)\,dx$.

The **Fundamental Theorem of Calculus** says that this limit can be found without any sums: if $F' = f$ then
$$\int_a^b f(x)\,dx = F(b) - F(a).$$
In the velocity picture, $F$ is position and $F(b) - F(a)$ is the change in position, which is exactly the area under the velocity graph. Areas below the axis count as negative (moving backwards).

> [!example] Left and right sums for $\int_0^2 x^2\,dx$ with $n = 4$
> $\Delta x = 0.5$, points $0, 0.5, 1, 1.5, 2$, values $0, 0.25, 1, 2.25, 4$.
> Left sum: $0.5(0 + 0.25 + 1 + 2.25) = 1.75$. Right sum: $0.5(0.25 + 1 + 2.25 + 4) = 3.75$.
> Exact: $\left[\frac{x^3}{3}\right]_0^2 = \frac83 \approx 2.667$, between the two, as it must be for an increasing function.

> [!example] Displacement and distance
> A particle has velocity $v(t) = t^2 - 4t + 3$ m/s for $0 \le t \le 3$. Displacement: $\int_0^3 v\,dt = [\tfrac{t^3}{3} - 2t^2 + 3t]_0^3 = 9 - 18 + 9 = 0$: it ends where it started. But $v < 0$ on $(1, 3)$, so the **distance** is $\int_0^1 v\,dt - \int_1^3 v\,dt = \frac43 + \frac43 = \frac83$ m.

@@ 15
> reading: OpenStax *Calculus Volume 2*, sections 5.1–5.2; *Active Calculus*, section 8.3 (geometric series)
## 15.6 When does an infinite sum make sense? (after OpenStax)
OpenStax defines an infinite series $\sum a_n$ through its **partial sums** $S_N = a_1 + \dots + a_N$. The series **converges** to $S$ if $S_N \to S$; otherwise it **diverges**. For a geometric series with first term $a$ and ratio $r$,
$$S_N = a\,\frac{1 - r^N}{1 - r} \to \frac{a}{1 - r} \quad\text{exactly when } |r| < 1,$$
because $r^N \to 0$ only then. If $|r| \ge 1$ the terms do not shrink to zero and the sum cannot settle.

*Active Calculus* uses this to explain recurring decimals and drug doses: a repeated dose with a fixed fraction remaining each time is a geometric series, and the long-run level is its sum to infinity.

> [!example] Recurring decimal as a geometric series
> $0.\overline{36} = 0.36 + 0.0036 + \dots$, so $a = 0.36$, $r = 0.01$: sum $= \dfrac{0.36}{0.99} = \dfrac{4}{11}$.

> [!example] Repeated doses
> A patient takes $100$ mg every day and $25\%$ of the drug in the body remains after each day. Just after the $n$th dose the amount is $100(1 + 0.25 + \dots + 0.25^{n-1})$. In the long run this tends to $\dfrac{100}{1 - 0.25} = 133\tfrac13$ mg.

@@ 17
> reading: *Active Calculus*, sections 2.2–2.7, 3.1 and 3.5; OpenStax *Calculus Volume 1*, sections 3.5–3.9 and 4.1
## 17.6 Related rates (after OpenStax and *Active Calculus*)
In a related-rates problem two quantities are linked by an equation and both change with time. Differentiate the equation **with respect to $t$** (chain rule on every variable), then substitute the values at the instant you care about. OpenStax's four-step method: draw and label a diagram; write an equation linking the variables; differentiate with respect to $t$; substitute and solve. Substitute numbers only **after** differentiating, otherwise you lose the variables you need.

> [!example] A ladder sliding down a wall
> A $5$ m ladder leans on a wall. The foot slides away at $0.5$ m/s. How fast is the top sliding down when the foot is $3$ m from the wall?
> $x^2 + y^2 = 25$, so $2x\dfrac{dx}{dt} + 2y\dfrac{dy}{dt} = 0$. When $x = 3$, $y = 4$: $2(3)(0.5) + 2(4)\dfrac{dy}{dt} = 0$, so $\dfrac{dy}{dt} = -0.375$ m/s. The top slides down at $0.375$ m/s.

> [!example] Filling a cone
> Water flows at $2$ cm³/s into an inverted cone with height $12$ cm and top radius $4$ cm. How fast is the depth rising when the depth is $6$ cm?
> Similar triangles give $r = \frac{h}{3}$, so $V = \frac13\pi r^2 h = \frac{\pi h^3}{27}$ and $\dfrac{dV}{dt} = \frac{\pi h^2}{9}\dfrac{dh}{dt}$. At $h = 6$: $2 = 4\pi\dfrac{dh}{dt}$, so $\dfrac{dh}{dt} = \dfrac{1}{2\pi} \approx 0.159$ cm/s.

@@ 18
> reading: *Active Calculus*, sections 5.3–5.5 and 6.1–6.2; OpenStax *Calculus Volume 2*, sections 2.1–2.3 and 3.1–3.4
## 18.7 Which technique? (after *Active Calculus* 5.5)
*Active Calculus* ends its techniques chapter with a decision list rather than a new method. Before integrating, ask in this order:

1. **Is it a standard integral**, or one after simplifying (expand brackets, split a fraction, use an identity)?
2. **Is there a function and its derivative?** If the integrand looks like $g(f(x))f'(x)$, substitute $u = f(x)$.
3. **Is it a product of unlike types** (polynomial × exponential, polynomial × trig, anything × $\ln x$)? Use parts, choosing $u$ as the factor that gets simpler when differentiated (with $\ln x$ always as $u$).
4. **Is it a rational function?** Divide if the top's degree is at least the bottom's, then use partial fractions.

> [!example] Sorting four integrals
> $\int x e^{x^2}dx$: the derivative of $x^2$ is there, so $u = x^2$ gives $\tfrac12 e^{x^2} + c$.
> $\int x e^{x}dx$: a product with no inner derivative, so parts: $xe^x - e^x + c$.
> $\int \dfrac{3}{(x - 1)(x + 2)}dx$: partial fractions $\dfrac{1}{x - 1} - \dfrac{1}{x + 2}$, giving $\ln\left|\dfrac{x - 1}{x + 2}\right| + c$.
> $\int \sin^2 x\,dx$: an identity first, $\sin^2 x = \tfrac12(1 - \cos 2x)$, giving $\tfrac{x}{2} - \tfrac{\sin 2x}{4} + c$.

> [!example] Volume by slicing (OpenStax 2.2)
> Rotate $y = \sqrt{x}$, $0 \le x \le 4$, about the $x$-axis. Each slice is a disc of radius $\sqrt x$, so $V = \int_0^4 \pi x\,dx = \pi\left[\frac{x^2}{2}\right]_0^4 = 8\pi$.

@@ 19
> reading: *Active Calculus*, section 5.6 (numerical integration); OpenStax *Calculus Volume 1*, section 4.9 (Newton's method), and *Volume 2*, section 3.6
## 19.7 How good is the approximation? (after *Active Calculus* 5.6)
*Active Calculus* compares the left, right, midpoint and trapezium rules on the same integral and notices a pattern: the trapezium rule over-estimates when the curve is **concave up** (chords lie above the curve) and under-estimates when it is **concave down**. The midpoint rule does the opposite, and its error is roughly half the size. Doubling the number of strips cuts the trapezium error by about a factor of four.

OpenStax's Newton's method section adds the matching warning for root-finding: the method converges very fast near a simple root, but can fail if the starting point is near a stationary point (the tangent is almost flat and sends you far away).

> [!example] Trapezium versus midpoint
> $\int_1^2 \frac1x\,dx = \ln 2 \approx 0.693147$. With $2$ strips ($h = 0.5$):
> Trapezium: $\frac{0.5}{2}\left(1 + 2 \times \tfrac23 + 0.5\right) = 0.708333$ (too big: $\frac1x$ is concave up).
> Midpoint: $0.5\left(\tfrac{1}{1.25} + \tfrac{1}{1.75}\right) = 0.685714$ (too small).
> Errors: $+0.0152$ and $-0.0074$, about $2 : 1$, as the book predicts.
