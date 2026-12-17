# Reproducing the PISA estimates

The dashboard is ready to publish without Python. These optional files reproduce the underlying tables. Run from this analysis directory with Python 3.12. The SQL uses DuckDB. No PostgreSQL server is required.

Download the 2022 international SPSS student questionnaire and performance file CY08MSP_STU_QQQ.SAV from https://www.oecd.org/en/data/datasets/pisa-2022-database.html . Extract and rename it mirror.sav here. The original analysis used https://huggingface.co/datasets/kurtcobain1994/PISA_2022/tree/589b48334b4d12f538a0dae20070e5e1ca99d63a and SHA-256 9e4eddacd25e10c145f7bfe817fc99a5b8df544536e5ea1dfd7230c988916a8c. Different releases may change results.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test_analysis.py
.\.venv\Scripts\python.exe analyse.py mirror.sav
.\.venv\Scripts\python.exe band.py
.\.venv\Scripts\python.exe extra_stats.py
.\.venv\Scripts\python.exe rebuild.py
```

Check each step before proceeding. analyse.py writes results.csv and audit.csv. band.py and extra_stats.py write bands.json and extras.json. rebuild.py refreshes the data in public/index.html. Review the changes before committing. The PDF is a fixed study summary. No student records should be committed.

The analyses use final student weights, 80 Fay replicates and 10 plausible values for maths. ANXMAT ≥ 1 is the project's elevated anxiety threshold. Levels 5–6 start at 606.99. Main estimates require 100 complete records and at least 30 subgroup records per draw for performance shares. Band estimates require 50 observations. See the dashboard's Research tab for further methods.
