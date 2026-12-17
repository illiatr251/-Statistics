"""
ПР 15-16. Блок 4, варіант 1 - рівність середніх затримок двох дата-центрів.
Київ: n₁ = 100, x̄₁ = 24 мс, S₁ = 4; Франкфурт: n₂ = 100, x̄₂ = 42 мс, S₂ = 6; α = 0,01.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ALPHA = 0.01
KYIV = (100, 24.0, 4.0)
FRA = (100, 42.0, 6.0)
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def main() -> None:
    (n1, m1, s1), (n2, m2, s2) = KYIV, FRA
    df = n1 + n2 - 2
    sp = np.sqrt(((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / df)
    t = (m1 - m2) / (sp * np.sqrt(1 / n1 + 1 / n2))
    crit = stats.t.ppf(1 - ALPHA / 2, df)
    student = stats.ttest_ind_from_stats(m1, s1, n1, m2, s2, n2, equal_var=True)
    welch = stats.ttest_ind_from_stats(m1, s1, n1, m2, s2, n2, equal_var=False)
    f = s2 ** 2 / s1 ** 2
    p_f = 2 * stats.f.sf(f, n2 - 1, n1 - 1)
    d = (m2 - m1) / sp
    se = sp * np.sqrt(1 / n1 + 1 / n2)
    ci = (m2 - m1 - crit * se, m2 - m1 + crit * se)

    print("=" * 66)
    print("БЛОК 4. Варіант 1 - затримки дата-центрів Київ vs Франкфурт")
    print("=" * 66)
    print("H₀: μ₁ = μ₂, H₁: μ₁ ≠ μ₂, α = 0,01")
    print(f"Sp = {sp:.4f} мс, tспост = (24 - 42)/(Sp·√(2/100)) = {t:.4f}, df = {df}")
    print(f"tкрит = t(0,995; {df}) = {crit:.4f}, p-value = {student.pvalue:.2e}")
    print(f"|tспост| = {abs(t):.2f} > {crit:.2f} -> H₀ відхиляємо: середні затримки різні")
    print(f"99 % ДІ для μ₂ - μ₁: ({ci[0]:.3f}; {ci[1]:.3f}) мс")
    print(f"Cohen's d = {d:.4f} -> дуже великий ефект")
    print()
    print(f"Перевірка рівності дисперсій: F = S₂²/S₁² = {f:.4f}, p-value = {p_f:.2e} -> дисперсії різні")
    print(f"t-критерій Велча: t = {welch.statistic:.4f}, p-value = {welch.pvalue:.2e} -> висновок той самий")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    grid = np.linspace(5, 65, 400)
    for (n, m, s), c, lab in ((KYIV, "#2a6fdb", "Київ"), (FRA, "#d64545", "Франкфурт")):
        a1.plot(grid, stats.norm.pdf(grid, m, s), color=c, lw=2, label=f"{lab}: N({m:.0f}; {s:.0f}²)")
        a1.fill_between(grid, 0, stats.norm.pdf(grid, m, s), color=c, alpha=0.15)
    a1.set_xlabel("Затримка, мс")
    a1.set_ylabel("Щільність")
    a1.set_title("Розподіли затримок дата-центрів")
    a1.legend()
    tg = np.linspace(-30, 6, 600)
    a2.plot(tg, stats.t.pdf(tg, df), color="#2a6fdb", lw=2, label=f"t({df})")
    for sgn in (-1, 1):
        a2.axvline(sgn * crit, color="#d64545", ls=":", lw=1.5)
    a2.axvspan(-30, -crit, color="#d64545", alpha=0.12, label=f"Критична область, α = 0,01")
    a2.axvspan(crit, 6, color="#d64545", alpha=0.12)
    a2.axvline(t, color="black", ls="--", lw=1.8, label=f"tспост = {t:.2f}".replace(".", ","))
    a2.set_xlim(-30, 6)
    a2.set_xlabel("t")
    a2.set_title("Двовибірковий t-критерій")
    a2.legend(fontsize=8, loc="upper left")
    for ax in (a1, a2):
        ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block4_datacenters.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
