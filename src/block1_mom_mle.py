"""
ПР 13-14. Блок 1 - порівняння точкових оцінок параметра λ показникового закону.
X ~ Exp(λ = 0,04), M[X] = 25 мс; для кожного n - M = 1000 повторних вибірок.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEED = 42
LAM = 0.04
M_REP = 1000
NS = (5, 10, 20, 50, 100, 500, 1000, 5000, 10000)
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def estimates(x: np.ndarray) -> dict[str, np.ndarray]:
    """x - матриця M_REP x n; повертає оцінки λ для кожної вибірки."""
    n = x.shape[1]
    mean = x.mean(axis=1)
    return {
        "MoM = MLE: 1/x̄": 1 / mean,                         # α₁ = x̄ та ∂lnL/∂λ = n/λ - Σx = 0
        "незміщена: (n-1)/(n·x̄)": (n - 1) / (n * mean),
        "MoM за 2-м моментом: √(2/m₂)": np.sqrt(2 / (x ** 2).mean(axis=1)),
    }


def simulate(rng: np.random.Generator) -> dict[str, list[tuple[int, float, float, float]]]:
    res: dict[str, list] = {}
    for n in NS:
        x = rng.exponential(1 / LAM, size=(M_REP, n))
        for name, est in estimates(x).items():
            res.setdefault(name, []).append((n, est.mean(), est.mean() - LAM, ((est - LAM) ** 2).mean()))
    return res


def main() -> None:
    res = simulate(np.random.default_rng(SEED))
    main_key = next(iter(res))

    print("=" * 74)
    print("БЛОК 1. Оцінки λ для Exp(0,04), M = 1000 вибірок для кожного n")
    print("=" * 74)
    print("MoM: M[X] = 1/λ = x̄;  MLE: ln L = n·ln λ - λ·Σx, n/λ - Σx = 0  =>  λ̂ = 1/x̄")
    print("Теорія: M[1/x̄] = λ·n/(n-1), Bias = λ/(n-1)")
    print()
    print(f"{'n':>6} | {'M[λ̂]':>8} | {'Bias':>9} | {'λ/(n-1)':>9} | {'MSE':>10}")
    print("-" * 74)
    for n, m, b, mse in res[main_key]:
        print(f"{n:>6} | {m:>8.5f} | {b:>9.5f} | {LAM / (n - 1):>9.5f} | {mse:>10.3e}")
    print()
    print("Порівняння оцінок (n = 5 / n = 100 / n = 10000):")
    for name, rows in res.items():
        r = {n: (b, mse) for n, _, b, mse in rows}
        print(f"  {name:<30} Bias: {r[5][0]:+.5f} / {r[100][0]:+.6f} / {r[10000][0]:+.7f}"
              f"   MSE: {r[5][1]:.2e} / {r[100][1]:.2e} / {r[10000][1]:.2e}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6))
    colors = ("#2a6fdb", "#2b9348", "#e07a1f")
    for (name, rows), c in zip(res.items(), colors):
        ns = [r[0] for r in rows]
        a1.plot(ns, [r[2] for r in rows], "o-", color=c, label=name)
        a2.plot(ns, [r[3] for r in rows], "o-", color=c, label=name)
    grid = np.array(NS)
    a1.plot(grid, LAM / (grid - 1), "--", color="#d64545", lw=1.2, label="теорія λ/(n−1)")
    a1.axhline(0, color="black", lw=0.8)
    a1.set_xscale("log")
    a1.set_title("Зміщення Bias(λ̂)")
    a2.plot(grid, LAM ** 2 / grid, "--", color="#d64545", lw=1.2, label="λ²/n")
    a2.set_xscale("log")
    a2.set_yscale("log")
    a2.set_title("Середньоквадратична похибка MSE(λ̂)")
    for ax in (a1, a2):
        ax.set_xlabel("Обсяг вибірки n")
        ax.grid(True, which="both", alpha=0.3)
        ax.legend(fontsize=8)
    fig.tight_layout()
    out = GRAPHICS / "block1_bias_mse.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
