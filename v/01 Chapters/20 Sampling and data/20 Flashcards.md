---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 20
page: "flashcards"
tags: ["oc/ch20", "oc/flashcards"]
---

> [!site]
> [[00 Home|Maths]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Challenges|Challenges]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Explore]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 20"]]})
```

> [!tabs]
> [[20 Source Notes|Source]] [[20 Simple Notes|Simple]] [[20 Derivations|Proofs]] **Flashcards** [[20 Practice Questions|Questions]] [[20 Exam Paper|Paper]] [[20 Definitions|Defs]] [[20 Equations|Eqns]] [[19 Flashcards|◀ 19]] [[21 Flashcards|21 ▶]]

# 20 · Flashcards

> [!lede]
> 48 flashcards for chapter 20. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch20/definitions
Define: Population::The whole set of items of interest.
Define: Sample::A subset of the population used to gather data.
Define: Sampling frame::A list of the members of the population that can be sampled.
Define: Simple random sampling::A method where every sample of the chosen size is equally likely.
Define: Stratified sampling::Sampling from each subgroup in proportion to its size.
Define: Opportunity sampling::Taking whoever is available at the time.
Define: Variance::The mean squared deviation from the mean, $s^2 = \frac{S_{xx}}{n-1}$ for a sample.
Define: Outlier::A value far from the rest, e.g. beyond $1.5\times$IQR from the quartiles.
Define: Correlation::A measure of linear association between two variables.

## Name the term
#flashcards/oc/ch20/terms
Which term means: The whole set of items of interest.::Population
Which term means: A subset of the population used to gather data.::Sample
Which term means: A list of the members of the population that can be sampled.::Sampling frame
Which term means: A method where every sample of the chosen size is equally likely.::Simple random sampling
Which term means: Sampling from each subgroup in proportion to its size.::Stratified sampling
Which term means: Taking whoever is available at the time.::Opportunity sampling
Which term means: The mean squared deviation from the mean, $s^2 = \frac{S_{xx}}{n-1}$ for a sample.::Variance
Which term means: A value far from the rest, e.g. beyond $1.5\times$IQR from the quartiles.::Outlier
Which term means: A measure of linear association between two variables.::Correlation

## Equations
#flashcards/oc/ch20/equations
Write the equation for: Mean and variance::$\bar x = \frac{\sum x}{n}, \qquad s^2 = \frac{1}{n - 1}\Big(\sum x^2 - \frac{(\sum x)^2}{n}\Big)$
In $\bar x = \frac{\sum x}{n}, \qquad s^2 = \frac{1}{n - 1}\Big(\sum x^2 - \frac{(\sum x)^2}{n}\Big)$, what does each symbol mean?::$n$ is the sample size.
When do you use: Mean and variance?::Use for summary statistics.
Write the equation for: Coding::$y = \frac{x - a}{b} \Rightarrow \bar y = \frac{\bar x - a}{b}, \quad s_y = \frac{s_x}{|b|}$
In $y = \frac{x - a}{b} \Rightarrow \bar y = \frac{\bar x - a}{b}, \quad s_y = \frac{s_x}{|b|}$, what does each symbol mean?::$a$, $b$ are constants.
When do you use: Coding?::Use to simplify calculations.
Write the equation for: Frequency density::$\text{frequency density} = \frac{\text{frequency}}{\text{class width}}$
In $\text{frequency density} = \frac{\text{frequency}}{\text{class width}}$, what does each symbol mean?::classes may have unequal width.
When do you use: Frequency density?::Use for histogram bar heights.

## Key facts
#flashcards/oc/ch20/facts
IQR?::$Q_3 - Q_1$.
Outlier rule with quartiles?::Beyond $1.5\times$IQR from $Q_1$ or $Q_3$.
Histogram bar height?::Frequency density.
Effect on SD of adding 10 to every value?::None.
Sample 20 from 600 boys and 400 girls stratified: boys?::12.
Correlation implies causation?::No.

## Explain why
#flashcards/oc/ch20/why
Why is stratified sampling often better than simple random sampling?::It guarantees each subgroup is represented in proportion, so the sample reflects the population structure and estimates are less variable.
Why does a histogram use frequency density?::With unequal class widths, bar area must show frequency; dividing by width makes area proportional to frequency.

## True or false
#flashcards/oc/ch20/truefalse
True or false: The median is affected by extreme values more than the mean.::False. The mean is more affected.
True or false: Multiplying every value by 3 multiplies the SD by 3.::True. Spread scales.
True or false: A census is always better than a sample.::False. It can be costly, slow, or destroy items being tested.
True or false: Extrapolation is reliable.::False. The relationship may not hold beyond the data.

## Quick questions
#flashcards/oc/ch20/mcq
Data: $\sum x = 50$, $\sum x^2 = 290$, $n = 10$. The variance (divisor $n$) is::$4$ ($\frac{290}{10} - 5^2$.)
Which method is not random?::Quota sampling (Quota sampling chooses people non-randomly.)

## Cause and effect
#flashcards/oc/ch20/cause
What does this lead to: Using an opportunity sample?::The sample is likely to be biased
What does this lead to: Unequal class widths in a histogram?::Heights must be frequency densities
What does this lead to: Value beyond $Q_3 + 1.5\times$IQR?::It is classed as an outlier
What does this lead to: Adding a constant to every value?::The mean shifts, the SD stays the same

## Common mistakes
#flashcards/oc/ch20/mistakes
What is wrong with: "Strong correlation shows $x$ causes $y$."::Correlation does not imply causation; a third factor may drive both.
What is wrong with: "Coding $y = x - 50$ changes the SD."::Subtracting a constant leaves the SD unchanged.

## Sequences
#flashcards/oc/ch20/order
Put in order: Taking a stratified sample::Identify the strata and their sizes → Work out each stratum's proportion of the population → Multiply by the sample size and round → Choose randomly within each stratum → Combine the samples

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
