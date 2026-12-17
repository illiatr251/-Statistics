# ПР 13-14. Точкові та інтервальні оцінки параметрів розподілу

Варіант 1. Python 3.12, `numpy` (`default_rng(42)`), `scipy.stats`, `statsmodels`, `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| 1 — MoM vs MLE | `src/block1_mom_mle.py` | Оцінки λ для Exp(0,04) на 1000 вибірках для n = 5…10 000: M[λ̂], Bias, MSE |
| 2 — варіант 1 | `src/block2_confidence.py` | Час відповіді мікросервісу (n = 50, x̄ = 142,5 мс, S = 18,2 мс): ДІ для μ, σ², σ при γ = 0,95 і 0,99 |
| 3 — частка | `src/block3_proportion.py` | ДІ Волда та Вілсона для частки помилок 35/500, ширина від n, мінімальний n для ε ≤ 0,01 |
| 4 — варіант 1 | `src/block4_sla.py` | SLA затримки (n = 60, x̄ = 95 мс, S = 12 мс): 95 % ДІ для середнього та перевірка SLA = 100 мс |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/block1_mom_mle.py      # -> graphics/block1_bias_mse.png
python src/block2_confidence.py   # -> graphics/block2_intervals.png
python src/block3_proportion.py   # -> graphics/block3_width.png
python src/block4_sla.py          # -> graphics/block4_sla.png
```

## Структура

```
pr13-estimation/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── block1_mom_mle.py
│   ├── block2_confidence.py
│   ├── block3_proportion.py
│   └── block4_sla.py
├── graphics/
│   ├── block1_bias_mse.png
│   ├── block2_intervals.png
│   ├── block3_width.png
│   └── block4_sla.png
└── report/
    └── PR13_Report_Гарбар_Ілля.pdf
```
