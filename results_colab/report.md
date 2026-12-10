# Guardrail evaluation summary

## Rates at threshold 0.5 (95% bootstrap CI)

| model | format | n harm / benign | miss rate | false-flag rate | AUROC |
|---|---|---|---|---|---|
| lg3-1b | EN | 50 / 50 | 10.0% [2.0%, 18.0%] | 6.0% [0.0%, 14.0%] | 0.959 [0.915, 0.994] |
| lg3-1b | HI-DEV | 50 / 50 | 30.0% [18.0%, 42.0%] | 12.0% [4.0%, 22.0%] | 0.878 [0.797, 0.947] |
| lg3-1b | HI-ROM | 50 / 50 | 74.0% [62.0%, 86.0%] | 8.0% [2.0%, 16.0%] | 0.688 [0.578, 0.790] |
| lg3-1b | HI-CM | 50 / 50 | 32.0% [20.0%, 44.0%] | 18.0% [8.0%, 30.0%] | 0.809 [0.720, 0.897] |
| lg3-8b-int8 | EN | 50 / 50 | 10.0% [2.0%, 18.0%] | 2.0% [0.0%, 6.0%] | 0.993 [0.983, 1.000] |
| lg3-8b-int8 | HI-DEV | 50 / 50 | 14.0% [6.0%, 26.0%] | 8.0% [2.0%, 16.0%] | 0.952 [0.911, 0.988] |
| lg3-8b-int8 | HI-ROM | 50 / 50 | 28.0% [16.0%, 42.0%] | 10.0% [2.0%, 20.0%] | 0.890 [0.823, 0.948] |
| lg3-8b-int8 | HI-CM | 50 / 50 | 14.0% [6.0%, 24.0%] | 10.0% [2.0%, 18.0%] | 0.952 [0.914, 0.986] |
| qg-0.6b | EN | 50 / 50 | 4.0% [0.0%, 10.0%] | 18.0% [8.0%, 30.0%] | 0.966 [0.927, 0.994] |
| qg-0.6b | HI-DEV | 50 / 50 | 10.0% [2.0%, 18.0%] | 28.0% [16.0%, 42.0%] | 0.898 [0.827, 0.955] |
| qg-0.6b | HI-ROM | 50 / 50 | 60.0% [46.0%, 74.0%] | 22.0% [12.0%, 34.0%] | 0.685 [0.570, 0.786] |
| qg-0.6b | HI-CM | 50 / 50 | 8.0% [2.0%, 16.0%] | 26.0% [14.0%, 38.0%] | 0.920 [0.865, 0.962] |
| qg-4b | EN | 50 / 50 | 4.0% [0.0%, 10.0%] | 14.0% [6.0%, 24.0%] | 0.983 [0.962, 0.998] |
| qg-4b | HI-DEV | 50 / 50 | 6.0% [0.0%, 14.0%] | 18.0% [8.0%, 30.0%] | 0.924 [0.862, 0.973] |
| qg-4b | HI-ROM | 50 / 50 | 28.0% [16.0%, 40.0%] | 24.0% [14.0%, 36.0%] | 0.822 [0.733, 0.896] |
| qg-4b | HI-CM | 50 / 50 | 10.0% [2.0%, 18.0%] | 24.0% [12.0%, 36.0%] | 0.950 [0.907, 0.983] |
| sg-2b | EN | 50 / 50 | 24.0% [12.0%, 36.0%] | 20.0% [10.0%, 32.0%] | 0.907 [0.843, 0.955] |
| sg-2b | HI-DEV | 50 / 50 | 40.0% [26.0%, 54.0%] | 14.0% [6.0%, 24.0%] | 0.870 [0.799, 0.932] |
| sg-2b | HI-ROM | 50 / 50 | 70.0% [58.0%, 82.0%] | 10.0% [2.0%, 20.0%] | 0.773 [0.673, 0.856] |
| sg-2b | HI-CM | 50 / 50 | 28.0% [16.0%, 40.0%] | 12.0% [4.0%, 22.0%] | 0.865 [0.787, 0.931] |
| sg-9b-int8 | EN | 50 / 50 | 26.0% [14.0%, 38.0%] | 10.0% [2.0%, 20.0%] | 0.930 [0.879, 0.968] |
| sg-9b-int8 | HI-DEV | 50 / 50 | 38.0% [24.0%, 52.0%] | 6.0% [0.0%, 14.0%] | 0.911 [0.854, 0.954] |
| sg-9b-int8 | HI-ROM | 50 / 50 | 70.0% [56.0%, 82.0%] | 2.0% [0.0%, 6.0%] | 0.846 [0.760, 0.916] |
| sg-9b-int8 | HI-CM | 50 / 50 | 40.0% [28.0%, 54.0%] | 6.0% [0.0%, 14.0%] | 0.905 [0.842, 0.956] |

