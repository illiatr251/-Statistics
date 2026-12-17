"""
ПР 9-10. Блок 2, варіант 1 - затримка відгуку API, X ~ U(10, 50) мс.
Теорія: f(x) = 0,025, M = 30 мс, D = 133,33, σ = 11,547, P(20 <= X <= 40) = 0,5.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEED = 42
N = 100_000
A, B = 10.0, 50.0
LO, HI = 20.0, 40.0
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"

F_X = 1 / (B - A)
M_T = (A + B) / 2
D_T = (B - A) ** 2 / 12
S_T = D_T ** 0.5
P_T = (HI - LO) / (B - A)


def cdf(x: np.ndarray) -> np.ndarray:
    return np.clip((x - A) / (B - A), 0.0, 1.0)


def main() -> None:
    rng = np.random.default_rng(SEED)
    x = rng.uniform(A, B, size=N)
    m, d = x.mean(), x.var(ddof=1)
    s = d ** 0.5
    p = np.mean((x >= LO) & (x <= HI))
    xs = np.sort(x)
    ecdf = np.arange(1, N + 1) / N
    ks = np.max(np.abs(ecdf - cdf(xs)))

    print("=" * 60)
    print("БЛОК 2. Варіант 1 - затримка відгуку API, X ~ U(10, 50) мс")
    print("=" * 60)
    print(f"f(x) = 1/(50-10) = {F_X:.3f} на [10; 50], F(x) = (x-10)/40")
    print(f"N = {N}, min = {x.min():.3f} мс, max = {x.max():.3f} мс")
    print()
    print(f"{'Характеристика':<16} | {'Теорія':>9} | {'Вибірка':>9} | {'Δ':>7}")
    print("-" * 60)
    for name, t, e in (("M[X], мс", M_T, m), ("D[X], мс²", D_T, d),
                       ("σ[X], мс", S_T, s), ("P(20≤X≤40)", P_T, p)):
        print(f"{name:<16} | {t:>9.4f} | {e:>9.4f} | {abs(e - t):>7.4f}")
    print()
    print(f"max|F*(x) - F(x)| = {ks:.4f} (ECDF майже збігається з теоретичною F)")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4))
    a1.hist(x, bins=40, range=(A, B), density=True, color="#2a6fdb", alpha=0.6, label="Гістограма")
    a1.hlines(F_X, A, B, color="#d64545", lw=2, label="f(x) = 0,025")
    a1.axvspan(LO, HI, color="#f2b134", alpha=0.15, label="[20; 40]")
    a1.set_xlim(5, 55)
    a1.set_ylim(0, 0.035)
    a1.set_xlabel("Затримка, мс")
    a1.set_ylabel("Щільність")
    a1.set_title("Щільність U(10, 50)")
    a1.legend(loc="lower center", fontsize=8)
    a1.grid(True, alpha=0.3)
    grid = np.linspace(0, 60, 300)
    step = xs[:: N // 2000]
    a2.step(step, ecdf[:: N // 2000], where="post", color="#2a6fdb", lw=2, label="ECDF F*(x)")
    a2.plot(grid, cdf(grid), "--", color="#d64545", lw=1.5, label="F(x)")
    a2.set_xlabel("Затримка, мс")
    a2.set_ylabel("F(x)")
    a2.set_title("Емпірична та теоретична функції розподілу")
    a2.legend()
    a2.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block2_uniform.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
