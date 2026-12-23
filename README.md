# Residual-angle correction: a small evaluation
This release preserves an original benchmark CSV and adds a **new, explicitly labeled binary64 demonstrator** of the idea. The original arbitrary-precision timing harness has not been recovered; the new code does not reproduce those timings.

For a seed x in (0,2π), x + 2 atan(cot(x/2)) = π. Replacing atan by a finite alternating power series requires |cot(x/2)| ≤ 1. This is a classical identity used as an evaluation mechanism, not a new formula for π or a novelty claim.

## Run
Python 3.10+, standard library only:
    python residual_angle.py
    python -m unittest discover -s tests -v

Tests check 999 finite atan seeds, 505 seed/order series cases, invalid domains and the archived CSV's winner summary. The reported series remainder bounds truncation in exact arithmetic only; binary64 rounding is separate. This is not a high-precision π engine. Seeds extremely near singular endpoints are outside the tested range.

## Original archive, not a fresh benchmark
The CSV records Defect-3 winning its 100-digit run, while AGM won every listed precision from 500 to 20,000 digits. The archived correctness counts are historical fields, not independent verification of generated digits. Environment, raw timing repetitions and the original harness are missing, so no current performance claim follows.

The archive is unchanged. The new source/tests and README were written for this release. See PROVENANCE.md and the evaluation-only LICENSE.
