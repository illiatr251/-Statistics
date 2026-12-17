"""
ПР 11-12. Блок 2, варіант 1 - затримка мікросервісу A (мс):
N(150, 20²) + 5 % сплесків U(200, 300), n = 200, np.random.seed(42).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from stats_utils import describe, interval_series, sturges

N = 200
SPIKE_SHARE = 0.05
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def generate_sample() -> np.ndarray:
    np.random.seed(42)
    n_spike = int(N * SPIKE_SHARE)
    x = np.concatenate([np.random.normal(150, 20, N - n_spike),
                        np.random.uniform(200, 300, n_spike)])
    np.random.shuffle(x)
    return x


def main() -> None:
    x = generate_sample()
    d = describe(x)
    k = sturges(N)
    h, edges, mids, freq, w, p = interval_series(x, k)
    m_grp = (freq * mids).sum() / N
    s2_grp = (freq * (mids - m_grp) ** 2).sum() / (N - 1)

    print("=" * 70)
    print("БЛОК 2. Варіант 1 - затримка мікросервісу A: N(150, 20²) + 5 % U(200, 300)")
    print("=" * 70)
    print(f"n = {N}, x_min = {d['min']:.2f}, x_max = {d['max']:.2f}, R = {d['R']:.2f} мс")
    print(f"k = 1 + [3,322·lg 200] = {k}, h = R/k = {h:.4f} мс")
    print()
    print(f"{'№':>2} | {'[a_i; a_i+1)':>17} | {'x_i':>7} | {'n_i':>3} | {'w_i':>6} | {'p_i = w_i/h':>11}")
    print("-" * 70)
    for i in range(k):
        print(f"{i + 1:>2} | {edges[i]:>7.2f}; {edges[i + 1]:>7.2f} | {mids[i]:>7.2f} | "
              f"{freq[i]:>3} | {w[i]:>6.3f} | {p[i]:>11.5f}")
    print(f"{'Σ':>2} | {'':>17} | {'':>7} | {freq.sum():>3} | {w.sum():>6.3f} |")
    print()
    print(f"{'Оцінка':<10} | {'незгрупована':>12} | {'згрупована':>10} | {'похибка, %':>10}")
    print("-" * 52)
    print(f"{'x̄':<10} | {d['mean']:>12.4f} | {m_grp:>10.4f} | "
          f"{abs(m_grp - d['mean']) / d['mean'] * 100:>10.3f}")
    print(f"{'S²':<10} | {d['S2']:>12.4f} | {s2_grp:>10.4f} | "
          f"{abs(s2_grp - d['S2']) / d['S2'] * 100:>10.3f}")
    print(f"{'S':<10} | {d['S']:>12.4f} | {s2_grp ** 0.5:>10.4f} | "
          f"{abs(s2_grp ** 0.5 - d['S']) / d['S'] * 100:>10.3f}")
    print()
    print(f"медіана = {d['median']:.2f} мс, V = {d['V']:.2f} %")
    print(f"Поправка Шеппарда h²/12 = {h ** 2 / 12:.2f}: на стільки групування в середньому завищує S²")

    GRAPHICS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.bar(edges[:-1], p, width=h, align="edge", color="#2a6fdb", alpha=0.55, edgecolor="white",
           label="Гістограма щільності pᵢ = wᵢ/h")
    poly_x = np.concatenate([[mids[0] - h], mids, [mids[-1] + h]])
    poly_y = np.concatenate([[0], p, [0]])
    ax.plot(poly_x, poly_y, "o-", color="#d64545", lw=2, label="Полігон частот")
    ax.axvline(d["mean"], color="black", ls="--", lw=1.2, label=f"x̄ = {d['mean']:.1f} мс")
    ax.axvline(d["median"], color="#2b9348", ls=":", lw=1.6, label=f"Медіана = {d['median']:.1f} мс")
    ax.set_xticks(edges, [f"{e:.0f}" for e in edges])
    ax.set_xlabel("Затримка, мс")
    ax.set_ylabel("Щільність відносних частот")
    ax.set_title(f"Інтервальний ряд: k = {k}, h = {h:.2f} мс")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = GRAPHICS / "block2_histogram.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
