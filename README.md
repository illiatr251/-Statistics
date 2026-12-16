# ПР 7-8. Формула повної ймовірності та формула Байєса

Варіант 1. Python 3.12, `random` (`seed = 42`), `itertools`, `matplotlib`.

| Блок | Файл | Що робить |
|---|---|---|
| 1 — байєсівське оновлення | `src/block1_ids.py` | WAF/IDS з трьома гіпотезами, збіжність W(H₃\|A) до P(H₃\|A) = 0,3830 |
| 2 — варіант 1 | `src/block2_servers.py` | Локалізація джерела збоїв: P(F) = 0,034, P(H₃\|F) ≈ 0,5882 |
| 3 — Naive Bayes | `src/block3_naive_bayes.py` | Класифікатор Spam/Ham зі згладжуванням Лапласа, матриця помилок, Accuracy/Precision/Recall/F1 |
| 4 — варіант 1 | `src/block4_spam_words.py` | Апостеріорна ймовірність спаму за трьома словами, P(Spam) = 0,20 |

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

python src/block1_ids.py          # -> graphics/block1_bayes_ids.png
python src/block2_servers.py      # -> graphics/block2_servers.png
python src/block3_naive_bayes.py
python src/block4_spam_words.py   # -> graphics/block4_spam_posterior.png
```

## Структура

```
pr7-bayes/
├── README.md
├── .gitignore
├── requirements.txt
├── src/
│   ├── block1_ids.py
│   ├── block2_servers.py
│   ├── block3_naive_bayes.py
│   └── block4_spam_words.py
├── graphics/
│   ├── block1_bayes_ids.png
│   ├── block2_servers.png
│   └── block4_spam_posterior.png
└── report/
    └── PR7_Report_Гарбар_Ілля.pdf
```
