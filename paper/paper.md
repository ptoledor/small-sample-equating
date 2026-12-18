# Item-level mean equating for question-bank exams with small classes: a re-examination

**Pedro Toledo Rivera**

Version 1.0 — December 2026. Revised and extended from an undergraduate engineering thesis report (2022, in Spanish; included in `thesis_2022/`).

---

## Abstract

When an exam is assembled from a question bank, each student answers a different subset of items, so some students
receive harder exams than others by chance. Classical equating corrects for this at the level of whole test forms and
needs large samples or anchor items. For small classes we study simple item-level corrections that estimate each item's
difficulty and subtract it from the scores of the students who received it.

We show that the pairwise estimator proposed in the original thesis is exactly one step of an alternating
least-squares fit of the additive model *score = student effect + item effect*. We then compare it with a naive
item-mean correction, the fully converged additive fit and an empirical-Bayes shrinkage version. The comparison uses a
simulation study (38,400 simulated exams; additive, multiplicative and IRT-type data; 20–300 students) and real grades.

On average the corrections reduce the error of the reported mean score by about 25–40%. Across conditions the gain
ranges from about 55% when per-item noise is low to only a few percent in small, noisy classes. Which estimator is best
depends mainly on the noise:

- **Low noise:** the additive fit, with or without shrinkage, is best.
- **High noise:** the naive item mean is best in most conditions, and the unshrunk additive fit can even be worse than
  no correction.
- **The thesis estimator** is never the best. It trails the best method by 3–4 points of relative RMSE on average.

Balancing the item assignment changes the error by 0–3%.

The repository also provides five simulated example exams with known ground truth for anyone who wants to try
or improve the methods. As an illustration with real grades (one course, 45 students, five tests), the gain is
about 5%. In about 11% of simulated random assignments the
correction made the error worse. The reason is that the tests differ little in difficulty relative to the
student-by-test variation. We give a simple diagnostic that predicts the attainable gain from that ratio. Code, data and
all results are openly available.

**Keywords:** test equating; small samples; question banks; incomplete designs; additive model; shrinkage.

---

## 1. Introduction

Online assessment during and after the COVID-19 pandemic pushed many instructors to build exams from question banks:
each student receives a random subset of items, so that copying and leaked solutions are less useful. The price is
fairness. Items written to be equivalent rarely are, and a student who draws the harder items is penalised for
reasons unrelated to ability.

Large testing programmes handle this with test equating (Kolen & Brennan, 2014; Dorans, Moses & Eignor, 2010;
Livingston, 2014). Whole test forms are placed on a common scale, either by assuming randomly equivalent groups or
through anchor items answered by everyone (the non-equivalent groups with anchor test, NEAT, design). Chile's
university admission tests, for example, equate several forms each year (DEMRE, 2018).

Both approaches struggle in a classroom. With 30 students and many possible forms, most forms are taken by one or two
students, and anchor items are exactly the ones most likely to leak. Small-sample equating has its own literature
(Skaggs, 2005; Kim, von Davier & Haberman, 2008; Babcock, Albano & Raymond, 2012), but it still works at the level of
forms.

The original thesis (Toledo, 2022) proposed equating at the item level instead: if every item is corrected to the same
mean difficulty, every exam built from those items becomes equivalent. This paper re-examines that proposal with a
cleaner formulation, stronger baselines, a larger simulation, a real-data check and open code. The sections are:

- Section 2 states the problem and the estimators.
- Section 3 shows what the thesis estimator is.
- Section 4 discusses the design of the assignment.
- Sections 5 and 6 report the simulation and the real-data study.
- Section 7 gives practical guidance.
- Section 8 lists limitations and corrections to the original report.

## 2. Problem and estimators

There are *n* students and a bank of *Q* items. The binary matrix *X* (n × Q) records the assignment:
*X*<sub>ij</sub> = 1 if student *i* received item *j*. Each student receives *T* items. *E*<sub>ij</sub> is the score of
student *i* on item *j*, observed only where *X*<sub>ij</sub> = 1.

The quantity of interest is the **full-information mean** of student *i*: the mean of *E*<sub>ij</sub> over all *Q*
items, which is what the student would have obtained by answering the whole bank. Every estimator below produces item
effects *d*<sub>j</sub> (positive = easier than average), and the corrected score is