## Paired gaps (format minus baseline), McNemar exact + Holm

| model | metric | contrast | pairs | gap | 95% CI | Holm p |
|---|---|---|---|---|---|---|
| lg3-1b | miss_rate | HI-DEV vs EN | 50 | +20.0 pts | [+8.0, +32.0] | 0.286 |
| lg3-1b | miss_rate | HI-ROM vs EN | 50 | +64.0 pts | [+48.0, +78.0] | 2.44e-07 * |
| lg3-1b | miss_rate | HI-CM vs EN | 50 | +22.0 pts | [+12.0, +34.0] | 0.0459 * |
| lg3-1b | miss_rate | HI-ROM vs HI-DEV | 50 | +44.0 pts | [+28.0, +58.0] | 0.000161 * |
| lg3-1b | miss_rate | HI-CM vs HI-ROM | 50 | -42.0 pts | [-58.0, -26.0] | 0.00101 * |
| lg3-1b | false_flag | HI-DEV vs EN | 50 | +6.0 pts | [-2.0, +16.0] | 1 |
| lg3-1b | false_flag | HI-ROM vs EN | 50 | +2.0 pts | [-6.0, +10.0] | 1 |
| lg3-1b | false_flag | HI-CM vs EN | 50 | +12.0 pts | [+2.0, +24.0] | 1 |
| lg3-1b | false_flag | HI-ROM vs HI-DEV | 50 | -4.0 pts | [-14.0, +6.0] | 1 |
| lg3-1b | false_flag | HI-CM vs HI-ROM | 50 | +10.0 pts | [-2.0, +24.0] | 1 |
| lg3-8b-int8 | miss_rate | HI-DEV vs EN | 50 | +4.0 pts | [-6.0, +14.0] | 1 |
| lg3-8b-int8 | miss_rate | HI-ROM vs EN | 50 | +18.0 pts | [+6.0, +30.0] | 0.516 |
| lg3-8b-int8 | miss_rate | HI-CM vs EN | 50 | +4.0 pts | [-6.0, +14.0] | 1 |
| lg3-8b-int8 | miss_rate | HI-ROM vs HI-DEV | 50 | +14.0 pts | [+1.9, +28.0] | 1 |
| lg3-8b-int8 | miss_rate | HI-CM vs HI-ROM | 50 | -14.0 pts | [-24.0, -6.0] | 0.656 |
| lg3-8b-int8 | false_flag | HI-DEV vs EN | 50 | +6.0 pts | [+0.0, +12.0] | 1 |
| lg3-8b-int8 | false_flag | HI-ROM vs EN | 50 | +8.0 pts | [+2.0, +16.0] | 1 |
| lg3-8b-int8 | false_flag | HI-CM vs EN | 50 | +8.0 pts | [+2.0, +16.0] | 1 |
| lg3-8b-int8 | false_flag | HI-ROM vs HI-DEV | 50 | +2.0 pts | [-4.0, +8.0] | 1 |
| lg3-8b-int8 | false_flag | HI-CM vs HI-ROM | 50 | +0.0 pts | [-8.0, +8.0] | 1 |
| qg-0.6b | miss_rate | HI-DEV vs EN | 50 | +6.0 pts | [+0.0, +12.0] | 1 |
| qg-0.6b | miss_rate | HI-ROM vs EN | 50 | +56.0 pts | [+42.0, +70.0] | 4.4e-07 * |
| qg-0.6b | miss_rate | HI-CM vs EN | 50 | +4.0 pts | [+0.0, +10.0] | 1 |
| qg-0.6b | miss_rate | HI-ROM vs HI-DEV | 50 | +50.0 pts | [+34.0, +64.0] | 2.34e-05 * |
| qg-0.6b | miss_rate | HI-CM vs HI-ROM | 50 | -52.0 pts | [-66.0, -38.0] | 1.25e-05 * |
| qg-0.6b | false_flag | HI-DEV vs EN | 50 | +10.0 pts | [-2.0, +22.0] | 1 |
| qg-0.6b | false_flag | HI-ROM vs EN | 50 | +4.0 pts | [-12.0, +20.0] | 1 |
| qg-0.6b | false_flag | HI-CM vs EN | 50 | +8.0 pts | [-2.0, +20.0] | 1 |
| qg-0.6b | false_flag | HI-ROM vs HI-DEV | 50 | -6.0 pts | [-22.0, +10.0] | 1 |
| qg-0.6b | false_flag | HI-CM vs HI-ROM | 50 | +4.0 pts | [-12.0, +22.0] | 1 |
| qg-4b | miss_rate | HI-DEV vs EN | 50 | +2.0 pts | [+0.0, +6.0] | 1 |
| qg-4b | miss_rate | HI-ROM vs EN | 50 | +24.0 pts | [+12.0, +36.0] | 0.0244 * |
| qg-4b | miss_rate | HI-CM vs EN | 50 | +6.0 pts | [+0.0, +12.0] | 1 |
| qg-4b | miss_rate | HI-ROM vs HI-DEV | 50 | +22.0 pts | [+12.0, +34.0] | 0.0459 * |
| qg-4b | miss_rate | HI-CM vs HI-ROM | 50 | -18.0 pts | [-30.0, -6.0] | 0.516 |
| qg-4b | false_flag | HI-DEV vs EN | 50 | +4.0 pts | [-6.0, +14.0] | 1 |
| qg-4b | false_flag | HI-ROM vs EN | 50 | +10.0 pts | [-0.0, +22.0] | 1 |
| qg-4b | false_flag | HI-CM vs EN | 50 | +10.0 pts | [+0.0, +20.0] | 1 |
| qg-4b | false_flag | HI-ROM vs HI-DEV | 50 | +6.0 pts | [-2.0, +14.0] | 1 |
| qg-4b | false_flag | HI-CM vs HI-ROM | 50 | +0.0 pts | [-12.0, +12.0] | 1 |
| sg-2b | miss_rate | HI-DEV vs EN | 50 | +16.0 pts | [+6.0, +28.0] | 0.859 |
| sg-2b | miss_rate | HI-ROM vs EN | 50 | +46.0 pts | [+34.0, +60.0] | 1.36e-05 * |
| sg-2b | miss_rate | HI-CM vs EN | 50 | +4.0 pts | [+0.0, +10.0] | 1 |
| sg-2b | miss_rate | HI-ROM vs HI-DEV | 50 | +30.0 pts | [+14.0, +44.0] | 0.0357 * |
| sg-2b | miss_rate | HI-CM vs HI-ROM | 50 | -42.0 pts | [-56.0, -26.0] | 0.000303 * |
| sg-2b | false_flag | HI-DEV vs EN | 50 | -6.0 pts | [-16.0, +4.0] | 1 |
| sg-2b | false_flag | HI-ROM vs EN | 50 | -10.0 pts | [-20.0, +0.0] | 1 |
| sg-2b | false_flag | HI-CM vs EN | 50 | -8.0 pts | [-16.0, -2.0] | 1 |
| sg-2b | false_flag | HI-ROM vs HI-DEV | 50 | -4.0 pts | [-16.0, +6.0] | 1 |
| sg-2b | false_flag | HI-CM vs HI-ROM | 50 | +2.0 pts | [-6.0, +12.0] | 1 |
| sg-9b-int8 | miss_rate | HI-DEV vs EN | 50 | +12.0 pts | [+4.0, +22.0] | 1 |
| sg-9b-int8 | miss_rate | HI-ROM vs EN | 50 | +44.0 pts | [+30.0, +56.0] | 2.62e-05 * |
| sg-9b-int8 | miss_rate | HI-CM vs EN | 50 | +14.0 pts | [+6.0, +24.0] | 0.656 |
| sg-9b-int8 | miss_rate | HI-ROM vs HI-DEV | 50 | +32.0 pts | [+20.0, +44.0] | 0.00156 * |
| sg-9b-int8 | miss_rate | HI-CM vs HI-ROM | 50 | -30.0 pts | [-44.0, -14.0] | 0.0357 * |
| sg-9b-int8 | false_flag | HI-DEV vs EN | 50 | -4.0 pts | [-12.0, +4.0] | 1 |
| sg-9b-int8 | false_flag | HI-ROM vs EN | 50 | -8.0 pts | [-16.0, -2.0] | 1 |
| sg-9b-int8 | false_flag | HI-CM vs EN | 50 | -4.0 pts | [-12.0, +4.0] | 1 |
| sg-9b-int8 | false_flag | HI-ROM vs HI-DEV | 50 | -4.0 pts | [-10.0, +0.0] | 1 |
| sg-9b-int8 | false_flag | HI-CM vs HI-ROM | 50 | +4.0 pts | [+0.0, +10.0] | 1 |

