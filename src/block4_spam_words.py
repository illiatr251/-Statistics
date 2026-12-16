"""
ПР 7-8. Блок 4, варіант 1 - детекція спаму на базі трьох слів.
P(Spam) = 0,20. Ознаки: w1 = «free», w2 = «click», w3 = «winner».
Правдоподібності w1, w2 взято з Блоку 3, для w3 обрано P(w3|Spam) = 0,40, P(w3|Ham) = 0,02.
"""
import random
from itertools import product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 42
N = 100_000
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"
WORDS = ["free", "click", "winner"]
P_SPAM = 0.20
P_WORD = {"Spam": [0.80, 0.60, 0.40], "Ham": [0.05, 0.10, 0.02]}


def likelihood(c: str, x) -> float:
    p = 1.0
    for j, xj in enumerate(x):
        p *= P_WORD[c][j] if xj else 1 - P_WORD[c][j]
    return p


def posterior_spam(x) -> float:
    """Формула Байєса: P(Spam|x) = P(Spam)P(x|Spam) / [P(Spam)P(x|Spam) + P(Ham)P(x|Ham)]."""
    s = P_SPAM * likelihood("Spam", x)
    h = (1 - P_SPAM) * likelihood("Ham", x)
    return s / (s + h)


def generate(rng: random.Random):
    c = "Spam" if rng.random() < P_SPAM else "Ham"
    return c, tuple(int(rng.random() < p) for p in P_WORD[c])


def main() -> None:
    rng = random.Random(SEED)
    combos = list(product((0, 1), repeat=3))
    total = dict.fromkeys(combos, 0)
    spam = dict.fromkeys(combos, 0)
    tp = fp = tn = fn = 0
    for _ in range(N):
        c, x = generate(rng)
        total[x] += 1
        spam[x] += c == "Spam"
        pred_spam = posterior_spam(x) > 0.5          # рішення за максимумом апостеріорної ймовірності
        if pred_spam:
            tp += c == "Spam"; fp += c == "Ham"
        else:
            tn += c == "Ham"; fn += c == "Spam"

    print("=" * 72)
    print("БЛОК 4. Варіант 1 - детекція спаму за трьома словами, P(Spam) = 0,20")
    print("=" * 72)
    print("P(w|Spam) = 0,80 / 0,60 / 0,40;  P(w|Ham) = 0,05 / 0,10 / 0,02  (free/click/winner)")
    print()
    print(f"{'(free,click,winner)':>20} | {'листів':>6} | {'P(Spam|x)':>9} | {'W(Spam|x)':>9} | "
          f"{'Δ':>6} | {'рішення':>7}")
    print("-" * 72)
    theo, emp = [], []
    for x in sorted(combos, key=posterior_spam):
        p, w = posterior_spam(x), spam[x] / total[x]
        theo.append(p); emp.append(w)
        print(f"{str(x):>20} | {total[x]:>6} | {p:>9.4f} | {w:>9.4f} | {abs(w - p):>6.4f} | "
              f"{'Spam' if p > 0.5 else 'Ham':>7}")
    acc = (tp + tn) / N
    prec = tp / (tp + fp)
    rec = tp / (tp + fn)
    f1 = 2 * prec * rec / (prec + rec)
    print()
    print(f"Порівняння з реальним класом (N = {N}): TP = {tp}, FP = {fp}, TN = {tn}, FN = {fn}")
    print(f"Accuracy = {acc:.4f}, Precision = {prec:.4f}, Recall = {rec:.4f}, F1 = {f1:.4f}")

    GRAPHICS.mkdir(exist_ok=True)
    labels = [str(x).replace(" ", "") for x in sorted(combos, key=posterior_spam)]
    fig, ax = plt.subplots(figsize=(10, 4.8))
    xs = range(len(labels))
    ax.bar([i - 0.2 for i in xs], theo, 0.4, color="#d64545", label="P(Spam|x) – формула Байєса")
    ax.bar([i + 0.2 for i in xs], emp, 0.4, color="#2a6fdb", label="W(Spam|x) – симуляція")
    ax.axhline(0.5, color="gray", ls="--", lw=0.8)
    ax.set_xticks(list(xs), labels)
    ax.set_xlabel("Вектор ознак (free, click, winner)")
    ax.set_ylabel("Ймовірність спаму")
    ax.set_title("Апостеріорна ймовірність спаму для кожної комбінації слів")
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend(loc="upper left")
    fig.tight_layout()
    out = GRAPHICS / "block4_spam_posterior.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
