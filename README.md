# The Fear of Numbers
## Are we bad at mathematics, or just afraid of it?

**Dr. Supriya Nagpal** · Education research · OECD PISA 2022 · SQL, Python and interactive visualisation

[View dashboard source](public/index.html) · [Read the article](docs/Research.pdf) · [Reproduce the analysis](analysis/README.md) · [Publish the website](DEPLOY.md)

In Japan, an estimated **16.9% of top performers reported elevated maths anxiety** (95% CI 14.6–19.2%). Performance and anxiety can coexist. A score alone leaves part of the student experience invisible.

## Problem statement

People often react with surprise when I say I studied mathematics. Their reaction made me curious about a common assumption that those who do well in mathematics must find it easy to face. If schools identify anxious students through marks alone, who might they miss?

This project measures how often strong performance and anxiety overlap in PISA 2022. It asks how the relationship varies across education systems and how teacher support, confidence and socioeconomic circumstances fit into the picture. It does not directly measure the effect of stereotypes.

## Why this project matters

A high mark tells us what a student achieved on the assessment. It gives little direct evidence about how the student felt. A school deciding whom to invite to a maths support programme could overlook anxious high performers. Teachers can use the dashboard to question that assumption. Researchers can inspect the strength, uncertainty and coverage of each finding before designing a follow-up study.

## Questions, methods and answers

| Research question | Analysis | Finding |
| --- | --- | --- |
| Does anxiety imply poor performance? | Weighted Pearson correlation for each system | All 76 estimates were negative. The median was −0.22. The pattern leaves substantial individual variation. |
| Can high performers feel anxious? | Compare elevated anxiety within achievement groups | In Japan 16.9% at Levels 5–6 and 25.3% below Level 5 met the threshold. Estimates for the top group were reportable in 59 systems. |
| Does reported anxiety differ across systems? | Compare weighted ANXMAT means | Finland −0.29 and Guatemala +0.68 marked the observed range. These are index units. |
| Is perceived teacher support related to anxiety? | Within-system weighted regression of anxiety on support | In 66 of 75 systems the interval lay below zero. Eight included zero. The Dominican Republic had a positive interval. |
| Is confidence associated with performance after socioeconomic adjustment? | Regress each maths plausible value on MATHEFF and ESCS | All 75 adjusted coefficients were positive with intervals above zero. Japan's coefficient was +34.1 points (95% CI 31.6–36.5). |

These are independent estimates from this project. The median and system counts give each system equal importance. They are not global student estimates.

## Data and scope

Source: [OECD PISA 2022 database](https://www.oecd.org/en/data/datasets/pisa-2022-database.html), international student questionnaire CY08MSP_STU_QQQ.SAV. The [analysis notes](analysis/README.md) record the public mirror and SHA-256 used. The repository includes aggregate outputs only. The map uses [Natural Earth](https://www.naturalearthdata.com/) boundaries. Regional estimates apply only to the participating areas.

Of 613,744 source records, 475,792 contributed to the principal anxiety and performance analysis. Separate complete-case samples covered 450,966 for teacher support and 462,038 for confidence. Missingness means the same students do not necessarily appear in every model.

| Variable | Meaning |
| --- | --- |
| CNT, CNTSTUID | System and student identifiers used for checks |
| ANXMAT | Self-reported mathematics anxiety. Higher values indicate more anxiety. |
| PV1MATH–PV10MATH | Ten plausible achievement values for population estimation |
| MATHEFF | Confidence in completing formal and applied mathematics tasks |
| TEACHSUP | Perceived support from mathematics teachers |
| ESCS | Economic, social and cultural status |
| W_FSTUWT, W_FSTURWT1–80 | Final student and survey replicate weights |

## Analytical design

1. Read selected SPSS fields in Python. Decode system names and handle missing values. DuckDB SQL checks uniqueness, excludes nonpositive final weights and groups weighted and unweighted coverage using a CTE, CASE, GROUP BY and window functions.
2. Define elevated anxiety as ANXMAT ≥ 1. This is a study threshold, not a clinical diagnosis. PISA top performance begins at Level 5 (606.99 points). Below Level 5 includes many capable students.
3. Recalculate achievement membership separately for each plausible value. For a weighted proportion, divide the weighted number meeting the condition by the weighted number in the relevant group. Average the ten estimates.
4. For each estimate, calculate sampling variance from the sum of squared deviations of 80 replicate estimates from their full-weight estimate, divided by 20. For achievement results, average those variances and add 1.1 times the sample variance across the ten estimates. Use the square root as the standard error.
5. Construct approximate 95% intervals as estimate ± 1.96 SE. Test zero correlations and slopes with two-sided normal tests. These tests are exploratory and unadjusted for multiple comparisons. Differences in group percentages are descriptive.
6. Require at least 100 records for main analyses, 30 subgroup records in each draw for achievement-group shares and 50 for band estimates. Six anxiety bands use breaks at −1, −0.5, 0, 0.5 and 1. Inspect [coverage](analysis/audit.csv) and [model estimates](analysis/results.csv).

**A worked interpretation.** For Japan, start with top performers and ask what share met the anxiety threshold. The answer is 16.9%. Reverse the groups and ask what share of students with elevated anxiety were top performers. That estimate is 16.8%. The similarity is coincidental. The two denominators answer different questions.

## Using the dashboard

Open public/index.html in a modern browser. The website works without a Python server or database. GitHub's source viewer shows code. Use the Vercel URL for interactive viewing.

- **Overview** explores score patterns and geography. Open the level guide before interpreting the groups.
- **Groups** separates the distribution of anxiety from achievement within each band.
- **Compare** lets you inspect estimates, swap systems and compare ranks. A higher rank can mean higher anxiety.
- **Research** shows coverage, sampling precision, interval direction and data sources.

## Recommendations and limitations

Invite students across achievement levels to give voluntary feedback on anxiety. Ask about specific situations such as tests or being called to the board. Use group summaries and avoid labelling individuals. If a school introduces support, record baseline measures and evaluate change against a comparison group.

PISA provides a cross-sectional snapshot. Confidence could grow after success, and teachers might respond to distress. Reporting norms, missing data, sampling limitations and unequal subgroup sizes matter. Do not infer causality from a regression or treat a system average as an individual prediction. Normal intervals can extend outside feasible percentage bounds for small groups. The threshold and reporting rules are analytical choices.

**Next research steps** include testing alternative thresholds, fitting models with school-level covariates and tracking beliefs about talent, anxiety and achievement over time. A longitudinal design could help distinguish prior performance from later anxiety.

## Files and validation

The site lives in public/index.html. No build is required. The analysis folder contains SQL, Python, aggregate CSV and JSON outputs, numerical checks and a data refresh script. The PDF is a fixed research article. Run python check_site.py at the repository root to check the embedded tables against the aggregate files. The test does not require the student file.

Further reading: [PISA 2022 Technical Report](https://doi.org/10.1787/01820d6d-en) · [Volume I, Table I.3.1](https://doi.org/10.1787/53f23881-en) · [Volume II](https://doi.org/10.1787/a97db61c-en) · [Volume V](https://doi.org/10.1787/c2e44201-en).