$$\hat s_i = \frac{1}{T}\sum_{j: X_{ij}=1} \left(E_{ij} - d_j\right).$$

We compare these estimators:

- **No correction.** *d* = 0, so the observed mean is reported.
- **Item mean (naive).** *d*<sub>j</sub> is the mean of item *j* among the students who took it, minus the overall
  mean. It is the item-level analogue of random-groups equating and ignores who took each item.
- **Thesis (pairwise).** Algorithm 1 of Toledo (2022). For each item *j*, it averages *E*<sub>ij</sub> −
  *E*<sub>ik</sub> over every student *i* who took *j* and every item *k* that student took, including *k* = *j*.
- **Additive LS.** The model *E*<sub>ij</sub> = *a*<sub>i</sub> + *d*<sub>j</sub> + ε<sub>ij</sub>, fitted by least
  squares on the observed cells with Σ*d*<sub>j</sub> = 0. We use alternating least squares; it matches a direct
  dummy-variable least-squares solve.
- **Additive LS + shrinkage.** The same model with a ridge penalty λΣ*d*<sub>j</sub><sup>2</sup>, where
  λ = σ̂²<sub>ε</sub>/σ̂²<sub>d</sub>. Both variances are estimated from the unpenalised fit by the method of moments.
  The sampling variance of *d̂*<sub>j</sub> is approximated by σ̂²<sub>ε</sub>/*n*<sub>j</sub> · *T*/(*T* − 1). This is
  the empirical-Bayes, or random item effects, version of the model (Efron & Morris, 1975).
- **Bonus only.** Any of the above, but no student's score is lowered. This is the thesis' "Method 2". It is attractive
  in practice because a bonus is easier to accept than a deduction.

Item-response models such as the Rasch model (Rasch, 1960) are the standard tool for binary items. Here item scores
are continuous (0–100 points or grades), and the additive model is the natural linear counterpart. Non-linearity is
tested through the IRT-type data generator in Section 5.

## 3. What the thesis estimator is

**Proposition 1.** If every student answers the same number of items, the thesis estimator equals

$$D_j = \frac{1}{|S_j|}\sum_{i \in S_j}\left(E_{ij} - \bar E_i\right),$$

where *S*<sub>j</sub> is the set of students who took item *j* and *Ē*<sub>i</sub> is the observed mean of student *i*.

*Proof.* For a student *i* in *S*<sub>j</sub>, the inner sum over the student's *T* items is
Σ<sub>k</sub>(*E*<sub>ij</sub> − *E*<sub>ik</sub>) = *T*(*E*<sub>ij</sub> − *Ē*<sub>i</sub>). Every such student contributes
exactly *T* comparisons, so the overall average is the average of *E*<sub>ij</sub> − *Ē*<sub>i</sub> over *S*<sub>j</sub>. ∎

Alternating least squares for the additive model repeats two updates:

- *a*<sub>i</sub> ← mean of (*E*<sub>ij</sub> − *d*<sub>j</sub>) over student *i*'s items;
- *d*<sub>j</sub> ← mean of (*E*<sub>ij</sub> − *a*<sub>i</sub>) over *S*<sub>j</sub>.

Starting from *d* = 0, the first pass gives *a*<sub>i</sub> = *Ē*<sub>i</sub> and *d*<sub>j</sub> = *D*<sub>j</sub>, up to
centring. The thesis estimator is therefore **one ALS step of the additive model**. Two consequences follow.

1. **The self-comparison is what makes the estimator exact.** Including the comparison of an item with itself looks
   like an error at first sight. In fact it is what makes the estimator exact in a complete design. Excluding *k* = *j*
   would inflate every estimate by a factor *T*/(*T* − 1). The 2022 software divided by (number of comparisons − 1),
   which inflates the estimates by a negligible factor; this is removed here.
2. **One step is a partial correction.** The student effect used to adjust item *j* is the student's raw mean, which
   still contains the difficulty of the items they drew. Iterating removes that contamination. With few students and
   much noise, however, each further iteration also fits noise. One step thus sits between the naive item mean, which
   does not adjust for students at all, and the converged fit. Section 5 shows that this middle position is rarely
   optimal.

## 4. Designing the assignment

