# ПР 9-10. Неперервні випадкові величини

Варіант 1. Python 3.12, `numpy` (`default_rng(42)`), `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| 1 — ЦГТ | `src/block1_clt.py` | Суми k незалежних U(0, 1), k ∈ {1, 2, 5, 12, 30}: гістограми Z_k, M, D, асиметрія, ексцес |
| 2 — варіант 1 | `src/block2_api_latency.py` | Затримка API X ~ U(10, 50) мс: M, D, σ, P(20 ≤ X ≤ 40), гістограма та ECDF |
| 3 — Latency Tail | `src/block3_latency_tail.py` | Суміш 0,9·N(20, 4²) + 0,1·Exp(0,01): перцентилі p50, p90, p95, p99 |
| 4 — варіант 1 | `src/block4_5g_latency.py` | Затримка 5G N(5; 1,5²) з викидами, ймовірність порушення SLA P(X > 10 мс) |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/block1_clt.py            # -> graphics/block1_clt.png
python src/block2_api_latency.py    # -> graphics/block2_uniform.png
python src/block3_latency_tail.py   # -> graphics/block3_latency_tail.png
python src/block4_5g_latency.py     # -> graphics/block4_5g_latency.png
```

## Структура

```
pr9-continuous/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── block1_clt.py
│   ├── block2_api_latency.py
│   ├── block3_latency_tail.py
│   └── block4_5g_latency.py
├── graphics/
│   ├── block1_clt.png
│   ├── block2_uniform.png
│   ├── block3_latency_tail.png
│   └── block4_5g_latency.png
└── report/
    └── PR9_Report_Гарбар_Ілля.pdf
```
