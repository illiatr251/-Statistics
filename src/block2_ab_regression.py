"""
ПР 15-16. Блок 2, варіант 1 - кеш Redis.
A (старий): n₁ = 50, x̄₁ = 45,2 мс, S₁ = 8,1; B (новий): n₂ = 50, x̄₂ = 38,6 мс, S₂ = 7,4; H₀: μ₁ = μ₂, α = 0,05.
Регресія часу відгуку Y від завантаження CPU X (%), n = 50. Дані для регресії в завданні не наведено,
тому їх згенеровано (параметри обрано самостійно): X ~ U(20, 90), Y = 15 + 0,4·X + ε, ε ~ N(0, 5²).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

SEED = 42
ALPHA = 0.05
A = (50, 45.2, 8.1)
B = (50, 38.6, 7.4)
N_REG = 50
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def t_test(a: tuple, b: tuple) -> dict:
    (n1, m1, s1), (n2, m2, s2) = a, b
    sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2)
    t = (m1 - m2) / np.sqrt(sp2 * (1 / n1 + 1 / n2))
    df = n1 + n2 - 2
    res = stats.ttest_ind_from_stats(m1, s1, n1, m2, s2, n2, equal_var=True)
    return {"sp": sp2 ** 0.5, "t": t, "df": df, "p": res.pvalue, "crit": stats.t.ppf(1 - ALPHA / 2, df),
            "d": (m1 - m2) / sp2 ** 0.5}


def regression_data() -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(SEED)
    x = rng.uniform(20, 90, N_REG)
    y = 15 + 0.4 * x + rng.normal(0, 5, N_REG)
    return x, y


def fit(x: np.ndarray, y: np.ndarray) -> dict:
    r, p = stats.pearsonr(x, y)
    b1 = r * y.std(ddof=1) / x.std(ddof=1)
    b0 = y.mean() - b1 * x.mean()
    resid = y - (b0 + b1 * x)
    r2 = 1 - (resid ** 2).sum() / ((y - y.mean()) ** 2).sum()
    rho, p_rho = stats.spearmanr(x, y)
    return {"r": r, "p": p, "b0": b0, "b1": b1, "r2": r2, "rho": rho, "p_rho": p_rho}


def main() -> None:
    t = t_test(A, B)
    x, y = regression_data()
    f = fit(x, y)

    print("=" * 66)
    print("БЛОК 2. Варіант 1 - кеш Redis: A/B тест і регресія")
    print("=" * 66)
    print("H₀: μ₁ = μ₂ (новий кеш не змінив час відгуку), H₁: μ₁ ≠ μ₂, α = 0,05")
    print(f"Sp = √(((n₁-1)S₁² + (n₂-1)S₂²)/(n₁+n₂-2)) = {t['sp']:.4f} мс")
    print(f"tспост = (45,2 - 38,6)/(Sp·√(1/50 + 1/50)) = {t['t']:.4f}, df = {t['df']}")
    print(f"tкрит = t(0,975; {t['df']}) = {t['crit']:.4f}, p-value = {t['p']:.3e}")
    print(f"|t| > tкрит, p < 0,05 -> H₀ відхиляємо: новий кеш зменшив час відгуку на "
          f"{A[1] - B[1]:.1f} мс ({(A[1] - B[1]) / A[1] * 100:.1f} %)")
    print(f"Cohen's d = (x̄₁ - x̄₂)/Sp = {t['d']:.4f} -> {'великий' if t['d'] >= 0.8 else 'середній'} ефект")
    print()
    print(f"Регресія Y (мс) від CPU X (%), n = {N_REG}:")
    print(f"  r Пірсона = {f['r']:.4f} (p = {f['p']:.2e}), ρ Спірмена = {f['rho']:.4f}")
    print(f"  β₁ = r·Sy/Sx = {f['b1']:.4f}, β₀ = ȳ - β₁x̄ = {f['b0']:.4f}")
    print(f"  ŷ = {f['b0']:.3f} + {f['b1']:.4f}·x, R² = {f['r2']:.4f} (r² = {f['r'] ** 2:.4f})")
    print(f"  Прогноз при CPU = 80 %: ŷ = {f['b0'] + f['b1'] * 80:.2f} мс")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    grid = np.linspace(15, 70, 400)
    for (n, m, s), c, lab in ((A, "#d64545", "A - старий кеш"), (B, "#2a6fdb", "B - новий кеш")):
        a1.plot(grid, stats.norm.pdf(grid, m, s), color=c, lw=2, label=f"{lab}: x̄ = {m}".replace(".", ","))
        a1.axvline(m, color=c, ls="--", lw=1)
    a1.set_xlabel("Час відгуку, мс")
    a1.set_ylabel("Щільність")
    a1.set_title(f"A/B тест: t = {t['t']:.2f}, d = {t['d']:.2f}".replace(".", ","))
    a1.legend(fontsize=8)
    xs = np.linspace(15, 95, 100)
    a2.scatter(x, y, color="#2a6fdb", s=22, alpha=0.8, label="Спостереження")
    a2.plot(xs, f["b0"] + f["b1"] * xs, color="#d64545", lw=2,
            label=f"ŷ = {f['b0']:.2f} + {f['b1']:.3f}x, R² = {f['r2']:.3f}".replace(".", ","))
    a2.set_xlabel("Завантаження CPU X, %")
    a2.set_ylabel("Час відгуку Y, мс")
    a2.set_title(f"Парна регресія, r = {f['r']:.3f}".replace(".", ","))
    a2.legend(fontsize=8)
    for ax in (a1, a2):
        ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block2_ab_regression.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
