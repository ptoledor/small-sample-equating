# Item-level equating for question-bank exams in small classes

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25370150.svg)](https://doi.org/10.5281/zenodo.25370150)

When an exam is built from a question bank, each student gets a different set of questions, and some get
harder ones by luck. This repository contains a simple way to correct scores for that, tested honestly:

- **The method:** estimate each item's difficulty from within-student score differences, then subtract it.
- **What it is:** one step of the additive model *score = student effect + item effect* (see the paper, Section 3).
- **When it helps:** in simulations, corrections cut the scoring error by about 25–40% on average: around half
  when per-item noise is low, much less in small noisy classes. With low noise use the shrunk additive fit
  (`additive_shrunk`); with high noise the plain item mean (`item_mean`) is as good or better. On one real course
  it helped only about 5%, because students' performance varied from test to test much more than the tests differed
  in difficulty. The paper gives a diagnostic for when a correction is worth it.
- **When to switch to IRT:** not at a fixed class size; it depends mainly on the shape of the scores. With additive
  scores the linear corrections win at every size, and with few responses per item and noisy scores IRT can be worse
  than no correction. When scores are not additive, a 2PL model gains from a few points to a lot once each item has
  about 5–10 responses. `irt.auto_corrected_scores` picks between the shrunk additive fit and a 2PL by
  cross-validation.
- **Honest note:** the original 2022 estimator (`pairwise_thesis`) works, but it was never the best option in the
  re-analysis.

Read the paper: [`paper/paper.md`](paper/paper.md). The original 2022 thesis report (Spanish) is in
[`thesis_2022/`](thesis_2022/).

## Quick use

```python
import numpy as np
import equating as eq

X = ...  # boolean (students x items): True where the item was assigned
E = ...  # scores, same shape (only assigned cells are read)

d = eq.additive_shrunk(X, E)                 # item effects (positive = easier)
scores = eq.correct_scores(X, E, d)          # corrected mean per student
bonus = eq.correct_scores(X, E, d, bonus_only=True)   # never lowers anyone

# designing the exam
rng = np.random.default_rng(0)
X = eq.balanced_assignment(n=30, Q=12, T=4, rng=rng)
```

## Reproduce everything

```
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt      # Linux/macOS: .venv/bin/pip
python -m pytest
python simulate.py 200 2026        # ~15 min, writes results/
python simulate_irt.py 200 2027    # comparison with IRT models, ~30 min on 16 cores
python real_data.py 2000 2026
python make_figures.py             # writes paper/figures and results/tables.md
python make_datasets.py            # writes data/simulated/
```

All outputs are already in `results/`, including every one of the 38,400 + 14,400 simulated runs
(`results/simulation_runs.csv`, about 7 MB, and `results/irt_runs.csv`). You only need to re-run the scripts to check or extend them.

## Example data with known truth

`data/simulated/` has five ready-made question-bank exams (`make_datasets.py`), from 30 students and 12 items
up to 300 students and 30 items, generated with additive, multiplicative and IRT-type models. Each one comes with
the full score matrix, so you can see how close any method gets to the truth:

```
python example.py small_additive     # or small_noisy, medium_irt, medium_multiplicative, large_irt
```

The input format is a plain table `student, item, score`, one row per answered item, so you can try your own
exam in the same way. `data/course_grades.csv` is a separate real example (45 students × 5 tests).

## Contents

| Path | What |
|---|---|
| `equating.py` | Estimators, score correction, assignment designs, redundancy lower bound |
| `simulate.py` | Simulation study (3 data generators, 192 conditions) |
| `irt.py`, `simulate_irt.py` | IRT models for continuous scores, automatic model choice, and their comparison |
| `real_data.py` | Illustration on real course grades |
| `make_datasets.py`, `example.py` | Example simulated exams with known truth, and a worked example |
| `make_figures.py` | Figures and tables for the paper |
| `tests/` | Unit tests |
| `data/simulated/` | Five simulated question-bank exams with ground truth |
| `data/course_grades.csv` | De-identified real grades (45 students × 5 tests) |
| `results/` | All simulation runs, summaries and the tables quoted in the paper |
| `paper/` | The paper |
| `thesis_2022/` | The original thesis report (Spanish) |

## License and citation

Code: MIT (`LICENSE`). Paper, figures and thesis report: CC BY 4.0 (`LICENSE-docs.md`). If you use it, see `CITATION.cff`.
Ideas for improving it, such as real question-bank data, non-linear models or modules, are very welcome; please open an issue.

---

## Resumen en español

Corrección de puntajes para pruebas armadas desde un banco de preguntas, donde cada alumno responde preguntas
distintas y algunos reciben, por azar, las más difíciles. El método estima la dificultad de cada pregunta comparando
los puntajes dentro de cada alumno y la descuenta. Es exactamente un paso del modelo aditivo alumno + pregunta.

Resultados principales:

- En simulación, corregir reduce el error del puntaje entre 25% y 40% en promedio: cerca de la mitad cuando el ruido
  es bajo y bastante menos en cursos chicos con mucho ruido. Con poco ruido conviene el modelo aditivo con
  encogimiento (`additive_shrunk`); con mucho ruido basta el promedio simple por pregunta (`item_mean`).
- El estimador original de la tesis funciona, pero en la reevaluación nunca fue la mejor opción.
- ¿Cuándo pasar a IRT? No depende tanto del tamaño del curso sino de la forma de los puntajes. Si son aditivos, los
  métodos simples ganan siempre, y con pocas respuestas por pregunta y mucho ruido IRT puede empeorar las notas. Si no
  lo son, un modelo 2PL gana desde unos pocos puntos hasta bastante, una vez que cada pregunta tiene unas 5 a 10
  respuestas. `irt.auto_corrected_scores` elige solo entre ambos con validación cruzada.
- Balancear la asignación de preguntas aporta poco.
- El repositorio trae cinco pruebas simuladas con la "verdad" conocida (`data/simulated/`) y un ejemplo de uso
  (`example.py`), además de todas las corridas de la simulación.
- Como ejemplo con datos reales (un curso de 45 alumnos), la mejora fue de solo ~5%, porque el rendimiento de cada alumno variaba de una prueba a
  otra mucho más que la dificultad entre pruebas. El paper incluye una regla para saber de antemano cuánto se puede
  ganar.

Esta versión revisa y corrige la tesis de pregrado original (2022), que está en `thesis_2022/`.
