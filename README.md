# ПР 1-2. Моделювання випадкових подій засобами програмування

Варіант 1. Python 3.12, `random` (Mersenne Twister, `seed = 42`), `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| 1 — ЗВЧ | `src/main.py` | Випробування Бернуллі з P(A) = 5/36, частота W(A) і похибка Δ для N = 10 … 10⁶ |
| 2 — варіант 1 | `src/block2_variants.py` | Дві гральні кістки: A = «сума = 8», B = «максимум ≥ 5»; P(A), P(B), P(A∩B), P(A∪B), P(Ā) |
| 3 — π | `src/main.py` | Оцінка π ≈ 4M/N методом Монте-Карло |
| 4 — варіант 1 | `src/block4_reliability.py` | Надійність сервісу: 75 помилок на 5000 запусків |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/main.py               # блоки 1 і 3 -> graphics/simulation_results.png
python src/block2_variants.py    # блок 2     -> graphics/block2_dice.png
python src/block4_reliability.py # блок 4
```

Результати відтворювані завдяки фіксованому `seed = 42`.

## Структура

```
pr1-probability-simulation/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── main.py
│   ├── block2_variants.py
│   └── block4_reliability.py
├── graphics/
│   ├── simulation_results.png
│   └── block2_dice.png
└── report/
    └── PR1_Report_Гарбар_Ілля.pdf
```
