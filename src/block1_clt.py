"""
ПР 9-10. Блок 1 - програмна перевірка центральної граничної теореми.
S_k = X_1 + ... + X_k, X_i ~ U(0, 1); Z_k = (S_k - 0,5k) / sqrt(k/12) -> N(0, 1).
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEED = 42
N = 100_000
KS = (1, 2, 5, 12, 30)
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def standardized_sums(rng: np.random.Generator, k: int) -> np.ndarray:
    s = rng.uniform(0.0, 1.0, size=(N, k)).sum(axis=1)
    return (s - 0.5 * k) / np.sqrt(k / 12)


def moments(z: np.ndarray) -> tuple[float, float, float, float]:
    """Вибіркові M, D, коефіцієнт асиметрії та ексцес (ексцес нормального закону = 0)."""
    m = z.mean()
    d = z.var()
    c = z - m
    skew = (c ** 3).mean() / d ** 1.5
    kurt = (c ** 4).mean() / d ** 2 - 3
    return m, d, skew, kurt


def phi(z: np.ndarray) -> np.ndarray:
    return np.exp(-z ** 2 / 2) / np.sqrt(2 * np.pi)


def main() -> None:
    rng = np.random.default_rng(SEED)
    samples = {k: standardized_sums(rng, k) for k in KS}

    print("=" * 62)
    print("БЛОК 1. Перевірка ЦГТ: суми k незалежних U(0, 1)")
    print("=" * 62)
    print(f"N = {N}; теорія для Z_k: M = 0, D = 1, Skew = 0, Kurt = 0")
    print(f"(для одного U(0,1): Skew = 0, Kurt = -1,2; ексцес суми = -1,2/k)")
    print()
    print(f"{'k':>3} | {'M[Z]':>8} | {'D[Z]':>7} | {'Skew':>8} | {'Kurt':>8} | {'-1,2/k':>7}")
    print("-" * 62)
    for k, z in samples.items():
        m, d, s, ku = moments(z)
        print(f"{k:>3} | {m:>8.4f} | {d:>7.4f} | {s:>8.4f} | {ku:>8.4f} | {-1.2 / k:>7.4f}")
    print()
    z30 = samples[30]
    print(f"Перевірка для k = 30: P(|Z| <= 1) = {np.mean(np.abs(z30) <= 1):.4f} (теорія 0,6827), "
          f"P(|Z| <= 3) = {np.mean(np.abs(z30) <= 3):.4f} (теорія 0,9973)")

    GRAPHICS.mkdir(exist_ok=True)
    fig, axes = plt.subplots(1, len(KS), figsize=(16, 3.8), sharey=True)
    grid = np.linspace(-4, 4, 400)
    for ax, (k, z) in zip(axes, samples.items()):
        ax.hist(z, bins=80, range=(-4, 4), density=True, color="#2a6fdb", alpha=0.6, label="Гістограма Z_k")
        ax.plot(grid, phi(grid), color="#d64545", lw=2, label="φ(z)")
        ax.set_title(f"k = {k}")
        ax.set_xlabel("z")
        ax.grid(True, alpha=0.3)
    axes[0].set_ylabel("Щільність")
    axes[0].legend(loc="upper left", fontsize=8)
    fig.suptitle("ЦГТ: нормовані гістограми Z_k та щільність N(0, 1)")
    fig.tight_layout()
    out = GRAPHICS / "block1_clt.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
