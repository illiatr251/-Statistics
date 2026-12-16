"""
ПР 7-8. Блок 3 - наївний байєсівський класифікатор Spam/Ham за словами w1 = «free», w2 = «click».
P(Spam) = 0,30; P(w1|Spam) = 0,80, P(w2|Spam) = 0,60; P(w1|Ham) = 0,05, P(w2|Ham) = 0,10.
"""
import random
from itertools import product

SEED = 42
N_TRAIN = 10_000
N_TEST = 10_000
WORDS = ["free", "click"]

P_CLASS = {"Spam": 0.30, "Ham": 0.70}
P_WORD = {"Spam": [0.80, 0.60], "Ham": [0.05, 0.10]}


def generate(n: int, rng: random.Random) -> list[tuple[str, tuple[int, ...]]]:
    """Генерує n повідомлень: клас за апріорною ймовірністю, слова - незалежно за P(w|C)."""
    data = []
    for _ in range(n):
        c = "Spam" if rng.random() < P_CLASS["Spam"] else "Ham"
        x = tuple(int(rng.random() < p) for p in P_WORD[c])
        data.append((c, x))
    return data


def train(data, alpha: float = 1.0):
    """Оцінює P(C) та P(w|C) за частотами зі згладжуванням Лапласа (alpha = 1)."""
    classes = ["Spam", "Ham"]
    n_c = {c: sum(1 for cc, _ in data if cc == c) for c in classes}
    prior = {c: n_c[c] / len(data) for c in classes}
    lik = {c: [(sum(x[j] for cc, x in data if cc == c) + alpha) / (n_c[c] + 2 * alpha)
               for j in range(len(WORDS))] for c in classes}
    return prior, lik


def score(c: str, x, prior, lik) -> float:
    """P(C) · ∏ P(wj|C)^xj · (1 − P(wj|C))^(1−xj)."""
    s = prior[c]
    for j, xj in enumerate(x):
        s *= lik[c][j] if xj else 1 - lik[c][j]
    return s


def classify(x, prior, lik) -> str:
    return max(("Spam", "Ham"), key=lambda c: score(c, x, prior, lik))


def metrics(tp, fp, tn, fn):
    acc = (tp + tn) / (tp + tn + fp + fn)
    prec = tp / (tp + fp)
    rec = tp / (tp + fn)
    f1 = 2 * prec * rec / (prec + rec)
    return acc, prec, rec, f1


def main() -> None:
    rng = random.Random(SEED)
    train_set = generate(N_TRAIN, rng)
    test_set = generate(N_TEST, rng)
    prior, lik = train(train_set)

    print("=" * 66)
    print("БЛОК 3. Naive Bayes: Spam / Ham за словами «free», «click»")
    print("=" * 66)
    print(f"Навчальна вибірка {N_TRAIN}, згладжування Лапласа (α = 1):")
    for c in ("Spam", "Ham"):
        print(f"  P({c}) = {prior[c]:.4f} (задано {P_CLASS[c]}), "
              + ", ".join(f"P({w}|{c}) = {lik[c][j]:.4f} (задано {P_WORD[c][j]})"
                          for j, w in enumerate(WORDS)))
    print()
    print("Правило MAP для кожного вектора ознак X = (free, click):")
    for x in product((1, 0), repeat=2):
        s, h = score("Spam", x, prior, lik), score("Ham", x, prior, lik)
        print(f"  X = {x}: Spam {s:.4f}, Ham {h:.4f}  ->  {classify(x, prior, lik)}, "
              f"P(Spam|X) = {s / (s + h):.4f}")

    tp = fp = tn = fn = 0
    for c, x in test_set:
        pred = classify(x, prior, lik)
        if pred == "Spam":
            tp += c == "Spam"
            fp += c == "Ham"
        else:
            tn += c == "Ham"
            fn += c == "Spam"
    acc, prec, rec, f1 = metrics(tp, fp, tn, fn)
    # теоретичні метрики при відомих параметрах: Spam  <=>  є слово «free»
    t_acc, t_prec, t_rec, t_f1 = metrics(0.30 * 0.80, 0.70 * 0.05, 0.70 * 0.95, 0.30 * 0.20)

    print()
    print(f"Тестова вибірка N = {N_TEST}. Матриця помилок:")
    print(f"{'':>16} | {'прогноз Spam':>12} | {'прогноз Ham':>11}")
    print(f"{'реально Spam':>16} | {'TP = ' + str(tp):>12} | {'FN = ' + str(fn):>11}")
    print(f"{'реально Ham':>16} | {'FP = ' + str(fp):>12} | {'TN = ' + str(tn):>11}")
    print()
    print(f"{'Метрика':>9} | {'Симуляція':>9} | {'Теорія':>7}")
    print("-" * 34)
    for name, v, t in [("Accuracy", acc, t_acc), ("Precision", prec, t_prec),
                       ("Recall", rec, t_rec), ("F1", f1, t_f1)]:
        print(f"{name:>9} | {v:>9.4f} | {t:>7.4f}")


if __name__ == "__main__":
    main()
