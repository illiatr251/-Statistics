"""
ПР 9-10. Блок 3 - перцентильний аналіз затримок (Latency Tail Analysis).
90 % запитів: N(20, 4²) мс; 10 % (складні запити / GC): Exp(0,01), M = 100 мс.
"""
from math import erf, exp, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEED = 42
N = 100_000
P_SLOW = 0.10
MU, SIGMA = 20.0, 4.0
LAM = 0.01
PCTS = (50, 90, 95, 99)
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"

M_T = (1 - P_SLOW) * MU + P_SLOW / LAM
E_X2 = (1 - P_SLOW) * (SIGMA ** 2 + MU ** 2) + P_SLOW * 2 / LAM ** 2
S_T = sqrt(E_X2 - M_T ** 2)


def mix_cdf(x: float) -> float:
    norm = 0.5 * (1 + erf((x - MU) / (SIGMA * sqrt(2))))
    expo = 1 - exp(-LAM * x) if x > 0 else 0.0
    return (1 - P_SLOW) * norm + P_SLOW * expo


def mix_quantile(q: float) -> float:
    lo, hi = -50.0, 2000.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mix_cdf(mid) < q else (lo, mid)
    return (lo + hi) / 2


def main() -> None:
    rng = np.random.default_rng(SEED)
    slow = rng.random(N) < P_SLOW
    x = np.where(slow, rng.exponential(1 / LAM, N), rng.normal(MU, SIGMA, N))
    perc = np.percentile(x, PCTS)
    theo = [mix_quantile(p / 100) for p in PCTS]

    print("=" * 60)
    print("БЛОК 3. Latency Tail: 0,9·N(20, 4²) + 0,1·Exp(0,01)")
    print("=" * 60)
    print(f"N = {N}, частка повільних запитів = {slow.mean():.4f}")
    print(f"M[X]: теорія = {M_T:.2f} мс, вибірка = {x.mean():.2f} мс")
    print(f"σ[X]: теорія = {S_T:.2f} мс, вибірка = {x.std(ddof=1):.2f} мс")
    print()
    print(f"{'Перцентиль':>10} | {'Вибірка, мс':>11} | {'Теорія, мс':>10} | {'Δ':>6}")
    print("-" * 60)
    for p, e, t in zip(PCTS, perc, theo):
        print(f"{'p' + str(p):>10} | {e:>11.2f} | {t:>10.2f} | {abs(e - t):>6.2f}")
    print()
    print(f"Середнє ({x.mean():.1f} мс) більше за медіану p50 ({perc[0]:.1f} мс): "
          f"важкий хвіст тягне середнє вгору;")
    print(f"p99 у {perc[3] / perc[0]:.1f} раза більший за p50, тому SLA задають за перцентилями.")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    colors = ("#2b9348", "#f2b134", "#e07a1f", "#d64545")
    a1.hist(x, bins=200, range=(0, 500), density=True, color="#2a6fdb", alpha=0.6, label="Гістограма")
    a2.plot(np.sort(x), np.arange(1, N + 1) / N, color="#2a6fdb", lw=2, label="ECDF F*(x)")
    for p, v, c in zip(PCTS, perc, colors):
        for ax in (a1, a2):
            ax.axvline(v, ls="--", color=c, lw=1.4, label=f"p{p} = {v:.1f} мс")
    a1.set_xlim(0, 500)
    a1.set_xlabel("Затримка, мс")
    a1.set_ylabel("Щільність")
    a1.set_title("Щільність затримки (суміш)")
    a1.set_yscale("log")
    a1.set_ylim(1e-5, 0.2)
    a2.set_xlim(0, 500)
    a2.set_xlabel("Затримка, мс")
    a2.set_ylabel("F(x)")
    a2.set_title("Функція розподілу затримки")
    for ax in (a1, a2):
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8, loc="center right")
    fig.tight_layout()
    out = GRAPHICS / "block3_latency_tail.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
