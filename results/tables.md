## Table A. Simulation: RMSE relative to no correction, by generator

|  | additive | irt | multiplicative |
|---|---|---|---|
| Thesis (one-step pairwise) | 0.747 | 0.648 | 0.755 |
| Item mean (naive) | 0.730 | 0.648 | 0.756 |
| Additive LS | 0.737 | 0.613 | 0.748 |
| Additive LS + shrinkage | 0.724 | 0.610 | 0.736 |
| Thesis, bonus only | 0.887 | 0.845 | 0.890 |
| Shrunk, bonus only | 0.879 | 0.832 | 0.883 |

## Table B. Simulation: by class size (all generators)

| students | Thesis (one-step pairwise) | Item mean (naive) | Additive LS | Additive LS + shrinkage |
|---|---|---|---|---|
| 20 | 0.756 | 0.797 | 0.757 | 0.726 |
| 45 | 0.706 | 0.697 | 0.682 | 0.678 |
| 100 | 0.686 | 0.664 | 0.658 | 0.657 |
| 300 | 0.676 | 0.650 | 0.648 | 0.648 |

## Table C. Simulation: by design

| design | Thesis (one-step pairwise) | Item mean (naive) | Additive LS | Additive LS + shrinkage |
|---|---|---|---|---|
| balanced | 0.697 | 0.695 | 0.683 | 0.675 |
| random | 0.714 | 0.708 | 0.689 | 0.679 |

## Table D. Simulation: by noise level

| noise | Thesis (one-step pairwise) | Item mean (naive) | Additive LS | Additive LS + shrinkage |
|---|---|---|---|---|
| 5 | 0.562 | 0.579 | 0.511 | 0.509 |
| 15 | 0.813 | 0.793 | 0.817 | 0.803 |

## Table E. Simulation: by items per student

| items_per_student | Thesis (one-step pairwise) | Item mean (naive) | Additive LS | Additive LS + shrinkage |
|---|---|---|---|---|
| 3 | 0.722 | 0.712 | 0.697 | 0.684 |
| 5 | 0.681 | 0.687 | 0.670 | 0.666 |

## Table F. Best of the four main methods per simulation cell, by noise level

|  | 5 | 15 |
|---|---|---|
| Additive LS | 39 | 16 |
| Additive LS + shrinkage | 57 | 13 |
| Item mean (naive) | 0 | 67 |

## Table I. Relative RMSE by class size and noise level

| students / noise | Thesis (one-step pairwise) | Item mean (naive) | Additive LS | Additive LS + shrinkage |
|---|---|---|---|---|
| 20 / 5 | 0.618 | 0.729 | 0.562 | 0.555 |
| 20 / 15 | 0.859 | 0.847 | 0.903 | 0.855 |
| 45 / 5 | 0.562 | 0.578 | 0.509 | 0.509 |
| 45 / 15 | 0.813 | 0.786 | 0.812 | 0.804 |
| 100 / 5 | 0.540 | 0.520 | 0.491 | 0.491 |
| 100 / 15 | 0.794 | 0.771 | 0.783 | 0.782 |
| 300 / 5 | 0.528 | 0.492 | 0.481 | 0.481 |
| 300 / 15 | 0.787 | 0.768 | 0.772 | 0.772 |

## Table J. Range of relative RMSE across the simulation cells

|  | min | max | cells worse than no correction |
|---|---|---|---|
| Thesis (one-step pairwise) | 0.469 | 0.951 | 0 |
| Item mean (naive) | 0.458 | 0.984 | 0 |
| Additive LS | 0.448 | 1.13 | 4 |
| Additive LS + shrinkage | 0.448 | 0.965 | 0 |

## Table K. Gap of the thesis estimator to the best method (relative RMSE points), by class size

| students | mean | max |
|---|---|---|
| 20 | 4.4 | 11.6 |
| 45 | 3.8 | 10.5 |
| 100 | 3.3 | 9.4 |
| 300 | 2.9 | 8.3 |

## Table L. Relative RMSE by design, by class size (thesis and shrunk)

| students / design | Thesis (one-step pairwise) | Additive LS + shrinkage |
|---|---|---|
| 20 / balanced | 0.741 | 0.722 |
| 20 / random | 0.770 | 0.730 |
| 45 / balanced | 0.695 | 0.676 |
| 45 / random | 0.716 | 0.679 |
| 100 / balanced | 0.680 | 0.657 |
| 100 / random | 0.691 | 0.658 |
| 300 / balanced | 0.673 | 0.647 |
| 300 / random | 0.679 | 0.648 |

## Table G. Real data: RMSE in grade points

| items_per_student / design | No correction | Thesis (one-step pairwise) | Item mean (naive) | Additive LS | Additive LS + shrinkage | Thesis, bonus only | Shrunk, bonus only |
|---|---|---|---|---|---|---|---|
| 2 / balanced | 0.649 | 0.622 | 0.605 | 0.630 | 0.631 | 0.635 | 0.639 |
| 2 / random | 0.648 | 0.622 | 0.606 | 0.631 | 0.630 | 0.635 | 0.638 |
| 3 / balanced | 0.430 | 0.409 | 0.404 | 0.410 | 0.411 | 0.421 | 0.422 |
| 3 / random | 0.432 | 0.411 | 0.406 | 0.412 | 0.413 | 0.422 | 0.423 |
| 4 / balanced | 0.264 | 0.250 | 0.249 | 0.250 | 0.250 | 0.255 | 0.255 |
| 4 / random | 0.264 | 0.250 | 0.249 | 0.250 | 0.250 | 0.256 | 0.256 |

## Table H. Real data, 3 of 5 tests, random design: per-draw RMSE reduction vs no correction (mean of per-draw ratios; p2.5/p97.5 = spread over random assignments of this one dataset, not a confidence interval)

| method | mean | p2.5 | p97.5 | share better |
|---|---|---|---|---|
| Thesis (one-step pairwise) | 0.049 | -0.042 | 0.121 | 0.888 |
| Item mean (naive) | 0.058 | -0.052 | 0.149 | 0.877 |
| Additive LS | 0.045 | -0.073 | 0.137 | 0.816 |
| Additive LS + shrinkage | 0.044 | -0.043 | 0.112 | 0.902 |
| Thesis, bonus only | 0.023 | -0.044 | 0.081 | 0.783 |
| Shrunk, bonus only | 0.021 | -0.043 | 0.079 | 0.810 |

## Table M. Share of random assignments with at least one item nobody answered

| design | share |
|---|---|
| n=20, Q=10, T=3 | 0.009 |
| n=20, Q=20, T=3 | 0.555 |
| n=20, Q=20, T=5 | 0.059 |
| n=45, Q=20, T=3 | 0.015 |
| n=100, Q=20, T=3 | 0.000 |
