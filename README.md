# Detection Is Not Resolution: An Exponential Lower Bound for Certifying Collective Non-Markovianity

Pritam Roy, S. N. Bose National Centre for Basic Sciences, Kolkata, India.

Numerical reproducibility companion for the revised manuscript (3 December 2026). The notebooks and numerical data accompanying the Letter, End Matter and Supplemental Material are collected here. The calculations use the shared historical clock and the autonomous phase-kick model. No experimental data or quantum hardware are needed.

## Running the calculations

Install the dependencies in a Python environment:

```sh
python -m pip install -r requirements.txt jupyterlab
jupyter lab
```

Open `notebooks/00_reproduce_all.ipynb` and run the cells in order. By default, the longer original scans are read from `data/`, and the figures are generated in `figures/`. The revised Fig. 2(c) scan is recomputed in both modes. Set `FULL = True` to repeat the longer scans and interval checks. The driver also runs the regression tests. Most Python files used by the calculations are written from the notebook cells; the tracked standalone Fig. 2(c) script is the exception.

## Notebooks

| Notebook | Contents |
| --- | --- |
| `00_reproduce_all` | Figure generation and tests |
| `01_clock_and_choi` | Scalar modes, Choi rates and the shared-clock schematic (Fig. 1) |
| `02_detecting_size` | Detection thresholds and interval checks (Fig. 2(a)) |
| `03_rate_and_resolution` | Half-resolution crossings and moderate-resetting rates |
| `04_laboratory_noise_and_bias` | Local noise, sampling bias and phase filters (Fig. 4(a)) |
| `05_historical_dissipation` | Dissipative witnesses (Fig. 5(a)) |
| `06_backflow_and_experiment` | Backflow and two-setting reconstruction (Fig. 5(b)) |
| `07_numerical_checks` | Numerical tests and additional backflow examples |
| `08_detection_resolution_and_precision` | Rate fractions, phase kicks and endpoint-query bounds (Figs. 2(b), 4(b)) |
| `09_joint_depth_sample_bound` | Necessary endpoint-query lower bound versus first detecting size (Fig. 3) |
| `numerical/first_detection_fraction.py` | Revised Fig. 2(c): first-detection fractions at ten weak-resetting strengths |

The nine original data files in `data/` contain the threshold scans, numerical rates, resolution fractions and certification bounds. The detection thresholds reported as interval certified use outward-rounded arithmetic. Rate fractions are numerical with analytic bounds on the reference rate. The certification budgets are necessary lower bounds, not achievable sample counts. The backflow and reconstruction calculations are simulations.

## Revised Fig. 2(c)

To regenerate only the new panel from a fresh checkout, run from the repository root:

```sh
python -m pip install -r requirements.txt
mkdir -p figures
python numerical/first_detection_fraction.py
```

The script and archived CSV are identical to those distributed with the revised Overleaf source.

- Input: historical resetting at fixed phase span (h=2.5), dimensionless resetting strength `eta = 10**(-k)` for integer `k = 3, ..., 12`.
- The script independently evaluates the first detecting size and rate fraction at 60 and 90 decimal digits; agreement is checked before writing `numerical/first_detection_fraction.csv`.
- Output: `figures/first_detection_fraction_scan.pdf` (vector PDF). The plotted percentages use the leading reference rate `r eta / 2`; the error bars account for the analytic uncertainty in that reference, not all numerical errors. The CSV stores fractions, not percentages.
- These ten values are high-precision numerical estimates, not new outward-rounded interval certificates. Integer jumps in the first detecting size need not produce a monotone rate fraction.
- All nine original data files and the existing interval-certification workflow are retained.

## Certification scope

Figure 3 and the finite-parameter endpoint-query examples give necessary lower bounds against the general CP-divisible null, uniform in query-register size. The revised Supplemental Material also gives an analytical, gap-dependent sufficient test based on endpoint Choi tomography and minimisation over CPTP connecting maps. This is not a matching asymptotic bound or a claim of optimal sample complexity. The sufficient budget is analytical; no numerical SDP implementation of that protocol is claimed here. The calibrated common-phase reconstruction and simulated backflow examples have different assumptions and do not themselves constitute full-null sample-efficient tests.

If you use the code or data, please cite the accompanying manuscript.
