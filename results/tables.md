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

## Table N. IRT comparison: relative RMSE by generator and responses per item (both noise levels)

| generator / responses_per_item | Item mean (naive) | Additive LS + shrinkage | IRT 1PL | IRT 2PL | Auto (cross-validated) | Better of shrunk / 2PL (oracle) |
|---|---|---|---|---|---|---|
| additive / 2.0 | 1.015 | 0.844 | 1.021 | 0.987 | 0.849 | 0.825 |
| additive / 3.0 | 0.891 | 0.791 | 0.871 | 0.864 | 0.794 | 0.776 |
| additive / 4.5 | 0.822 | 0.766 | 0.807 | 0.808 | 0.767 | 0.752 |
| additive / 5.0 | 0.817 | 0.761 | 0.778 | 0.788 | 0.765 | 0.737 |
| additive / 7.5 | 0.762 | 0.736 | 0.747 | 0.762 | 0.738 | 0.721 |
| additive / 10.0 | 0.736 | 0.726 | 0.738 | 0.733 | 0.727 | 0.713 |
| additive / 11.25 | 0.734 | 0.721 | 0.728 | 0.741 | 0.725 | 0.711 |
| additive / 25.0 | 0.702 | 0.702 | 0.705 | 0.711 | 0.703 | 0.695 |
| additive / 30.0 | 0.698 | 0.698 | 0.705 | 0.701 | 0.698 | 0.692 |
| additive / 75.0 | 0.685 | 0.686 | 0.692 | 0.688 | 0.686 | 0.682 |
| additive / 100.0 | 0.690 | 0.691 | 0.699 | 0.691 | 0.691 | 0.687 |
| additive / 250.0 | 0.691 | 0.691 | 0.698 | 0.692 | 0.691 | 0.689 |
| irt / 2.0 | 1.103 | 0.772 | 0.871 | 0.716 | 0.736 | 0.673 |
| irt / 3.0 | 0.926 | 0.697 | 0.711 | 0.621 | 0.634 | 0.598 |
| irt / 4.5 | 0.806 | 0.665 | 0.621 | 0.544 | 0.565 | 0.538 |
| irt / 5.0 | 0.783 | 0.645 | 0.560 | 0.513 | 0.529 | 0.506 |
| irt / 7.5 | 0.705 | 0.623 | 0.533 | 0.477 | 0.483 | 0.472 |
| irt / 10.0 | 0.669 | 0.616 | 0.541 | 0.465 | 0.467 | 0.465 |
| irt / 11.25 | 0.653 | 0.609 | 0.518 | 0.452 | 0.456 | 0.450 |
| irt / 25.0 | 0.603 | 0.588 | 0.490 | 0.420 | 0.420 | 0.420 |
| irt / 30.0 | 0.596 | 0.582 | 0.499 | 0.424 | 0.424 | 0.424 |
| irt / 75.0 | 0.584 | 0.579 | 0.482 | 0.411 | 0.411 | 0.411 |
| irt / 100.0 | 0.579 | 0.576 | 0.493 | 0.421 | 0.421 | 0.421 |
| irt / 250.0 | 0.577 | 0.575 | 0.479 | 0.410 | 0.410 | 0.410 |
| multiplicative / 2.0 | 1.140 | 0.856 | 1.001 | 0.949 | 0.864 | 0.826 |
| multiplicative / 3.0 | 0.985 | 0.819 | 0.884 | 0.845 | 0.820 | 0.791 |
| multiplicative / 4.5 | 0.891 | 0.789 | 0.818 | 0.784 | 0.790 | 0.759 |
| multiplicative / 5.0 | 0.876 | 0.769 | 0.777 | 0.764 | 0.767 | 0.729 |
| multiplicative / 7.5 | 0.801 | 0.750 | 0.747 | 0.721 | 0.741 | 0.704 |
| multiplicative / 10.0 | 0.762 | 0.738 | 0.738 | 0.699 | 0.722 | 0.695 |
| multiplicative / 11.25 | 0.755 | 0.725 | 0.718 | 0.691 | 0.706 | 0.684 |
| multiplicative / 25.0 | 0.726 | 0.717 | 0.710 | 0.675 | 0.686 | 0.673 |
| multiplicative / 30.0 | 0.718 | 0.713 | 0.709 | 0.668 | 0.677 | 0.668 |
| multiplicative / 75.0 | 0.710 | 0.708 | 0.702 | 0.666 | 0.669 | 0.666 |
| multiplicative / 100.0 | 0.704 | 0.703 | 0.699 | 0.659 | 0.661 | 0.659 |
| multiplicative / 250.0 | 0.699 | 0.698 | 0.693 | 0.657 | 0.657 | 0.657 |

## Table O. IRT comparison: relative RMSE by generator, noise and responses per item

