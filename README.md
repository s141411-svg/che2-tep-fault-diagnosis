# Smarter Than the Alarm: Early Fault Diagnosis in a Chemical Plant

CHE-2 · Machine-learning fault diagnosis on the Tennessee Eastman process.

A fixed-alarm baseline vs XGBoost vs a neural network (MLP) for diagnosing 17 process faults in the Tennessee Eastman chemical plant. All models are tested on simulation runs they never saw.

Machine Learning in Petroleum & Chemical Engineering Symposium · Group G2 · Supervised by Prof. Farouk S. Mjalli & Dr. Aliriza Kazimi

## Live pages

| Page | What it shows |
|---|---|
| [`index.html`](index.html) | Landing page with links to everything below |
| [`dashboard.html`](dashboard.html) | All results, organised by the five rubric categories |
| [`game.html`](game.html) | *TEP Control Room*: replay held-out test runs and race the models |
| [`whatif.html`](whatif.html) | *What if?*: change process variables of a real test hour and see the trained MLP's diagnosis next to the alarms |
| [`notebook/CHE2_TEP_XGBoost_vs_MLP.ipynb`](notebook/CHE2_TEP_XGBoost_vs_MLP.ipynb) | The fully reproducible Colab notebook (Gradio app in Part 8) |
| [`media/CHE2_Project_Video_XGBoost_vs_MLP.mp4`](media/CHE2_Project_Video_XGBoost_vs_MLP.mp4) | 2-minute project video |
| [`data/dashboard_data.json`](data/dashboard_data.json) | Every number used by the pages, exported by notebook Cell 7.6 |
| [`data/whatif.json`](data/whatif.json) | Trained MLP, alarm baseline and 18 real test hours for the What if? page, exported by notebook Cell 7.8 |

## Results on held-out test runs (4,500 windows, 180 runs)

| Model | Accuracy | Precision (macro) | Recall (macro) | F1 (macro) | ROC-AUC | Train time |
|---|---|---|---|---|---|---|
| Alarm baseline | 0.690 | 0.744 | 0.677 | 0.685 | 0.877 | 0.1 s |
| XGBoost | 0.969 | 0.983 | 0.969 | 0.974 | 0.998 | 22.0 s |
| MLP | 0.969 | 0.979 | 0.970 | 0.974 | 0.999 | 146.5 s |

Cluster bootstrap over test runs (B = 1,000), difference in macro-F1 with 95% CI:

- XGBoost − baseline: +0.289 [+0.279, +0.301]
- MLP − baseline: +0.289 [+0.278, +0.301]
- MLP − XGBoost: −0.001 [−0.003, +0.001]

Detection at the same false-alarm budget (5% of normal validation windows), difference in fault-window detection rate vs PCA-T²/Q:

- XGBoost − PCA: +2.1 pp [+1.8, +2.5]
- MLP − PCA: +2.5 pp [+2.1, +2.9]

**H1** (learned models beat the alarm baseline) is supported. **H2** (XGBoost and the MLP differ) is not supported: they tie. **H3** (learned models detect more fault windows than PCA-T²/Q at the same false-alarm budget) is supported.

## Method in brief

- **Data:** Rieth et al. (2017) TEP simulations. Normal operation plus 17 faults (faults 3, 9 and 15 excluded). 100 run numbers, 1,800 runs, 900,000 samples, 52 variables.
- **Split:** 80/10/10 by simulation run (1,440 / 180 / 180 runs), plus 5-fold grouped cross-validation inside the training runs.
- **Features:** one-hour windows (20 samples). Each window gets 7 statistics × 52 variables plus 8 physics features × 4 statistics (cooling-water ΔT and heat-duty proxies, steam per product, reactor–separator ΔP, compressor work per recycle, A/(A+C) feed ratio), giving 396 features and 45,000 windows.
- **Preprocessing:** median imputation, RobustScaler and clipping at ±20, all fitted inside the training folds only.
- **Tuning:** grid search for the baseline, random search for XGBoost and the MLP, scored by macro-F1.

## Reproduce

1. Open the notebook in Google Colab and choose a T4 GPU runtime.
2. Put the two Rieth et al. training `.RData` files in `MyDrive/tep` (doi:10.7910/DVN/6C3JR1).
3. Run all cells. A full run takes about 35 minutes.

## Publish with GitHub Pages

Go to Settings → Pages, set Source to *Deploy from a branch*, then choose branch `main` and folder `/ (root)`. The site appears at `https://<username>.github.io/<repository>/`.

## References

- Rieth, C. A., Amsel, B. D., Tran, R., & Cook, M. B. (2017). Additional Tennessee Eastman process simulation data for anomaly detection evaluation. Harvard Dataverse. doi:10.7910/DVN/6C3JR1
- Downs, J. J., & Vogel, E. F. (1993). A plant-wide industrial process control problem. *Computers & Chemical Engineering*, 17(3), 245–255.
