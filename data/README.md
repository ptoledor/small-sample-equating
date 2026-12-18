# course_grades.csv

Grades of 45 students in one undergraduate engineering course at a Chilean university.
Every student sat all five tests (`test1` … `test5`), on the Chilean 1.0–7.0 scale (4.0 = pass).

De-identification: the source file was reduced to the five grade columns only (no names,
student IDs, programme or attendance), rows were shuffled with a fixed seed, and no row order
or key links back to the source. The file is used only to emulate a question bank
(see `real_data.py`).
