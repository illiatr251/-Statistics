# ПР 15-16. Перевірка гіпотез, кореляція та регресія

Варіант 1. Python 3.12, `numpy` (`default_rng(42)`), `scipy.stats`, `statsmodels`, `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| 1 — χ² Пірсона | `src/block1_chi2.py` | Перевірка нормальності затримки API (n = 200, k = 8): pᵢ, Eᵢ, χ²спост, χ²крит, p-value |
| 2 — варіант 1 | `src/block2_ab_regression.py` | A/B тест кешу Redis (t-критерій, Cohen's d), регресія часу відгуку від CPU (r, R²) |
| 3 — множинна регресія | `src/block3_multiple_regression.py` | Ŷ = β₀ + β₁X₁ + β₂X₂ через statsmodels OLS, R², R²_adj, ANOVA, F-критерій, залишки |
| 4 — варіант 1 | `src/block4_datacenters.py` | t-тест затримок дата-центрів Київ vs Франкфурт, α = 0,01 |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/block1_chi2.py                  # -> graphics/block1_chi2.png
python src/block2_ab_regression.py         # -> graphics/block2_ab_regression.png
python src/block3_multiple_regression.py   # -> graphics/block3_regression.png
python src/block4_datacenters.py           # -> graphics/block4_datacenters.png
```

## Структура

```
pr15-hypotheses-regression/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── block1_chi2.py
│   ├── block2_ab_regression.py
│   ├── block3_multiple_regression.py
│   └── block4_datacenters.py
├── graphics/
│   ├── block1_chi2.png
│   ├── block2_ab_regression.png
│   ├── block3_regression.png
│   └── block4_datacenters.png
└── report/
    └── PR15_Report_Гарбар_Ілля.pdf
```
