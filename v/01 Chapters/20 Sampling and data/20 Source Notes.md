---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 20
page: "source"
tags: ["oc/ch20", "oc/source"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> **Source** [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Source Notes|◀ 19]] [[21 Source Notes|21 ▶]]

# 20 · Sampling and data

> [!lede]
> The full notes for chapter 20, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 20 · Source Notes
> Written for this site from the OCR A-level Mathematics specification (H240), the OCR large data set guidance and Core Statistics, with worked examples and exam links.
>
> **Read alongside:** Wasserman, *All of Statistics*, chapter 7 (empirical distribution functions); Wood, *Core Statistics*, chapter 1 (means and variances).

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 20})
```

## Contents
[[#20.1 Populations and samples|20.1]] · [[#20.2 Measures of location and spread|20.2]] · [[#20.3 Coding|20.3]] · [[#20.4 Diagrams and outliers|20.4]] · [[#20.5 Bivariate data|20.5]]

## 20.1 Populations and samples

> [!sec]- Read 20.1
> A **population** is the whole group of interest; a **census** measures all of it, a **sample** only part. The **sampling frame** lists the members you can sample from. Methods: **simple random** (every sample of size $n$ equally likely), **systematic** (every $k$th from a random start), **stratified** (sample each group in proportion), **quota** (fill quotas non-randomly), **opportunity** (whoever is available) and **cluster**. Random methods reduce **bias**.
>
> Bias creeps in through the **frame** (who can be picked) and the **method** (who actually is). Stratified sampling takes each group in proportion to its size; quota sampling does the same without random selection, so it is quick but can be biased; opportunity sampling uses whoever is available; systematic sampling takes every $k$th member after a random start; cluster sampling picks whole groups at random.
>
> > [!example] Stratified sample
> > A school has 420 pupils in years 7–9 and 280 in years 10–11. A stratified sample of 50 takes $50 \times \frac{420}{700} = 30$ from the younger group and $20$ from the older.


## 20.2 Measures of location and spread

> [!sec]- Read 20.2
> Mean $\bar x = \frac{\sum x}{n}$, median (middle value), mode. Spread: range, interquartile range $Q_3 - Q_1$, variance $s^2 = \frac{S_{xx}}{n - 1}$ (OCR may use $\frac{S_{xx}}{n}$; state which) where $S_{xx} = \sum x^2 - \frac{(\sum x)^2}{n}$, standard deviation $s$. For grouped data use midpoints and interpolate for the median.
>
> Useful formulae: $S_{xx} = \sum(x - \bar x)^2 = \sum x^2 - n\bar x^2$, and variance $= \frac{\sum x^2}{n} - \bar x^2$ ("mean of the squares minus square of the mean"). For grouped data use class midpoints, which makes the answers estimates. The median is resistant to outliers; the mean is not, so for skewed data quote the median and IQR.
>
> > [!example] Mean and standard deviation from summaries
> > $n = 20$, $\sum x = 340$, $\sum x^2 = 6120$. $\bar x = 17$; variance $= \frac{6120}{20} - 289 = 17$, so $\sigma = 4.12$ (or $s^2 = \frac{6120 - 20\cdot289}{19} = 17.9$, $s = 4.23$).


## 20.3 Coding

> [!sec]- Read 20.3
> If $y = \frac{x - a}{b}$ then $\bar y = \frac{\bar x - a}{b}$ and $s_y = \frac{s_x}{|b|}$. Adding a constant shifts location but not spread.
>
> > [!example] Coding
> > Data are coded with $y = \frac{x - 50}{5}$, giving $\bar y = 2.4$ and $s_y = 1.6$. Then $\bar x = 5\times2.4 + 50 = 62$ and $s_x = 5\times1.6 = 8$.


## 20.4 Diagrams and outliers

> [!sec]- Read 20.4
> Histograms plot **frequency density** = frequency ÷ class width, so area ∝ frequency. Box plots show quartiles and outliers; cumulative frequency graphs give medians and quartiles. An **outlier** is commonly more than $1.5\times$IQR beyond a quartile, or more than 2 standard deviations from the mean.
>
> > [!example] Outlier check
> > $Q_1 = 12$, $Q_3 = 20$: IQR $= 8$, fences $0$ and $32$. A value of 35 is an outlier.
>
> > [!example] Reading a histogram
> > A class $10 \le t < 25$ has frequency density $2.4$. Its frequency is $2.4 \times 15 = 36$. If a bar of width $5$ and frequency $20$ is drawn $4$ cm tall, then $1$ cm represents a frequency density of $1$; check the scale from one known bar before using it on others.
>
> Skewness from a box plot: if $Q_3 - Q_2 > Q_2 - Q_1$ the data are **positively skewed** (tail to the right), and typically mean > median.


## 20.5 Bivariate data

> [!sec]- Read 20.5
> A scatter diagram shows two variables. **Correlation** measures linear association; it does not imply causation. The regression line of $y$ on $x$ predicts $y$; predictions outside the data range (**extrapolation**) are unreliable.
>
> The product moment correlation coefficient $r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}$ lies between $-1$ and $1$. The least squares regression line of $y$ on $x$ is $y = a + bx$ with $b = \frac{S_{xy}}{S_{xx}}$ and passes through $(\bar x, \bar y)$. Interpret $b$ in context ("each extra hour of revision adds about $b$ marks").
>
> > [!example] Interpolation vs extrapolation
> > A line fitted for temperatures from 5 °C to 25 °C should not be used to predict at 40 °C: nothing in the data says the relationship continues. A strong correlation between ice-cream sales and sunburn does not mean one causes the other (both depend on sunshine).

## Key Terms

[[20 Definitions#Population|population]], [[20 Definitions#Sample|sample]], [[20 Definitions#Sampling frame|sampling frame]], [[20 Definitions#Simple random sampling|simple random sampling]], [[20 Definitions#Stratified sampling|stratified sampling]], [[20 Definitions#Opportunity sampling|opportunity sampling]], [[20 Definitions#Variance|variance]], [[20 Definitions#Outlier|outlier]], [[20 Definitions#Correlation|correlation]]

## Summary

Choose a fair sample, summarise data by location and spread, read charts, and spot outliers and correlation.

---
Worked problems are in [[20 Practice Questions]] and the chapter paper is [[20 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 20})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 20, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