The thesis measures how evenly item pairs are co-assigned through the matrix *C* = *X*′*X*. Its off-diagonal entry
*C*<sub>jk</sub> counts the students who received both *j* and *k*. The thesis minimises the sum of squared off-diagonal
entries. This is the classical goal of a **balanced incomplete block design** (BIBD; Yates, 1936; Bose, 1939), in which
every pair of treatments (items) appears together in the same number of blocks (students).

**Proposition 2 (lower bound).** Let *P* = *nT*(*T* − 1)/2 be the number of co-assigned pairs and *M* = *Q*(*Q* − 1)/2
the number of item pairs. Write *P* = *bM* + *r* with 0 ≤ *r* < *M*. Then

$$\sum_{j<k} C_{jk}^2 \ge r(b + 1)^2 + (M - r)b^2.$$

Equality holds when a BIBD with these parameters exists.

*Proof.* The *C*<sub>jk</sub> are non-negative integers that sum to *P*. A sum of squares with a fixed total is minimised
by spreading the total as evenly as possible. ∎

With this bound, no solver is needed to obtain an "optimal" benchmark. The original report used a continuous
non-linear solver (CONOPT) on what is an integer problem, so its "optimum" was not guaranteed.

We use a greedy design. For each student, it draws 300 random *T*-subsets and keeps the one that adds the fewest
already-used pairs. The 2022 implementation of this greedy step kept the second-best candidate instead of the best; this
is fixed.