| generator / noise / responses_per_item | Item mean (naive) | Additive LS + shrinkage | IRT 2PL | Auto (cross-validated) | Better of shrunk / 2PL (oracle) |
|---|---|---|---|---|---|
| additive / 5 / 2.0 | 1.142 | 0.639 | 0.784 | 0.643 | 0.628 |
| additive / 5 / 3.0 | 0.897 | 0.562 | 0.648 | 0.564 | 0.558 |
| additive / 5 / 4.5 | 0.766 | 0.528 | 0.602 | 0.528 | 0.527 |
| additive / 5 / 5.0 | 0.730 | 0.520 | 0.574 | 0.522 | 0.514 |
| additive / 5 / 7.5 | 0.604 | 0.480 | 0.532 | 0.482 | 0.478 |
| additive / 5 / 10.0 | 0.580 | 0.487 | 0.523 | 0.487 | 0.487 |
| additive / 5 / 11.25 | 0.556 | 0.476 | 0.511 | 0.478 | 0.474 |
| additive / 5 / 25.0 | 0.493 | 0.466 | 0.483 | 0.466 | 0.465 |
| additive / 5 / 30.0 | 0.485 | 0.458 | 0.473 | 0.458 | 0.458 |
| additive / 5 / 75.0 | 0.453 | 0.445 | 0.454 | 0.445 | 0.445 |
| additive / 5 / 100.0 | 0.465 | 0.458 | 0.466 | 0.458 | 0.458 |
| additive / 5 / 250.0 | 0.461 | 0.459 | 0.465 | 0.459 | 0.459 |
| additive / 15 / 2.0 | 0.936 | 0.973 | 1.114 | 0.979 | 0.949 |
| additive / 15 / 3.0 | 0.887 | 0.937 | 1.001 | 0.942 | 0.915 |
| additive / 15 / 4.5 | 0.858 | 0.919 | 0.941 | 0.921 | 0.897 |
| additive / 15 / 5.0 | 0.871 | 0.910 | 0.920 | 0.916 | 0.876 |
| additive / 15 / 7.5 | 0.864 | 0.900 | 0.909 | 0.901 | 0.876 |
| additive / 15 / 10.0 | 0.834 | 0.877 | 0.865 | 0.877 | 0.856 |
| additive / 15 / 11.25 | 0.848 | 0.876 | 0.887 | 0.881 | 0.861 |
| additive / 15 / 25.0 | 0.833 | 0.849 | 0.853 | 0.851 | 0.839 |
| additive / 15 / 30.0 | 0.833 | 0.852 | 0.847 | 0.852 | 0.841 |
| additive / 15 / 75.0 | 0.835 | 0.842 | 0.839 | 0.841 | 0.835 |
| additive / 15 / 100.0 | 0.831 | 0.837 | 0.832 | 0.837 | 0.831 |
| additive / 15 / 250.0 | 0.834 | 0.836 | 0.833 | 0.836 | 0.832 |
| irt / 5 / 2.0 | 1.137 | 0.671 | 0.560 | 0.600 | 0.541 |
| irt / 5 / 3.0 | 0.934 | 0.592 | 0.456 | 0.475 | 0.453 |
| irt / 5 / 4.5 | 0.795 | 0.559 | 0.375 | 0.377 | 0.374 |
| irt / 5 / 5.0 | 0.748 | 0.541 | 0.340 | 0.341 | 0.339 |
| irt / 5 / 7.5 | 0.652 | 0.526 | 0.303 | 0.303 | 0.303 |
| irt / 5 / 10.0 | 0.612 | 0.515 | 0.287 | 0.287 | 0.287 |
| irt / 5 / 11.25 | 0.587 | 0.509 | 0.272 | 0.272 | 0.272 |
| irt / 5 / 25.0 | 0.518 | 0.490 | 0.240 | 0.240 | 0.240 |
| irt / 5 / 30.0 | 0.511 | 0.483 | 0.246 | 0.246 | 0.246 |
| irt / 5 / 75.0 | 0.490 | 0.481 | 0.231 | 0.231 | 0.231 |
| irt / 5 / 100.0 | 0.484 | 0.476 | 0.238 | 0.238 | 0.238 |
| irt / 5 / 250.0 | 0.482 | 0.479 | 0.229 | 0.229 | 0.229 |
| irt / 15 / 2.0 | 1.072 | 0.864 | 0.858 | 0.859 | 0.793 |
| irt / 15 / 3.0 | 0.918 | 0.792 | 0.770 | 0.779 | 0.729 |
| irt / 15 / 4.5 | 0.815 | 0.760 | 0.697 | 0.734 | 0.686 |
| irt / 15 / 5.0 | 0.814 | 0.739 | 0.669 | 0.699 | 0.656 |
| irt / 15 / 7.5 | 0.754 | 0.709 | 0.632 | 0.643 | 0.624 |
| irt / 15 / 10.0 | 0.720 | 0.707 | 0.625 | 0.628 | 0.625 |
| irt / 15 / 11.25 | 0.712 | 0.699 | 0.614 | 0.620 | 0.610 |
| irt / 15 / 25.0 | 0.680 | 0.677 | 0.582 | 0.582 | 0.582 |
| irt / 15 / 30.0 | 0.673 | 0.672 | 0.586 | 0.586 | 0.586 |
| irt / 15 / 75.0 | 0.668 | 0.668 | 0.575 | 0.575 | 0.575 |
| irt / 15 / 100.0 | 0.666 | 0.666 | 0.587 | 0.587 | 0.587 |
| irt / 15 / 250.0 | 0.662 | 0.662 | 0.574 | 0.574 | 0.574 |
| multiplicative / 5 / 2.0 | 1.288 | 0.680 | 0.761 | 0.692 | 0.655 |
| multiplicative / 5 / 3.0 | 1.039 | 0.634 | 0.651 | 0.632 | 0.608 |
| multiplicative / 5 / 4.5 | 0.883 | 0.589 | 0.582 | 0.591 | 0.561 |
| multiplicative / 5 / 5.0 | 0.810 | 0.563 | 0.545 | 0.553 | 0.521 |
| multiplicative / 5 / 7.5 | 0.691 | 0.546 | 0.508 | 0.523 | 0.495 |
| multiplicative / 5 / 10.0 | 0.645 | 0.531 | 0.493 | 0.501 | 0.490 |
| multiplicative / 5 / 11.25 | 0.622 | 0.521 | 0.477 | 0.482 | 0.473 |
| multiplicative / 5 / 25.0 | 0.560 | 0.521 | 0.455 | 0.455 | 0.455 |
| multiplicative / 5 / 30.0 | 0.544 | 0.510 | 0.447 | 0.447 | 0.447 |
| multiplicative / 5 / 75.0 | 0.518 | 0.507 | 0.437 | 0.437 | 0.437 |
| multiplicative / 5 / 100.0 | 0.513 | 0.504 | 0.435 | 0.435 | 0.435 |
| multiplicative / 5 / 250.0 | 0.502 | 0.499 | 0.427 | 0.427 | 0.427 |
| multiplicative / 15 / 2.0 | 1.043 | 0.972 | 1.073 | 0.977 | 0.939 |
| multiplicative / 15 / 3.0 | 0.949 | 0.941 | 0.972 | 0.943 | 0.911 |
| multiplicative / 15 / 4.5 | 0.896 | 0.918 | 0.915 | 0.918 | 0.888 |
| multiplicative / 15 / 5.0 | 0.920 | 0.908 | 0.912 | 0.911 | 0.869 |
| multiplicative / 15 / 7.5 | 0.873 | 0.885 | 0.863 | 0.885 | 0.843 |
| multiplicative / 15 / 10.0 | 0.839 | 0.875 | 0.835 | 0.868 | 0.831 |
| multiplicative / 15 / 11.25 | 0.843 | 0.861 | 0.833 | 0.855 | 0.825 |
| multiplicative / 15 / 25.0 | 0.833 | 0.845 | 0.818 | 0.835 | 0.815 |
| multiplicative / 15 / 30.0 | 0.833 | 0.848 | 0.814 | 0.830 | 0.814 |
| multiplicative / 15 / 75.0 | 0.835 | 0.840 | 0.816 | 0.821 | 0.815 |
| multiplicative / 15 / 100.0 | 0.830 | 0.834 | 0.807 | 0.810 | 0.807 |
| multiplicative / 15 / 250.0 | 0.829 | 0.830 | 0.808 | 0.808 | 0.808 |

