---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 31
page: "questions"
tags: ["oc/ch31", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 31"]]})
```

> [!tabs]
> [[31 Source Notes|Source]] [[31 Simple Notes|Simple]] [[31 Derivations|Proofs]] [[31 Flashcards|Flashcards]] **Questions** [[31 Exam Paper|Paper]] [[31 Definitions|Defs]] [[31 Equations|Eqns]] [[30 Practice Questions|◀ 30]] [[32 Practice Questions|32 ▶]]

# 31 · Practice Questions

> [!lede]
> 21 questions for chapter 31

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 31})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 31-1
> Find the equation of the plane through $A(1, 0, 2)$, $B(2, 1, 2)$ and $C(1, 1, 3)$. [4]
>
> > [!mine]- Mark scheme
> > - $\overrightarrow{AB} = (1, 1, 0)$, $\overrightarrow{AC} = (0, 1, 1)$ ✓
> > - normal $(1, -1, 1)$ ✓
> > - $x - y + z = d$ ✓
> > - $d = 3$: $x - y + z = 3$ ✓
>
>
> ### Question 31-2
> Why is the angle between a line and a plane $90° - \phi$, where $\phi$ is the angle to the normal? [2]
>
> > [!mine]- Model answer
> > The normal is perpendicular to the plane, so the line's angle to the plane and to the normal add to $90°$.
>
>
> ### Question 31-3
> Why does $\mathbf a\times\mathbf b$ give a normal to a plane containing $\mathbf a$ and $\mathbf b$? [2]
>
> > [!mine]- Model answer
> > The cross product is perpendicular to both vectors, and hence to every combination of them, which is the whole plane's direction.
>
>
> ### Question 31-4
> True or false? $\mathbf a\times\mathbf b = \mathbf b\times\mathbf a$. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** $\mathbf b\times\mathbf a = -\mathbf a\times\mathbf b$.
>
>
> ### Question 31-5
> True or false? $\mathbf a\cdot\mathbf a = |\mathbf a|^2$. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Angle zero.
>
>
> ### Question 31-6
> True or false? Two non-parallel lines in 3D must meet. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They may be skew.
>
>
> ### Question 31-7
> True or false? Parallel vectors have zero cross product. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $\sin0 = 0$.
>
>
> ### Question 31-8
> Find the angle between $\begin{pmatrix}-5 \\ 3 \\ -2\end{pmatrix}$ and $\begin{pmatrix}-1 \\ 5 \\ 1\end{pmatrix}$, in degrees to 1 d.p. [3]
>
> > [!mine]- Worked answer
> > $\mathbf a\cdot\mathbf b = 18$
> > $|\mathbf a| = \sqrt{38}$, $|\mathbf b| = 3 \sqrt{3}$
> > $\cos\theta = 0.5620$, $\theta = 55.8°$
> > **Answer: $55.8°$**
>
>
> ### Question 31-9
> Find $\begin{pmatrix}2 \\ 2 \\ 4\end{pmatrix} \times \begin{pmatrix}-4 \\ 0 \\ -2\end{pmatrix}$. (Type the three components.) [2]
>
> > [!mine]- Worked answer
> > Use the determinant with $\mathbf i, \mathbf j, \mathbf k$ in the top row.
> > $= \begin{pmatrix}-4 \\ -12 \\ 8\end{pmatrix}$
> > **Answer: $\begin{pmatrix}-4 \\ -12 \\ 8\end{pmatrix}$**
>
>
> ### Question 31-10
> Find the Cartesian equation of the plane through $(1, -3, 0)$ with normal $\begin{pmatrix}1 \\ 0 \\ -3\end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > $\mathbf r\cdot\mathbf n = \mathbf a\cdot\mathbf n = 1$
> > $x - 3 z = 1$
> > **Answer: $x - 3 z = 1$**
>
>
> ### Question 31-11
> Find the distance from $(-5, 4, -3)$ to the plane $- 4 x - 4 y + z = -5$. [3]
>
> > [!mine]- Worked answer
> > $d = \dfrac{|ax_0 + by_0 + cz_0 - d|}{\sqrt{a^2 + b^2 + c^2}}$
> > $= \dfrac{6}{\sqrt{33}} = \frac{2 \sqrt{33}}{11}$
> > **Answer: $\frac{2 \sqrt{33}}{11}$**
>
>
> ### Question 31-12
> Find where the line $\mathbf r = \begin{pmatrix}-5 \\ -3 \\ -5\end{pmatrix} + \lambda\begin{pmatrix}-2 \\ 2 \\ 3\end{pmatrix}$ meets the plane $- 3 y - 3 z = 9$. [3]
>
> > [!mine]- Worked answer
> > Substitute the line into the plane.
> > $\lambda = 1$
> > $(-7, -1, -2)$
> > **Answer: $(-7, -1, -2)$**
>
>
> ### Question 31-13
> Find the angle between $\begin{pmatrix}3 \\ 3 \\ 2\end{pmatrix}$ and $\begin{pmatrix}4 \\ 4 \\ -3\end{pmatrix}$, in degrees to 1 d.p. [3]
>
> > [!mine]- Worked answer
> > $\mathbf a\cdot\mathbf b = 18$
> > $|\mathbf a| = \sqrt{22}$, $|\mathbf b| = \sqrt{41}$
> > $\cos\theta = 0.5993$, $\theta = 53.2°$
> > **Answer: $53.2°$**
>
>
> ### Question 31-14
> Find $\begin{pmatrix}-2 \\ 3 \\ -5\end{pmatrix} \times \begin{pmatrix}3 \\ -4 \\ 0\end{pmatrix}$. (Type the three components.) [2]
>
> > [!mine]- Worked answer
> > Use the determinant with $\mathbf i, \mathbf j, \mathbf k$ in the top row.
> > $= \begin{pmatrix}-20 \\ -15 \\ -1\end{pmatrix}$
> > **Answer: $\begin{pmatrix}-20 \\ -15 \\ -1\end{pmatrix}$**
>
>
> ### Question 31-15
> Find the Cartesian equation of the plane through $(1, -4, -1)$ with normal $\begin{pmatrix}-3 \\ -1 \\ 3\end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > $\mathbf r\cdot\mathbf n = \mathbf a\cdot\mathbf n = -2$
> > $- 3 x - y + 3 z = -2$
> > **Answer: $- 3 x - y + 3 z = -2$**
>
>
> ### Question 31-16
> Find the distance from $(-5, -2, -1)$ to the plane $3 x + 4 y - 3 z = 10$. [3]
>
> > [!mine]- Worked answer
> > $d = \dfrac{|ax_0 + by_0 + cz_0 - d|}{\sqrt{a^2 + b^2 + c^2}}$
> > $= \dfrac{30}{\sqrt{34}} = \frac{15 \sqrt{34}}{17}$
> > **Answer: $\frac{15 \sqrt{34}}{17}$**
>
>
> ### Question 31-17
> Find where the line $\mathbf r = \begin{pmatrix}-1 \\ 2 \\ 0\end{pmatrix} + \lambda\begin{pmatrix}2 \\ -1 \\ -3\end{pmatrix}$ meets the plane $3 x - y - z = 5$. [3]
>
> > [!mine]- Worked answer
> > Substitute the line into the plane.
> > $\lambda = 1$
> > $(1, 1, -3)$
> > **Answer: $(1, 1, -3)$**
>
>
> ### Question 31-18
> Find the angle between $\begin{pmatrix}3 \\ 1 \\ 0\end{pmatrix}$ and $\begin{pmatrix}-1 \\ 0 \\ -4\end{pmatrix}$, in degrees to 1 d.p. [3]
>
> > [!mine]- Worked answer
> > $\mathbf a\cdot\mathbf b = -3$
> > $|\mathbf a| = \sqrt{10}$, $|\mathbf b| = \sqrt{17}$
> > $\cos\theta = -0.2301$, $\theta = 103.3°$
> > **Answer: $103.3°$**
>
>
> ### Question 31-19
> Find $\begin{pmatrix}5 \\ -2 \\ 1\end{pmatrix} \times \begin{pmatrix}5 \\ -1 \\ -3\end{pmatrix}$. (Type the three components.) [2]
>
> > [!mine]- Worked answer
> > Use the determinant with $\mathbf i, \mathbf j, \mathbf k$ in the top row.
> > $= \begin{pmatrix}7 \\ 20 \\ 5\end{pmatrix}$
> > **Answer: $\begin{pmatrix}7 \\ 20 \\ 5\end{pmatrix}$**
>
>
> ### Question 31-20
> Find the Cartesian equation of the plane through $(4, 5, -2)$ with normal $\begin{pmatrix}-2 \\ 4 \\ 2\end{pmatrix}$. [2]
>
> > [!mine]- Worked answer
> > $\mathbf r\cdot\mathbf n = \mathbf a\cdot\mathbf n = 8$
> > $- 2 x + 4 y + 2 z = 8$
> > **Answer: $- 2 x + 4 y + 2 z = 8$**
>
>
> ### Question 31-21
> Find the distance from $(3, 5, 4)$ to the plane $x + 2 y + z = 0$. [3]
>
> > [!mine]- Worked answer
> > $d = \dfrac{|ax_0 + by_0 + cz_0 - d|}{\sqrt{a^2 + b^2 + c^2}}$
> > $= \dfrac{17}{\sqrt{6}} = \frac{17 \sqrt{6}}{6}$
> > **Answer: $\frac{17 \sqrt{6}}{6}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
