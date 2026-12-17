"""
ПР 11-12. Блок 1 - обробка незгрупованої вибірки n = 20 (затримки функції, мс) та ECDF.
"""
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from stats_utils import describe

GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"
X_RAW = [23.4, 18.2, 25.1, 21.0, 18.2, 29.5, 23.4, 21.0, 27.8, 18.2,
         23.4, 25.1, 31.0, 21.0, 23.4, 19.8, 27.8, 23.4, 21.0, 25.1]


def distribution(x: list[float]) -> list[tuple[float, int, float]]:
    cnt = Counter(x)
    return [(v, cnt[v], cnt[v] / len(x)) for v in sorted(cnt)]


def mode(x: list[float]) -> float:
    return Counter(x).most_common(1)[0][0]


def main() -> None:
    x = np.array(X_RAW)
    d = describe(x)
    dist = distribution(X_RAW)

    print("=" * 60)
    print("БЛОК 1. Незгрупована вибірка n = 20, затримки функції (мс)")
    print("=" * 60)
    print("Ранжований ряд:", " ".join(f"{v:.1f}" for v in sorted(X_RAW)))
    print()
    print(f"{'x_i':>6} | {'n_i':>3} | {'w_i':>5} | {'F*(x) при x > x_i':>17}")
    print("-" * 44)
    acc = 0
    for v, ni, wi in dist:
        acc += ni
        print(f"{v:>6.1f} | {ni:>3} | {wi:>5.2f} | {acc / len(X_RAW):>17.2f}")
    print(f"{'Σ':>6} | {sum(n for _, n, _ in dist):>3} | {sum(w for *_, w in dist):>5.2f}")
    print()
    print(f"x̄ = {d['mean']:.4f} мс")
    print(f"s² = {d['s2']:.4f},  S² = n/(n-1)·s² = {d['S2']:.4f},  S = {d['S']:.4f} мс")
    print(f"медіана = {d['median']:.2f} мс, мода Mo = {mode(X_RAW):.1f} мс, "
          f"R = {d['max']:.1f} - {d['min']:.1f} = {d['R']:.1f} мс")
    print(f"V = S/x̄·100% = {d['V']:.2f} % -> розсіювання помірне, вибірка однорідна")

    GRAPHICS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 4.6))
    vals = [v for v, *_ in dist]
    cum = np.cumsum([n for _, n, _ in dist]) / len(X_RAW)
    left = [vals[0] - 3] + vals
    right = vals + [vals[-1] + 3]
    levels = [0.0] + list(cum)
    for i, (a, b, y) in enumerate(zip(left, right, levels)):
        ax.hlines(y, a, b, color="#2a6fdb", lw=2.2)
        if i > 0:
            ax.plot(a, y, "o", mfc="white", mec="#2a6fdb", ms=5)    # F*(x_i) = частка x_j < x_i
        if i < len(vals):
            ax.plot(b, y, "o", color="#2a6fdb", ms=5)               # неперервність зліва
    ax.set_xticks(vals)
    ax.set_xlabel("Затримка, мс")
    ax.set_ylabel("F*ₙ(x)")
    ax.set_title("Емпірична функція розподілу F*ₙ(x) = nₓ / n")
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block1_ecdf.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
