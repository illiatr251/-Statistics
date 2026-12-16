"""
ПР 3-4. Блок 3 - геометрична ймовірність складної області
D = {(x, y) ∈ [0,1]^2 : y <= x^2 та y >= 1 - x}.
"""
import math
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 42
N_VALUES = [100, 1_000, 10_000, 100_000, 1_000_000]
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"

X0 = (math.sqrt(5) - 1) / 2            # точка перетину x^2 = 1 - x


def exact_area() -> float:
    """S(D) = ∫_{x0}^{1} (x^2 + x - 1) dx = [x^3/3 + x^2/2 - x]_{x0}^{1}."""
    F = lambda x: x ** 3 / 3 + x ** 2 / 2 - x
    return F(1) - F(X0)


def in_region(x: float, y: float) -> bool:
    return y <= x * x and y >= 1 - x


def simulate(n: int, rng: random.Random) -> int:
    return sum(in_region(rng.random(), rng.random()) for _ in range(n))


def main() -> None:
    rng = random.Random(SEED)
    s = exact_area()
    print("=" * 62)
    print("БЛОК 3. Геометрична ймовірність області D")
    print("D: y ≤ x²  та  y ≥ 1 − x,  (x, y) ∈ [0, 1]²")
    print("=" * 62)
    print(f"x₀ = (√5 − 1)/2 = {X0:.6f},   S(D) = {s:.6f}")
    print()
    print(f"{'N':>9} | {'M':>7} | {'W(D)=M/N':>9} | {'S(D)':>8} | {'Δ':>8}")
    print("-" * 62)
    ws = []
    for n in N_VALUES:
        m = simulate(n, rng)
        w = m / n
        ws.append(w)
        print(f"{n:>9} | {m:>7} | {w:>9.6f} | {s:>8.6f} | {abs(w - s):>8.6f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.semilogx(N_VALUES, ws, "o-", color="#2a6fdb", label="W(D) = M/N")
    ax1.axhline(s, color="#d64545", ls="--", label=f"S(D) = {s:.6f}")
    ax1.set_title("Збіжність оцінки W(D) до S(D)")
    ax1.set_xlabel("Кількість точок N (лог. шкала)")
    ax1.set_ylabel("Ймовірність W(D)")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend()

    pts = [(rng.random(), rng.random()) for _ in range(3000)]
    inside = [p for p in pts if in_region(*p)]
    outside = [p for p in pts if not in_region(*p)]
    ax2.scatter(*zip(*outside), s=3, color="#b0b7c3", label="поза D")
    ax2.scatter(*zip(*inside), s=3, color="#2a6fdb", label="у D")
    xs = [i / 200 for i in range(201)]
    ax2.plot(xs, [x * x for x in xs], color="#d64545", label="y = x²")
    ax2.plot(xs, [1 - x for x in xs], color="#2f9e44", label="y = 1 − x")
    ax2.set_xlim(0, 1); ax2.set_ylim(0, 1); ax2.set_aspect("equal")
    ax2.set_title("Область D і випадкові точки (3000)")
    ax2.set_xlabel("x"); ax2.set_ylabel("y")
    ax2.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    out = GRAPHICS / "block3_region.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print()
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
