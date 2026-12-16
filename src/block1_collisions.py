"""
ПР 3-4. Блок 1 - колізії у просторі ідентифікаторів (парадокс днів народження).
N = 365 можливих значень, k елементів, M = 10 000 експериментів для кожного k.
"""
import math
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 42
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"
N = 365
K_VALUES = [5, 10, 15, 20, 23, 30, 40, 50, 60, 70, 80]
M = 10_000


def p_collision_exact(k: int, n: int = N) -> float:
    """P(колізія) = 1 - A(n,k) / n^k = 1 - prod(1 - i/n), i = 0..k-1."""
    return 1 - math.perm(n, k) / n ** k


def p_collision_approx(k: int, n: int = N) -> float:
    """Наближення: P ≈ 1 - exp(-k^2 / (2n))."""
    return 1 - math.exp(-k * k / (2 * n))


def has_collision(k: int, rng: random.Random) -> bool:
    """Генерує k випадкових ключів і перевіряє, чи є серед них однакові."""
    keys = [rng.randrange(N) for _ in range(k)]
    return len(set(keys)) < k


def main() -> None:
    rng = random.Random(SEED)
    print("=" * 66)
    print(f"БЛОК 1. Колізії: N = {N}, M = {M} експериментів для кожного k")
    print("=" * 66)
    print(f"{'k':>3} | {'W(колізія)':>10} | {'P точне':>9} | {'P ≈ 1-e^..':>10} | {'Δ=|W-P|':>9}")
    print("-" * 66)
    ws = []
    for k in K_VALUES:
        w = sum(has_collision(k, rng) for _ in range(M)) / M
        ws.append(w)
        p = p_collision_exact(k)
        print(f"{k:>3} | {w:>10.4f} | {p:>9.6f} | {p_collision_approx(k):>10.6f} | {abs(w - p):>9.6f}")
    k50 = next(k for k in range(1, N) if p_collision_exact(k) > 0.5)
    print()
    print(f"Найменше k, при якому P(колізія) > 0,5: k = {k50} "
          f"(P = {p_collision_exact(k50):.6f})")

    GRAPHICS.mkdir(exist_ok=True)
    ks = list(range(1, 91))
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(ks, [p_collision_exact(k) for k in ks], color="#d64545", label="P = 1 − A(N,k)/Nᵏ")
    ax.plot(ks, [p_collision_approx(k) for k in ks], color="#2f9e44", ls=":", label="1 − e^(−k²/2N)")
    ax.plot(K_VALUES, ws, "o", color="#2a6fdb", label="Статистична частота W")
    ax.axhline(0.5, color="gray", lw=0.8, ls="--")
    ax.axvline(k50, color="gray", lw=0.8, ls="--")
    ax.set_title(f"Ймовірність хоча б однієї колізії, N = {N}")
    ax.set_xlabel("Кількість елементів k")
    ax.set_ylabel("P(колізія)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = GRAPHICS / "block1_collisions.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