## Table P. Share of runs where the automatic choice picked the 2PL model

| responses_per_item | additive | irt | multiplicative |
|---|---|---|---|
| 2.0 | 0.04 | 0.47 | 0.09 |
| 3.0 | 0.02 | 0.59 | 0.06 |
| 4.5 | 0.01 | 0.76 | 0.12 |
| 5.0 | 0.05 | 0.81 | 0.25 |
| 7.5 | 0.06 | 0.92 | 0.42 |
| 10.0 | 0.04 | 0.97 | 0.49 |
| 11.25 | 0.07 | 0.97 | 0.55 |
| 25.0 | 0.04 | 1.00 | 0.71 |
| 30.0 | 0.02 | 1.00 | 0.76 |
| 75.0 | 0.02 | 1.00 | 0.89 |
| 100.0 | 0.01 | 1.00 | 0.95 |
| 250.0 | 0.01 | 1.00 | 1.00 |

## Table Q. IRT comparison: overall relative RMSE by generator

| generator | Thesis (one-step pairwise) | Item mean (naive) | Additive LS + shrinkage | IRT 1PL | IRT 2PL | Auto (cross-validated) | Better of shrunk / 2PL (oracle) |
|---|---|---|---|---|---|---|---|
| additive | 0.764 | 0.774 | 0.736 | 0.770 | 0.767 | 0.738 | 0.725 |
| irt | 0.669 | 0.721 | 0.629 | 0.572 | 0.493 | 0.500 | 0.486 |
| multiplicative | 0.773 | 0.818 | 0.751 | 0.770 | 0.735 | 0.732 | 0.711 |
