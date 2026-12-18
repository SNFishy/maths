---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 20
page: "questions"
tags: ["oc/ch20", "oc/questions"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] [[20 Flashcards|Flashcards]] **Questions** [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Practice Questions|◀ 19]] [[21 Practice Questions|21 ▶]]

# 20 · Practice Questions

> [!lede]
> 21 questions for chapter 20

> [!about]- How this page works
> 7 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 20})
```

> [!list]- Show all 21 questions as one long list (for searching or printing)
> ### Question 20-1
> A sample has $n = 8$, $\sum x = 96$, $\sum x^2 = 1240$. Find the mean and the standard deviation (divisor $n$). [3]
>
> > [!mine]- Mark scheme
> > - $\bar x = 12$ ✓
> > - variance $= \frac{1240}{8} - 144 = 11$ ✓
> > - SD $= \sqrt{11} \approx 3.32$ ✓
>
>
> ### Question 20-2
> Why is stratified sampling often better than simple random sampling? [2]
>
> > [!mine]- Model answer
> > It guarantees each subgroup is represented in proportion, so the sample reflects the population structure and estimates are less variable.
>
>
> ### Question 20-3
> Why does a histogram use frequency density? [2]
>
> > [!mine]- Model answer
> > With unequal class widths, bar area must show frequency; dividing by width makes area proportional to frequency.
>
>
> ### Question 20-4
> True or false? The median is affected by extreme values more than the mean. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The mean is more affected.
>
>
> ### Question 20-5
> True or false? Multiplying every value by 3 multiplies the SD by 3. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Spread scales.
>
>
> ### Question 20-6
> True or false? A census is always better than a sample. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It can be costly, slow, or destroy items being tested.
>
>
> ### Question 20-7
> True or false? Extrapolation is reliable. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The relationship may not hold beyond the data.
>
>
> ### Question 20-8
> For $39$ values, $\sum x = 1298$ and $\sum x^2 = 51612$. Find the mean. [1]
>
> > [!mine]- Worked answer
> > $\bar x = \dfrac{1298}{39} = 33.28$
> > **Answer: $33.28$**
>
>
> ### Question 20-9
> Find the interquartile range of: 8, 12, 23, 33, 35, 38, 42, 42, 46, 54, 60. (Use the medians of the lower and upper halves.) [2]
>
> > [!mine]- Worked answer
> > $Q_1 = 23$, $Q_3 = 46$
> > IQR $= 23$
> > **Answer: $23$**
>
>
> ### Question 20-10
> A data set has $Q_1 = 15$ and $Q_3 = 30$. Using the rule '1.5 × IQR beyond the quartiles', find the lower limit for outliers. [2]
>
> > [!mine]- Worked answer
> > IQR $= 15$
> > $Q_1 - 1.5\times 15 = -7.5$
> > **Answer: $-7.5$**
>
>
> ### Question 20-11
> Data are coded with $y = \dfrac{x  - 33}{10}$. The coded data have mean $7$ and standard deviation $9$. Find the mean of $x$. [2]
>
> > [!mine]- Worked answer
> > $x = 10y  + 33$
> > Apply the same change to the mean.
> > $= 103$
> > **Answer: $103$**
>
>
> ### Question 20-12
> Grouped data (class: frequency) — 0–10: 9, 10–20: 11, 20–30: 15, 30–40: 12, 40–50: 15, 50–60: 8. Estimate the median by linear interpolation, to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $n = 70$, median position $35$
> > Median class starts at $20$ with cumulative frequency before it $20$
> > $= 20 + \dfrac{15}{15}\times 10 = 30$
> > **Answer: $30$**
>
>
> ### Question 20-13
> For $24$ values, $\sum x = 941$ and $\sum x^2 = 40675$. Find the mean. [1]
>
> > [!mine]- Worked answer
> > $\bar x = \dfrac{941}{24} = 39.21$
> > **Answer: $39.21$**
>
>
> ### Question 20-14
> Find the interquartile range of: 3, 9, 11, 17, 20, 24, 29, 36, 41, 46, 46, 50, 57. (Use the medians of the lower and upper halves.) [2]
>
> > [!mine]- Worked answer
> > $Q_1 = 14$, $Q_3 = 46$
> > IQR $= 32$
> > **Answer: $32$**
>
>
> ### Question 20-15
> A data set has $Q_1 = 29$ and $Q_3 = 39$. Using the rule '1.5 × IQR beyond the quartiles', find the upper limit for outliers. [2]
>
> > [!mine]- Worked answer
> > IQR $= 10$
> > $Q_3 + 1.5\times 10 = 54$
> > **Answer: $54$**
>
>
> ### Question 20-16
> Data are coded with $y = \dfrac{x  + 16}{10}$. The coded data have mean $8$ and standard deviation $8$. Find the mean of $x$. [2]
>
> > [!mine]- Worked answer
> > $x = 10y  - 16$
> > Apply the same change to the mean.
> > $= 64$
> > **Answer: $64$**
>
>
> ### Question 20-17
> Grouped data (class: frequency) — 0–20: 10, 20–40: 6, 40–60: 6, 60–80: 3, 80–100: 19, 100–120: 5. Estimate the median by linear interpolation, to 3 s.f. [3]
>
> > [!mine]- Worked answer
> > $n = 49$, median position $24.5$
> > Median class starts at $60$ with cumulative frequency before it $22$
> > $= 60 + \dfrac{2.5}{3}\times 20 = 76.7$
> > **Answer: $76.7$**
>
>
> ### Question 20-18
> For $36$ values, $\sum x = 946$ and $\sum x^2 = 34644$. Find the mean. [1]
>
> > [!mine]- Worked answer
> > $\bar x = \dfrac{946}{36} = 26.28$
> > **Answer: $26.28$**
>
>
> ### Question 20-19
> Find the median of: 41, 52, 58, 25, 29, 45, 9. [1]
>
> > [!mine]- Worked answer
> > Order the data.
> > Middle value: 41
> > **Answer: $41$**
>
>
> ### Question 20-20
> A data set has $Q_1 = 32$ and $Q_3 = 40$. Using the rule '1.5 × IQR beyond the quartiles', find the lower limit for outliers. [2]
>
> > [!mine]- Worked answer
> > IQR $= 8$
> > $Q_1 - 1.5\times 8 = 20$
> > **Answer: $20$**
>
>
> ### Question 20-21
> Data are coded with $y = \dfrac{x  + 28}{10}$. The coded data have mean $9$ and standard deviation $5$. Find the mean of $x$. [2]
>
> > [!mine]- Worked answer
> > $x = 10y  - 28$
> > Apply the same change to the mean.
> > $= 62$
> > **Answer: $62$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
