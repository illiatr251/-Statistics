"""
ПР 15-16. Блок 3 - множинна лінійна регресія та ANOVA.
Y = 10 + 0,5·X₁ + 1,2·X₂ + ε, X₁ ~ U(20, 90) - CPU (%), X₂ ~ U(5, 50) - активні запити до БД,
ε ~ N(0, 4²), n = 100.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import statsmodels.api as sm
from scipy import stats

SEED = 42
N = 100
BETA = (10.0, 0.5, 1.2)
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def generate() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(SEED)
    x1 = rng.uniform(20, 90, N)
    x2 = rng.uniform(5, 50, N)
    y = BETA[0] + BETA[1] * x1 + BETA[2] * x2 + rng.normal(0, 4, N)
    return x1, x2, y


def fit():
    x1, x2, y = generate()
    X = sm.add_constant(np.column_stack([x1, x2]))
    return sm.OLS(y, X).fit(), y


def main() -> None:
    model, y = fit()
    k = 2
    ss_reg = model.ess
    ss_res = model.ssr
    ms_reg, ms_res = ss_reg / k, ss_res / (N - k - 1)
    f_crit = stats.f.ppf(0.95, k, N - k - 1)

    print("=" * 70)
    print("БЛОК 3. Множинна регресія Ŷ = β₀ + β₁X₁ + β₂X₂ (statsmodels OLS)")
    print("=" * 70)
    print(f"{'Коеф.':<6} | {'істинний':>8} | {'оцінка':>8} | {'SE':>6} | {'t':>7} | {'p-value':>9} | {'95 % ДІ':>17}")
    print("-" * 70)
    ci = model.conf_int()
    for i, name in enumerate(("β₀", "β₁", "β₂")):
        print(f"{name:<6} | {BETA[i]:>8.2f} | {model.params[i]:>8.4f} | {model.bse[i]:>6.4f} | "
              f"{model.tvalues[i]:>7.2f} | {model.pvalues[i]:>9.2e} | ({ci[i][0]:>6.3f}; {ci[i][1]:>6.3f})")
    print()
    print(f"R² = {model.rsquared:.4f}, R²_adj = {model.rsquared_adj:.4f}, "
          f"σ̂ залишків = {np.sqrt(ms_res):.4f} (істинне 4)")
    print()
    print("ANOVA для рівняння регресії:")
    print(f"{'Джерело':<10} | {'SS':>11} | {'df':>3} | {'MS':>10} | {'F':>8}")
    print("-" * 52)
    print(f"{'Регресія':<10} | {ss_reg:>11.2f} | {k:>3} | {ms_reg:>10.2f} | {model.fvalue:>8.2f}")
    print(f"{'Залишки':<10} | {ss_res:>11.2f} | {N - k - 1:>3} | {ms_res:>10.2f} |")
    print(f"{'Разом':<10} | {ss_reg + ss_res:>11.2f} | {N - 1:>3} |")
    print(f"Fкрит(0,95; 2; 97) = {f_crit:.4f}, p-value = {model.f_pvalue:.2e} < 0,05 -> рівняння значиме")
    resid = model.resid
    sw = stats.shapiro(resid)
    print(f"Залишки: M = {resid.mean():.2e}, тест Шапіро - Вілка p = {sw.pvalue:.4f} (нормальність не відхиляємо)")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    fitted = model.fittedvalues
    a1.scatter(fitted, y, color="#2a6fdb", s=20, alpha=0.8)
    lim = (min(fitted.min(), y.min()) - 3, max(fitted.max(), y.max()) + 3)
    a1.plot(lim, lim, color="#d64545", lw=1.5, label="Y = Ŷ")
    a1.set_xlabel("Прогноз Ŷ, мс")
    a1.set_ylabel("Спостереження Y, мс")
    a1.set_title(f"Y vs Ŷ, R² = {model.rsquared:.4f}".replace(".", ","))
    a1.legend()
    a2.scatter(fitted, resid, color="#2a6fdb", s=20, alpha=0.8)
    a2.axhline(0, color="#d64545", lw=1.5)
    for s in (-2, 2):
        a2.axhline(s * np.sqrt(ms_res), color="gray", ls="--", lw=1)
    a2.set_xlabel("Прогноз Ŷ, мс")
    a2.set_ylabel("Залишок εᵢ = yᵢ − ŷᵢ, мс")
    a2.set_title("Залишки моделі (пунктир: ±2σ̂)")
    for ax in (a1, a2):
        ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block3_regression.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
