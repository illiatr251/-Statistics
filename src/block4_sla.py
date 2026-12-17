"""
ПР 13-14. Блок 4, варіант 1 - SLA затримки: n = 60, x̄ = 95 мс, S = 12 мс.
95 % ДІ для середньої затримки; чи можна з надійністю 0,95 стверджувати, що затримка <= 100 мс?
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

SEED = 42
N, MEAN, SD = 60, 95.0, 12.0
GAMMA = 0.95
SLA = 100.0
N_SIM = 10_000
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def main() -> None:
    se = SD / np.sqrt(N)
    t2 = stats.t.ppf((1 + GAMMA) / 2, N - 1)
    t1 = stats.t.ppf(GAMMA, N - 1)
    lo, hi = MEAN - t2 * se, MEAN + t2 * se
    upper = MEAN + t1 * se
    p_req = stats.norm.sf(SLA, MEAN, SD)

    print("=" * 66)
    print("БЛОК 4. Варіант 1 - SLA затримки, n = 60, x̄ = 95 мс, S = 12 мс")
    print("=" * 66)
    print(f"S/√n = 12/√60 = {se:.4f} мс, t(0,975; 59) = {t2:.4f}")
    print(f"95 % ДІ для μ: 95 ± {t2:.4f}·{se:.4f} = ({lo:.3f}; {hi:.3f}) мс")
    print(f"Одностороння верхня межа: x̄ + t(0,95; 59)·S/√n = 95 + {t1:.4f}·{se:.4f} = {upper:.3f} мс")
    print(f"Верхня межа {hi:.2f} < SLA = 100 мс -> з надійністю 0,95 середня затримка відповідає SLA")
    print()
    print(f"Але окремі запити: P(X > 100) = P(Z > {(SLA - MEAN) / SD:.4f}) = {p_req:.4f} "
          f"(≈ {p_req * 100:.0f} % запитів повільніші за 100 мс)")
    print(f"95-й перцентиль затримки ≈ x̄ + 1,645·S = {MEAN + 1.645 * SD:.2f} мс")

    rng = np.random.default_rng(SEED)
    xs = rng.normal(MEAN, SD, size=(N_SIM, N))
    m, s = xs.mean(axis=1), xs.std(axis=1, ddof=1)
    h = stats.t.ppf((1 + GAMMA) / 2, N - 1) * s / np.sqrt(N)
    print()
    print(f"Симуляція {N_SIM} вибірок n = 60 з N(95; 12²):")
    print(f"  ДІ накриває μ = 95: {np.mean((m - h <= MEAN) & (MEAN <= m + h)):.4f}")
    print(f"  верхня межа ДІ < 100 мс: {np.mean(m + h < SLA):.4f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    grid = np.linspace(88, 104, 400)
    a1.plot(grid, stats.t.pdf((grid - MEAN) / se, N - 1) / se, color="#2a6fdb", lw=2,
            label="Розподіл оцінки x̄")
    a1.fill_between(grid, 0, stats.t.pdf((grid - MEAN) / se, N - 1) / se,
                    where=(grid >= lo) & (grid <= hi), color="#2a6fdb", alpha=0.25, label=f"95 % ДІ ({lo:.1f}; {hi:.1f})".replace(".", ","))
    a1.axvline(SLA, color="#d64545", ls="--", lw=1.6, label="SLA = 100 мс")
    a1.set_title("Довірчий інтервал для середньої затримки")
    a1.set_xlabel("Середня затримка, мс")
    a1.legend(fontsize=8)
    grid2 = np.linspace(50, 140, 400)
    pdf = stats.norm.pdf(grid2, MEAN, SD)
    a2.plot(grid2, pdf, color="#2a6fdb", lw=2, label="N(95; 12²) - окремі запити")
    a2.fill_between(grid2, 0, pdf, where=grid2 > SLA, color="#d64545", alpha=0.3,
                    label=f"X > 100: {p_req:.3f}".replace(".", ","))
    a2.axvline(SLA, color="#d64545", ls="--", lw=1.6)
    a2.set_title("Затримка окремого запиту")
    a2.set_xlabel("Затримка, мс")
    a2.legend(fontsize=8)
    for ax in (a1, a2):
        ax.set_ylabel("Щільність")
        ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block4_sla.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
