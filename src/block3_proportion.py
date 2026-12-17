"""
ПР 13-14. Блок 3 - довірчий інтервал для частки помилкових запитів (схема Бернуллі).
n = 500 випробувань, m = 35 помилок, p̂ = 0,07, γ = 0,95.
"""
from math import ceil
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats
from statsmodels.stats.proportion import proportion_confint

N, M = 500, 35
GAMMA = 0.95
EPS = 0.01
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def wald(m: int, n: int, z: float) -> tuple[float, float]:
    p = m / n
    d = z * np.sqrt(p * (1 - p) / n)
    return p - d, p + d


def main() -> None:
    p = M / N
    z = stats.norm.ppf((1 + GAMMA) / 2)
    w_lo, w_hi = wald(M, N, z)
    wl_lo, wl_hi = proportion_confint(M, N, alpha=1 - GAMMA, method="wilson")
    cp_lo, cp_hi = proportion_confint(M, N, alpha=1 - GAMMA, method="beta")
    n_min = z ** 2 * p * (1 - p) / EPS ** 2

    print("=" * 64)
    print("БЛОК 3. Довірчий інтервал для частки помилок, n = 500, m = 35")
    print("=" * 64)
    print(f"p̂ = 35/500 = {p:.3f}, z(0,975) = {z:.4f}")
    print()
    print(f"{'Метод':<22} | {'ДІ для p':>18} | {'ширина':>7}")
    print("-" * 64)
    for name, lo, hi in (("Волда", w_lo, w_hi), ("Вілсона", wl_lo, wl_hi),
                         ("Клоппера-Пірсона", cp_lo, cp_hi)):
        print(f"{name:<22} | ({lo:.5f}; {hi:.5f}) | {hi - lo:>7.5f}")
    print()
    print(f"Мінімальний n для ε ≤ 0,01: n ≥ z²·p̂(1-p̂)/ε² = {z ** 2:.4f}·{p * (1 - p):.4f}/0,0001 "
          f"= {n_min:.1f} -> n = {ceil(n_min)}")
    for n in (50, 500, 2500, 5000):
        print(f"  n = {n:>4}: Δ = 2z·√(p̂(1-p̂)/n) = {2 * z * np.sqrt(p * (1 - p) / n):.4f}")

    GRAPHICS.mkdir(exist_ok=True)
    ns = np.arange(50, 5001)
    width = 2 * z * np.sqrt(p * (1 - p) / ns)
    wil = np.array([np.subtract(*proportion_confint(p * n, n, alpha=1 - GAMMA, method="wilson")[::-1])
                    for n in ns])
    fig, ax = plt.subplots(figsize=(10, 4.6))
    ax.plot(ns, width, color="#2a6fdb", lw=2, label="Волда: Δ = 2z·√(p̂(1−p̂)/n)")
    ax.plot(ns, wil, "--", color="#e07a1f", lw=1.5, label="Вілсона")
    ax.axhline(2 * EPS, color="#d64545", ls=":", lw=1.5, label="Δ = 2ε = 0,02")
    ax.axvline(ceil(n_min), color="#d64545", ls=":", lw=1.5)
    ax.annotate(f"n = {ceil(n_min)}", (ceil(n_min), 0.02), xytext=(ceil(n_min) + 200, 0.06),
                arrowprops={"arrowstyle": "->"})
    ax.plot(N, w_hi - w_lo, "o", color="black", label=f"n = 500: Δ = {w_hi - w_lo:.4f}".replace(".", ","))
    ax.set_xlabel("Обсяг вибірки n")
    ax.set_ylabel("Ширина ДІ Δ")
    ax.set_title("Залежність ширини 95 % ДІ для p від n (p̂ = 0,07)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = GRAPHICS / "block3_width.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