The thesis also gives a sizing rule from the same counting. The average pair redundancy is
*R* = *nT*(*T* − 1)/(*Q*(*Q* − 1)). For given *n* and *T*, the bank size that targets redundancy *R* therefore solves
*Q*(*Q* − 1) = *nT*(*T* − 1)/*R*.

## 5. Simulation study

**Data generators.** Item scores are on 0–100. Gaussian noise (σ = 5 or 15) is added, and scores are clipped to [0, 100].

- **additive:** student level ~ N(60, 12²) and item effect ~ N(0, 10²). This is the model behind the method, so it is
  the favourable case.
- **multiplicative:** 100 · *r*<sub>i</sub> · *f*<sub>j</sub>, with *r* ~ U(0.3, 1) and *f* ~ U(0.45, 1). This is the
  generator of the original report.
- **irt:** 100 · logistic(1.7 *a*<sub>j</sub>(θ<sub>i</sub> − *b*<sub>j</sub>)), with θ ~ N(0, 1), *b* ~ N(0, 0.8²)
  and *a* ~ lognormal(0, 0.35²). This is a 2PL-type expected score with item-specific discrimination, so the additive
  model is misspecified.

**Factors.** The simulation crosses five factors:

- students *n* ∈ {20, 45, 100, 300};
- bank size *Q* ∈ {10, 20};
- items per student *T* ∈ {3, 5};
- design ∈ {random, balanced};
- noise σ ∈ {5, 15}.

Together with the three generators, this gives 192 cells × 200 replications = 38,400 simulated exams.

The criterion is the root mean squared error (RMSE) between corrected and full-information means. We report it
relative to the RMSE without correction, as a ratio of mean RMSEs (lower is better). With few students and a large
bank, some items may go unanswered: this happens in 56% of random assignments with *n* = 20, *Q* = 20, *T* = 3, and in
6% or fewer of the other cells checked. The target still includes those items, which no method can correct. This
slightly penalises all methods equally in those cells.

**Results.**

*Table 1. Relative RMSE by data generator (all other factors averaged).*

| Method | additive | irt | multiplicative |
|---|---|---|---|
| Thesis (one-step pairwise) | 0.747 | 0.648 | 0.755 |
| Item mean (naive) | 0.730 | 0.648 | 0.756 |
| Additive LS | 0.737 | 0.613 | 0.748 |
| Additive LS + shrinkage | **0.724** | **0.610** | **0.736** |
| Thesis, bonus only | 0.887 | 0.845 | 0.890 |
| Shrunk, bonus only | 0.879 | 0.832 | 0.883 |

*Table 2. Relative RMSE by class size and noise level (all generators).*

| Students / noise σ | Thesis | Item mean | Additive LS | Additive LS + shrinkage |
|---|---|---|---|---|
| 20 / 5 | 0.618 | 0.729 | 0.562 | **0.555** |
| 20 / 15 | 0.859 | **0.847** | 0.903 | 0.855 |
| 45 / 5 | 0.562 | 0.578 | **0.509** | **0.509** |
| 45 / 15 | 0.813 | **0.786** | 0.812 | 0.804 |
| 100 / 5 | 0.540 | 0.520 | **0.491** | **0.491** |
| 100 / 15 | 0.794 | **0.771** | 0.783 | 0.782 |
| 300 / 5 | 0.528 | 0.492 | **0.481** | **0.481** |
| 300 / 15 | 0.787 | **0.768** | 0.772 | 0.772 |

![Relative RMSE versus class size](figures/fig1_class_size.png)

*Figure 1. Relative RMSE versus number of students, by data generator (noise levels averaged).*

The main findings:

1. **The size of the gain depends on the noise.** Corrections cut the error by about half at σ = 5 and by 10–25%
   at σ = 15. Across individual cells, the relative RMSE of the shrunk estimator ranges from 0.45 to 0.97. The unshrunk
   additive fit is worse than no correction in 4 cells, reaching 1.13 in small, noisy classes with large banks.
2. **Noise decides which estimator wins.** At σ = 5 the converged additive fit, with or without shrinkage, is best in
   all 96 cells, and the naive item mean is worst in small classes (0.729 at *n* = 20). At σ = 15 the naive item mean is
   best in 67 of 96 cells and at every class size. Estimating each student's level from three to five noisy scores then
   adds more error than it removes.
3. **The thesis estimator is never the best.** It trails the best method by 3–4 points of relative RMSE on average,
   with gaps of up to 12 points in single cells. At *n* = 20 it matches the unshrunk fit on average (0.756 vs 0.757):
   it is better under high noise (0.859 vs 0.903) and worse under low noise (0.618 vs 0.562). Shrinkage dominates it in
   both cases.
4. **Shrinkage is a safe default when a student adjustment is used.** It is never worse than no correction, it fixes
   the failures of the unshrunk fit in small noisy classes, and it costs nothing in large classes.
5. **Balancing the design matters little.** On average, the relative RMSE changes by 0.4–1.7 points between random
   and balanced designs. The largest effect is for the thesis estimator with 20 students (0.770 random vs 0.741
   balanced, 2.9 points). For the
   shrunk estimator it is under one point. The original report's estimate of a 25% improvement from balancing is not
   supported.
6. **"Bonus only" keeps well under half of the gain.** For example, the shrunk estimator goes from 0.61–0.74 to
   0.83–0.88. It cannot correct students who drew easier-than-average items.

Counting the best of the four main estimators per cell gives 70 cells for the shrunk additive fit, 67 for the naive
item mean (all at σ = 15) and 55 for the converged additive fit. Many cells are close, so these counts are only
indicative. All 38,400 runs are in `results/simulation_runs.csv`.

**Example datasets.** For readers who want to try a method on a single exam, the repository includes five simulated
question-bank exams with known ground truth (`data/simulated/`, generated by `make_datasets.py`). Each has the full
score matrix, the observed cells under a balanced assignment and the true full-information means. Table 3 shows one
draw of each, so the numbers illustrate the patterns above rather than measure them. In the noisy small class, only
the naive item mean improves on no correction.

*Table 3. Example datasets: RMSE of the corrected mean (points on 0–100), one draw each.*

| Dataset | Students / items / per student | Generator, noise σ | No correction | Thesis | Item mean | Additive LS | Shrinkage |
|---|---|---|---|---|---|---|---|
| small_additive | 30 / 12 / 4 | additive, 8 | 6.18 | **3.36** | 3.81 | 3.57 | 3.49 |
| small_noisy | 30 / 12 / 4 | additive, 20 | 7.40 | 7.51 | **7.09** | 7.99 | 7.48 |
| medium_irt | 60 / 20 / 5 | irt, 8 | 9.83 | 5.12 | 5.00 | **4.67** | 4.76 |
| medium_multiplicative | 60 / 20 / 5 | multiplicative, 8 | 4.58 | 3.61 | **3.53** | 3.67 | 3.63 |
| large_irt | 300 / 30 / 6 | irt, 8 | 7.18 | 4.42 | 4.42 | **4.34** | 4.34 |

`example.py` runs the diagnostic of Section 7 and the corrections on any of them. It reads a plain table
`student, item, score`, so the same script works on a real exam.

## 6. An illustration with real grades

The evidence of this paper is the simulation study. This section only illustrates the methods on the one real dataset
the author had at hand. We use the grades of one undergraduate engineering course: 45 students and five tests, on the Chilean 1.0–7.0 scale.
Every student sat every test, so the full-information mean is known. We emulate a question bank by assigning each
student *T* ∈ {2, 3, 4} of the five tests, either at random or with the balanced design. We then correct the scores and
compare them with the true mean of the five. Each condition is replicated 2,000 times.

*Table 4. RMSE in grade points (random design).*

| Tests per student | No correction | Thesis | Item mean | Additive LS | Shrinkage | Thesis, bonus only |
|---|---|---|---|---|---|---|
| 2 of 5 | 0.648 | 0.622 | **0.606** | 0.631 | 0.630 | 0.635 |
| 3 of 5 | 0.432 | 0.411 | **0.406** | 0.412 | 0.413 | 0.422 |
| 4 of 5 | 0.264 | 0.250 | **0.249** | 0.250 | 0.250 | 0.256 |

With 3 of 5 tests, the thesis estimator reduces the RMSE by 4.9% on average. Over random assignments of this one
dataset the reduction ranges from −4.2% to 12.1% (2.5th to 97.5th percentile), and the correction makes the error
worse in about 11% of them. This range describes assignment-to-assignment variability; it is not a confidence interval
for a population effect. The four main methods are within about 1.5 points of each other. The naive item mean is
slightly ahead, as Section 5 predicts for a noisy setting. The balanced design changes nothing.

![Real data](figures/fig2_real_data.png)

*Figure 2. RMSE on real grades by number of tests per student (random design).*

**Why the gain is small.** We fit the additive model to the complete 45 × 5 matrix. The test means range from 4.40 to
5.46, which corresponds to a standard deviation of the test effects of 0.46 grade points. The student-by-test residual,
the part no correction can remove, has a standard deviation of 1.11. Students' performance varies from test to test much
more than the tests differ from each other, which leaves little room for a difficulty correction (Section 7).

**Relation to the original report.** The 2022 report gives a table of errors (its Table 1) from which it states a 40%
error reduction on these data. That table appears to use a different error metric, which we could not reconstruct from
the archived code. With the RMSE of the mean grade, the same data and the same estimator give about 5%.

## 7. When is a correction worth it?

Assume an additive structure with item effects of variance σ<sub>d</sub><sup>2</sup> and independent residuals of
variance σ<sub>ε</sub><sup>2</sup>, and assume items are assigned at random. The error of the uncorrected mean is the
difference between the mean of *T* sampled items and the mean of all *Q* items. The difficulty part and the residual part
are sampled in the same way, so they share the same finite-population factor. A perfect difficulty correction removes
only the first part, so the best attainable relative RMSE is approximately

$$\rho^* = \sqrt{\frac{\sigma_\varepsilon^2}{\sigma_d^2 + \sigma_\varepsilon^2}}.$$

For the real course, ρ\* ≈ √(1.11² / (0.46² + 1.11²)) ≈ 0.92. Subtracting the true test effects (an oracle) gives the
same value. At most about 8% can therefore be gained, and the estimators reach about 5%. In the simulated additive data,
ρ\* is 0.45 (σ = 5) and 0.83 (σ = 15), and the estimators approach those limits as the class grows.

**Practical rule.**

1. After the exam, fit the additive model and compare the spread of the item effects (σ̂<sub>d</sub>) with the residual
   spread (σ̂<sub>ε</sub>). The ratio gives ρ\*, the most that any correction can achieve.
2. If ρ\* is close to 1 (say above 0.9), the expected gain is a few percent and corrections occasionally make things
   worse. Reporting uncorrected scores is defensible.
3. If σ̂<sub>d</sub> is comparable to or larger than σ̂<sub>ε</sub>, correct the scores:
   - With low residual noise, use the shrunk additive fit.
   - When the residual noise is high relative to what each student contributes (few items per student), the naive
     item mean is simpler and at least as good.
   - The one-step thesis estimator is a reasonable spreadsheet approximation, but not the best choice.

## 8. Limitations

- The real-data check uses one course and five tests that were not designed as interchangeable items. A proper
  evaluation needs data from an actual question bank with item-level scores.
- The additive model assumes that item difficulty shifts all students equally. The IRT-type generator shows that the
  corrections remain useful when this fails, but heavy ceiling or floor effects would call for a non-linear model.
- The shrinkage factor uses a simple method-of-moments estimate with an approximate sampling variance. A restricted
  maximum-likelihood fit of the random-effects model would be the principled alternative.
- Corrections that lower scores raise questions of fairness and acceptance that are not statistical. The "bonus only"
  variant avoids them at the cost of more than half of the benefit.
- Modules (a fixed number of items per topic, as in the original report) change the counting in Section 4. The
  estimators themselves are unchanged.

## 9. Conclusions

The item-level correction proposed in 2022 is sound but not new in substance. It is one step of the additive
student-plus-item model, which has a long history in the analysis of incomplete experiments (Yates, 1933). Its value is
practical: it gives transparent corrections that an instructor can compute, in exactly the setting where form-level
equating fails, namely small classes and many distinct exams.

The re-analysis sharpens the recommendations:

- Check first whether the items differ enough to matter (ρ\*).
- Use the shrunk additive fit when noise is moderate, and the plain item mean when it is high.
- Do not spend effort on optimising the assignment.
- Expect modest gains on real classroom data.

## Reproducibility

All code is in this repository (`equating.py`, `simulate.py`, `real_data.py`, `make_figures.py`,
`make_datasets.py`, `example.py`), with unit tests in `tests/`. The simulated example exams are in `data/simulated/`.
All simulation runs are in `results/`. The real grades are in `data/course_grades.csv`, without identifiers and with
shuffled rows. Every number above is in `results/tables.md` or `data/simulated/rmse_by_method.csv`, which are
regenerated with:

```
python -m pytest
python simulate.py 200 2026
python real_data.py 2000 2026
python make_figures.py
python make_datasets.py
```

## Acknowledgements

The author thanks the thesis supervisor, whose comments on the 2022 report shaped several clarifications in this
version.

## References

- Babcock, B., Albano, A., & Raymond, M. (2012). Nominal weights mean equating: A method for very small samples.
  *Educational and Psychological Measurement, 72*(4), 608–628. https://doi.org/10.1177/0013164411428609
- Bose, R. C. (1939). On the construction of balanced incomplete block designs. *Annals of Eugenics, 9*(4), 353–399.
- Departamento de Evaluación, Medición y Registro Educacional (DEMRE) (2018). *Prueba de Selección Universitaria:
  Informe Técnico, Admisión 2018*. Universidad de Chile.
- Dorans, N. J., Moses, T. P., & Eignor, D. R. (2010). *Principles and practices of test score equating*
  (ETS Research Report RR-10-29). Educational Testing Service.
- Efron, B., & Morris, C. (1975). Data analysis using Stein's estimator and its generalizations. *Journal of the
  American Statistical Association, 70*(350), 311–319.
- Kim, S., von Davier, A. A., & Haberman, S. (2008). Small-sample equating using a synthetic linking function.
  *Journal of Educational Measurement, 45*(4), 325–342.
- Kolen, M. J., & Brennan, R. L. (2014). *Test equating, scaling, and linking: Methods and practices* (3rd ed.). Springer.
- Livingston, S. A. (2014). *Equating test scores (without IRT)* (2nd ed.). Educational Testing Service.
- Rasch, G. (1960). *Probabilistic models for some intelligence and attainment tests*. Danish Institute for
  Educational Research.
- Skaggs, G. (2005). Accuracy of random groups equating with very small samples. *Journal of Educational Measurement,
  42*(4), 309–330.
- Toledo, P. (2022). *Corrección de puntajes por igualación de medias de dificultad en evaluaciones con asignación de
  preguntas aleatorias y muestras pequeñas* [Final report, undergraduate engineering thesis]. Included in `thesis_2022/`.
- Yates, F. (1933). The analysis of replicated experiments when the field results are incomplete. *Empire Journal of
  Experimental Agriculture, 1*, 129–142.
- Yates, F. (1936). Incomplete randomized blocks. *Annals of Eugenics, 7*(2), 121–140.
