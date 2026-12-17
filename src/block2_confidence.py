"""
ПР 13-14. Блок 2, варіант 1 - час відповіді мікросервісу: n = 50, x̄ = 142,5 мс, S = 18,2 мс.
Довірчі інтервали для μ (σ невідоме, t-розподіл) та для σ², σ (χ²-розподіл), γ = 0,95 і 0,99.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

SEED = 42
N, MEAN, SD = 50, 142.5, 18.2
GAMMAS = (0.95, 0.99)
N_COVER = 10_000
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def ci_mean(m: float, s: float, n: int, gamma: float) -> tuple[float, float]:
    return stats.t.interval(gamma, n - 1, loc=m, scale=s / np.sqrt(n))


def ci_var(s: float, n: int, gamma: float) -> tuple[float, float]:
    a = 1 - gamma
    return ((n - 1) * s ** 2 / stats.chi2.ppf(1 - a / 2, n - 1),
            (n - 1) * s ** 2 / stats.chi2.ppf(a / 2, n - 1))


def synthetic_sample(rng: np.random.Generator) -> np.ndarray:
    """Вибірка з N(x̄, S²), приведена до точних x̄ та S варіанта."""
    z = rng.standard_normal(N)
    return MEAN + SD * (z - z.mean()) / z.std(ddof=1)


def main() -> None:
    rng = np.random.default_rng(SEED)
    x = synthetic_sample(rng)
    m, s2 = x.mean(), x.var(ddof=1)
    s = s2 ** 0.5

    print("=" * 72)
    print("БЛОК 2. Варіант 1 - час відповіді мікросервісу, n = 50")
    print("=" * 72)
    print(f"Синтетична вибірка N(142,5; 18,2²), n = {N}, min = {x.min():.2f}, max = {x.max():.2f} мс")
    print(f"Точкові оцінки: x̄ = {m:.3f} мс, S² = {s2:.3f} мс², S = {s:.3f} мс")
    print()
    rows = []
    for g in GAMMAS:
        lo, hi = ci_mean(m, s, N, g)
        vlo, vhi = ci_var(s, N, g)
        rows.append((g, lo, hi, vlo, vhi))
    print(f"{'γ':>4} | {'t':>6} | {'ДІ для μ, мс':>17} | {'ширина':>6} | "
          f"{'ДІ для σ²':>17} | {'ДІ для σ':>13}")
    print("-" * 80)
    for g, lo, hi, vlo, vhi in rows:
        t = stats.t.ppf((1 + g) / 2, N - 1)
        print(f"{g:>4.2f} | {t:>6.4f} | ({lo:>7.2f}; {hi:>7.2f}) | {hi - lo:>6.2f} | "
              f"({vlo:>6.1f}; {vhi:>7.1f}) | ({vlo ** 0.5:>5.2f}; {vhi ** 0.5:>5.2f})")
    print()
    a = 0.05
    print(f"χ²(0,025; 49) = {stats.chi2.ppf(a / 2, N - 1):.3f}, χ²(0,975; 49) = "
          f"{stats.chi2.ppf(1 - a / 2, N - 1):.3f}")
    w95 = rows[0][2] - rows[0][1]
    w99 = rows[1][2] - rows[1][1]
    print(f"При збільшенні γ з 0,95 до 0,99 ширина ДІ для μ зростає у {w99 / w95:.3f} раза")

    # перевірка надійності: частка інтервалів, що накривають істинне μ
    xs = rng.normal(MEAN, SD, size=(N_COVER, N))
    ms, ss = xs.mean(axis=1), xs.std(axis=1, ddof=1)
    print()
    print(f"Перевірка надійності на {N_COVER} вибірках n = 50 з N(142,5; 18,2²):")
    print("частка ДІ, що накривають істинні μ та σ²")
    for g in GAMMAS:
        lo, hi = ci_mean(ms, ss, N, g)
        vlo, vhi = ci_var(ss, N, g)
        cov_m = np.mean((lo <= MEAN) & (MEAN <= hi))
        cov_v = np.mean((vlo <= SD ** 2) & (SD ** 2 <= vhi))
        print(f"  γ = {g:.2f}: для μ - {cov_m:.4f}, для σ² - {cov_v:.4f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    for i, (g, c) in enumerate(zip(GAMMAS, ("#2a6fdb", "#d64545"))):
        lo, hi = ci_mean(m, s, N, g)
        a1.errorbar(m, i, xerr=[[m - lo], [hi - m]], fmt="o", color=c, capsize=8, lw=2,
                    label=f"γ = {g}: ({lo:.1f}; {hi:.1f})".replace(".", ","))
        vlo, vhi = ci_var(s, N, g)
        a2.errorbar(s, i, xerr=[[s - vlo ** 0.5], [vhi ** 0.5 - s]], fmt="o", color=c, capsize=8, lw=2,
                    label=f"γ = {g}: ({vlo ** 0.5:.1f}; {vhi ** 0.5:.1f})".replace(".", ","))
    a1.axvline(MEAN, color="black", ls="--", lw=1, label="x̄ = 142,5")
    a2.axvline(SD, color="black", ls="--", lw=1, label="S = 18,2")
    a1.set_title("Довірчі інтервали для μ (t-розподіл)")
    a1.set_xlabel("Час відповіді, мс")
    a2.set_title("Довірчі інтервали для σ (χ²-розподіл)")
    a2.set_xlabel("σ, мс")
    for ax in (a1, a2):
        ax.set_yticks([0, 1], ["γ = 0,95", "γ = 0,99"])
        ax.set_ylim(-0.8, 1.8)
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    out = GRAPHICS / "block2_intervals.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
