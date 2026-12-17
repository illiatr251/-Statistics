"""
ПР 9-10. Блок 4, варіант 1 - затримка 5G, N(5; 1,5²) мс з викидами.
SLA порушується, якщо затримка перевищує 10 мс: оцінити P(X > 10).
Викиди (параметри обрано самостійно): з імовірністю 0,02 пакет потрапляє
у перевантажену соту, затримка ~ N(15; 3²) мс.
"""
from math import erf, sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEED = 42
N = 100_000
MU, SIGMA = 5.0, 1.5
P_OUT, MU_OUT, SIGMA_OUT = 0.02, 15.0, 3.0
SLA = 10.0
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def norm_tail(x: float, mu: float, sigma: float) -> float:
    """P(X > x) для N(mu, sigma²) через функцію Лапласа."""
    return 0.5 * (1 - erf((x - mu) / (sigma * sqrt(2))))


P_BASE = norm_tail(SLA, MU, SIGMA)
P_MIX = (1 - P_OUT) * P_BASE + P_OUT * norm_tail(SLA, MU_OUT, SIGMA_OUT)


def main() -> None:
    rng = np.random.default_rng(SEED)
    base = rng.normal(MU, SIGMA, N)
    outlier = rng.random(N) < P_OUT
    mixed = np.where(outlier, rng.normal(MU_OUT, SIGMA_OUT, N), base)
    w_base = np.mean(base > SLA)
    w_mix = np.mean(mixed > SLA)

    print("=" * 64)
    print("БЛОК 4. Варіант 1 - затримка 5G, SLA: X <= 10 мс")
    print("=" * 64)
    z = (SLA - MU) / SIGMA
    print(f"Без викидів: X ~ N(5; 1,5²), z = (10 - 5)/1,5 = {z:.4f}")
    print(f"  P(X > 10) = 0,5 - Φ({z:.4f}) = {P_BASE:.6f}")
    print(f"  Симуляція N = {N}: порушень {int((base > SLA).sum())}, W = {w_base:.6f}")
    print(f"  M = {base.mean():.4f} мс, σ = {base.std(ddof=1):.4f} мс, p99 = {np.percentile(base, 99):.3f} мс")
    print()
    print(f"З викидами: 0,98·N(5; 1,5²) + 0,02·N(15; 3²)")
    print(f"  P(X > 10) = 0,98·{P_BASE:.6f} + 0,02·{norm_tail(SLA, MU_OUT, SIGMA_OUT):.4f} = {P_MIX:.6f}")
    print(f"  Симуляція N = {N}: порушень {int((mixed > SLA).sum())}, W = {w_mix:.6f}")
    print(f"  M = {mixed.mean():.4f} мс, σ = {mixed.std(ddof=1):.4f} мс, p99 = {np.percentile(mixed, 99):.3f} мс")
    print()
    print(f"2 % викидів збільшують імовірність порушення SLA у {P_MIX / P_BASE:.0f} разів.")

    GRAPHICS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 4.6))
    ax.hist(base, bins=150, range=(0, 25), density=True, color="#2a6fdb", alpha=0.5, label="N(5; 1,5²)")
    ax.hist(mixed, bins=150, range=(0, 25), density=True, histtype="step", color="#d64545", lw=1.6,
            label="З викидами 2 %")
    ax.axvline(SLA, color="black", ls="--", lw=1.5, label="SLA = 10 мс")
    ax.set_yscale("log")
    ax.set_ylim(1e-5, 0.5)
    ax.set_xlabel("Затримка, мс")
    ax.set_ylabel("Щільність (лог. шкала)")
    ax.set_title(f"Затримка 5G: P(X > 10) = {P_BASE:.5f} без викидів, {P_MIX:.4f} з викидами")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = GRAPHICS / "block4_5g_latency.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
