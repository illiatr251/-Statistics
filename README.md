# ПР 5-6. Умовна ймовірність, теореми додавання та множення ймовірностей

Варіант 1. Python 3.12, `random` (`seed = 42`), `math`, `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| 1 — умовна ймовірність | `src/block1_conditional.py` | JOIN-запити і затримки: W(A), W(B), W(A∩B), W(A\|B), W(B\|A), збіжність до P(B\|A) = 0,75 |
| 2 — варіант 1 | `src/block2_routers.py` | Два незалежні маршрутизатори: теореми додавання і множення, умовні ймовірності |
| 3 — надійність системи | `src/block3_system.py` | LB → [Web1 || Web2] → [DB1 || DB2], P_sys ≈ 0,9678 |
| 4 — варіант 1 | `src/block4_mesh.py` | Ланцюжок з 3 мікросервісів, частка відмов через кожен сервіс |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/block1_conditional.py   # -> graphics/block1_conditional.png
python src/block2_routers.py
python src/block3_system.py        # -> graphics/block3_reliability.png
python src/block4_mesh.py
```

## Структура

```
pr5-conditional-probability/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── block1_conditional.py
│   ├── block2_routers.py
│   ├── block3_system.py
│   └── block4_mesh.py
├── graphics/
│   ├── block1_conditional.png
│   └── block3_reliability.png
└── report/
    └── PR5_Report_Гарбар_Ілля.pdf
```
