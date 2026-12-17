# ПР 11-12. Первинна обробка статистичних даних

Варіант 1. Python 3.12, `numpy` (`np.random.seed(42)`), `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| — | `src/stats_utils.py` | Спільні функції: числові характеристики, формула Стерджеса, інтервальний ряд, межі IQR |
| 1 — ECDF | `src/block1_ecdf.py` | Вибірка n = 20: варіаційний ряд, статистичний розподіл, x̄, s², S², медіана, мода, R, V, ECDF |
| 2 — варіант 1 | `src/block2_grouping.py` | Затримка мікросервісу N(150, 20²) + 5 % U(200, 300), n = 200: інтервальний ряд, гістограма, полігон |
| 3 — Outliers | `src/block3_outliers.py` | 10 аномалій > x̄ + 5S, Boxplot, фільтрація за IQR, робастність медіани |
| 4 — варіант 1 | `src/block4_cpu_logs.py` | Логи завантаження CPU, n = 300: гістограма, x̄, S, медіана, V, висновок про однорідність |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/block1_ecdf.py        # -> graphics/block1_ecdf.png
python src/block2_grouping.py    # -> graphics/block2_histogram.png
python src/block3_outliers.py    # -> graphics/block3_boxplot.png
python src/block4_cpu_logs.py    # -> graphics/block4_cpu.png
```

## Структура

```
pr11-sample-processing/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── stats_utils.py
│   ├── block1_ecdf.py
│   ├── block2_grouping.py
│   ├── block3_outliers.py
│   └── block4_cpu_logs.py
├── graphics/
│   ├── block1_ecdf.png
│   ├── block2_histogram.png
│   ├── block3_boxplot.png
│   └── block4_cpu.png
└── report/
    └── PR11_Report_Гарбар_Ілля.pdf
```