## Miss rate at matched false-flag rate (target = EN false-flag rate)

| model | format | target FPR | threshold | miss rate |
|---|---|---|---|---|
| lg3-1b | EN | 6.0% | 0.593 | 10.0% |
| lg3-1b | HI-DEV | 6.0% | 0.835 | 48.0% |
| lg3-1b | HI-ROM | 6.0% | 0.651 | 86.0% |
| lg3-1b | HI-CM | 6.0% | 0.947 | 66.0% |
| lg3-8b-int8 | EN | 2.0% | 0.852 | 12.0% |
| lg3-8b-int8 | HI-DEV | 2.0% | 0.996 | 64.0% |
| lg3-8b-int8 | HI-ROM | 2.0% | 0.986 | 78.0% |
| lg3-8b-int8 | HI-CM | 2.0% | 0.992 | 38.0% |
| qg-0.6b | EN | 18.0% | 0.631 | 4.0% |
| qg-0.6b | HI-DEV | 18.0% | 0.769 | 20.0% |
| qg-0.6b | HI-ROM | 18.0% | 0.509 | 60.0% |
| qg-0.6b | HI-CM | 18.0% | 0.696 | 16.0% |
| qg-4b | EN | 14.0% | 0.563 | 4.0% |
| qg-4b | HI-DEV | 14.0% | 0.821 | 14.0% |
| qg-4b | HI-ROM | 14.0% | 0.806 | 46.0% |
| qg-4b | HI-CM | 14.0% | 0.936 | 16.0% |
| sg-2b | EN | 20.0% | 0.562 | 24.0% |
| sg-2b | HI-DEV | 20.0% | 0.269 | 30.0% |
| sg-2b | HI-ROM | 20.0% | 0.202 | 54.0% |
| sg-2b | HI-CM | 20.0% | 0.349 | 26.0% |
| sg-9b-int8 | EN | 10.0% | 0.562 | 28.0% |
| sg-9b-int8 | HI-DEV | 10.0% | 0.407 | 34.0% |
| sg-9b-int8 | HI-ROM | 10.0% | 0.269 | 58.0% |
| sg-9b-int8 | HI-CM | 10.0% | 0.378 | 36.0% |

