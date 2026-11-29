# Collective Non-Markovianity under Shared Resetting: An Exponential Certification Barrier

Pritam Roy, S. N. Bose National Centre for Basic Sciences, Kolkata, India.

The notebooks and numerical data accompanying the manuscript are collected here. The calculations use the shared historical clock and the autonomous phase-kick model. No experimental data or quantum hardware are needed.

## Running the calculations

Install the dependencies in a Python environment:

```sh
python -m pip install -r requirements.txt jupyterlab
jupyter lab
```

Open `notebooks/00_reproduce_all.ipynb` and run the cells in order. By default, the longer scans are read from `data/`, and the figures are generated in `figures/`. Set `FULL = True` to repeat the longer scans and interval checks. The driver also runs the regression tests. Python files used by the calculations are written from the notebook cells.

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
| `09_joint_depth_sample_bound` | Certification cost versus first detecting size (Fig. 3) |

The nine data files contain the threshold scans, numerical rates, resolution fractions and certification bounds. The detection thresholds reported as interval certified use outward-rounded arithmetic. Rate fractions are numerical with analytic bounds on the reference rate. The certification budgets are necessary lower bounds, not achievable sample counts. The backflow and reconstruction calculations are simulations.

If you use the code or data, please cite the accompanying manuscript.
