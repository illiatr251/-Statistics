"""
ПР 15-16. Блок 1 - перевірка нормальності затримки API за критерієм Пірсона χ².
n = 200, k = 8 інтервалів, x̄ = 112,5 мс, S = 21,4 мс, α = 0,05.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ALPHA = 0.05
EDGES = np.array([60, 75, 90, 105, 120, 135, 150, 165, 180], dtype=float)
OBS = np.array([8, 22, 44, 52, 40, 20, 10, 4])
MEAN, SD = 112.5, 21.4
N = OBS.sum()
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def expected(edges: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """p_i = Φ((a_i+1 - x̄)/S) - Φ((a_i - x̄)/S); крайні інтервали розширено до ±∞, щоб Σp_i = 1."""
    e = edges.copy()
    e[0], e[-1] = -np.inf, np.inf
    p = np.diff(stats.norm.cdf(e, MEAN, SD))
    return p, N * p


def chi2_test(obs: np.ndarray, exp: np.ndarray, m: int = 2) -> tuple[float, int, float, float]:
    chi2 = ((obs - exp) ** 2 / exp).sum()
    df = len(obs) - 1 - m
    return chi2, df, stats.chi2.ppf(1 - ALPHA, df), stats.chi2.sf(chi2, df)


def main() -> None:
    p, exp = expected(EDGES)
    chi2, df, crit, pv = chi2_test(OBS, exp)
    p_raw = np.diff(stats.norm.cdf(EDGES, MEAN, SD))

    print("=" * 70)
    print("БЛОК 1. Критерій Пірсона χ²: H₀ - затримка API ~ N(112,5; 21,4²)")
    print("=" * 70)
    print(f"{'Інтервал':>12} | {'Oᵢ':>3} | {'pᵢ':>7} | {'Eᵢ = n·pᵢ':>9} | {'(Oᵢ-Eᵢ)²/Eᵢ':>11}")
    print("-" * 70)
    for i in range(len(OBS)):
        print(f"[{EDGES[i]:>4.0f}; {EDGES[i + 1]:>4.0f}) | {OBS[i]:>3} | {p[i]:>7.4f} | {exp[i]:>9.3f} | "
              f"{(OBS[i] - exp[i]) ** 2 / exp[i]:>11.4f}")
    print(f"{'Σ':>12} | {N:>3} | {p.sum():>7.4f} | {exp.sum():>9.3f} | {chi2:>11.4f}")
    print(f"(без розширення крайніх інтервалів Σpᵢ = {p_raw.sum():.4f})")
    print()
    print(f"χ²спост = {chi2:.4f}, df = k - 1 - m = 8 - 1 - 2 = {df}")
    print(f"χ²крит = chi2.ppf(0,95; {df}) = {crit:.4f}, p-value = {pv:.4f}")
    verdict = "H₀ відхиляємо" if pv < ALPHA else "немає підстав відхиляти H₀"
    print(f"{'χ²спост > χ²крит' if chi2 > crit else 'χ²спост < χ²крит'}, p-value "
          f"{'<' if pv < ALPHA else '≥'} 0,05 -> {verdict}")
    print()
    obs_m = np.append(OBS[:-2], OBS[-2:].sum())
    exp_m = np.append(exp[:-2], exp[-2:].sum())
    c2, d2, k2, p2 = chi2_test(obs_m, exp_m)
    print(f"Перевірка: E₈ = {exp[-1]:.2f} < 5, після об'єднання двох останніх інтервалів (k = 7):")
    print(f"  χ²спост = {c2:.4f}, df = {d2}, χ²крит = {k2:.4f}, p-value = {p2:.4f} -> "
          f"{'H₀ відхиляємо' if p2 < ALPHA else 'немає підстав відхиляти H₀'}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    mids = (EDGES[:-1] + EDGES[1:]) / 2
    a1.bar(mids, OBS, width=13, color="#2a6fdb", alpha=0.6, label="Спостережувані Oᵢ")
    a1.plot(mids, exp, "o-", color="#d64545", lw=2, label="Очікувані Eᵢ")
    a1.set_xticks(EDGES)
    a1.set_xlabel("Затримка, мс")
    a1.set_ylabel("Частота")
    a1.set_title("Спостережувані та очікувані частоти")
    a1.legend()
    grid = np.linspace(0, 20, 400)
    a2.plot(grid, stats.chi2.pdf(grid, df), color="#2a6fdb", lw=2, label=f"χ²({df})")
    a2.fill_between(grid, 0, stats.chi2.pdf(grid, df), where=grid >= crit, color="#d64545", alpha=0.3,
                    label=f"Критична область, α = 0,05")
    a2.axvline(chi2, color="black", ls="--", lw=1.5, label=f"χ²спост = {chi2:.2f}".replace(".", ","))
    a2.axvline(crit, color="#d64545", ls=":", lw=1.5, label=f"χ²крит = {crit:.2f}".replace(".", ","))
    a2.set_xlabel("χ²")
    a2.set_ylabel("Щільність")
    a2.set_title(f"Розподіл χ² з df = {df}")
    a2.legend(fontsize=8)
    for ax in (a1, a2):
        ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block1_chi2.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