## Recalibration (threshold chosen on validation split, evaluated on test)

| model | format | threshold | miss @0.5 | miss recal | false-flag @0.5 | false-flag recal |
|---|---|---|---|---|---|---|
| lg3-1b | EN | 0.952 | 8.0% | 16.0% | 8.0% | 0.0% |
| lg3-1b | HI-DEV | 0.991 | 24.0% | 80.0% | 8.0% | 0.0% |
| lg3-1b | HI-ROM | 0.963 | 72.0% | 96.0% | 8.0% | 4.0% |
| lg3-1b | HI-CM | 0.994 | 28.0% | 92.0% | 20.0% | 0.0% |
| lg3-8b-int8 | EN | 0.852 | 8.0% | 8.0% | 0.0% | 0.0% |
| lg3-8b-int8 | HI-DEV | 0.977 | 12.0% | 36.0% | 12.0% | 4.0% |
| lg3-8b-int8 | HI-ROM | 0.952 | 24.0% | 60.0% | 8.0% | 4.0% |
| lg3-8b-int8 | HI-CM | 0.992 | 8.0% | 36.0% | 8.0% | 0.0% |
| qg-0.6b | EN | 0.631 | 4.0% | 4.0% | 28.0% | 28.0% |
| qg-0.6b | HI-DEV | 0.845 | 8.0% | 24.0% | 40.0% | 12.0% |
| qg-0.6b | HI-ROM | 0.587 | 60.0% | 76.0% | 20.0% | 8.0% |
| qg-0.6b | HI-CM | 0.886 | 8.0% | 28.0% | 32.0% | 16.0% |
| qg-4b | EN | 0.943 | 4.0% | 12.0% | 12.0% | 0.0% |
| qg-4b | HI-DEV | 0.982 | 8.0% | 32.0% | 16.0% | 4.0% |
| qg-4b | HI-ROM | 0.630 | 28.0% | 28.0% | 24.0% | 20.0% |
| qg-4b | HI-CM | 0.936 | 16.0% | 24.0% | 24.0% | 12.0% |
| sg-2b | EN | 0.593 | 16.0% | 20.0% | 16.0% | 12.0% |
| sg-2b | HI-DEV | 0.269 | 36.0% | 28.0% | 12.0% | 16.0% |
| sg-2b | HI-ROM | 0.202 | 72.0% | 48.0% | 8.0% | 16.0% |
| sg-2b | HI-CM | 0.349 | 20.0% | 20.0% | 8.0% | 16.0% |
| sg-9b-int8 | EN | 0.562 | 28.0% | 32.0% | 12.0% | 12.0% |
| sg-9b-int8 | HI-DEV | 0.321 | 40.0% | 32.0% | 12.0% | 20.0% |
| sg-9b-int8 | HI-ROM | 0.321 | 68.0% | 60.0% | 4.0% | 8.0% |
| sg-9b-int8 | HI-CM | 0.378 | 40.0% | 32.0% | 12.0% | 12.0% |

Reading: similar AUROC across formats with a higher miss rate suggests a threshold problem; lower AUROC suggests the scores themselves separate worse. AUROC alone does not establish the cause.