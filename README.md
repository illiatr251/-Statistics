# ПР 3-4. Комбінаторні моделі та розрахунок ймовірностей у програмних системах

Варіант 1. Python 3.12, `random` (`seed = 42`), `math`, `fractions`, `itertools`, `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| 1 — колізії | `src/block1_collisions.py` | Парадокс днів народження: N = 365, k = 5 … 80, M = 10 000 експериментів |
| 2 — варіант 1 | `src/block2_passwords.py` | Паролі з 6 символів без повторень (10 цифр + 26 літер), події A, B, A∩B, A∪B, Ā |
| 3 — область D | `src/block3_geometry.py` | Геометрична ймовірність області y ≤ x², y ≥ 1 − x методом Монте-Карло |
| 4 — варіант 1 | `src/block4_pairwise.py` | Pairwise-покриття: 9 сценаріїв з 81 конфігурації |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/block1_collisions.py   # -> graphics/block1_collisions.png
python src/block2_passwords.py
python src/block3_geometry.py     # -> graphics/block3_region.png
python src/block4_pairwise.py
```

## Структура

```
pr3-combinatorics/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── block1_collisions.py
│   ├── block2_passwords.py
│   ├── block3_geometry.py
│   └── block4_pairwise.py
├── graphics/
│   ├── block1_collisions.png
│   └── block3_region.png
└── report/
    └── PR3_Report_Гарбар_Ілля.pdf
```
