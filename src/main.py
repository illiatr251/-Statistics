"""
ПР 1-2. Моделювання випадкових подій засобами програмування.
Блок 1 - перевірка закону великих чисел (випробування Бернуллі).
Блок 3 - оцінка числа pi методом Монте-Карло.
"""
import math
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 42                     # фіксований seed -> відтворюваний експеримент
N_VALUES = [10, 100, 1_000, 10_000, 100_000, 1_000_000]
P_A = 5 / 36                  # P(A) = P(сума двох кісток = 8), варіант 1
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def bernoulli_trials(p: float, n: int, rng: random.Random) -> int:
    """Проводить n випробувань Бернуллі; повертає M - кількість успіхів.
    Подія відбулась, якщо r < p, де r ~ U[0, 1)."""
    return sum(1 for _ in range(n) if rng.random() < p)


def block1(rng: random.Random) -> list[tuple[int, int, float, float]]:
    """Для кожного N обчислює M, W(A) = M/N та похибку |W(A) - P(A)|."""
    rows = []
    for n in N_VALUES:
        m = bernoulli_trials(P_A, n, rng)
        w = m / n
        rows.append((n, m, w, abs(w - P_A)))
    return rows


def estimate_pi(n: int, rng: random.Random) -> tuple[float, list[int], list[float]]:
    """Кидає n точок у квадрат [-1,1]x[-1,1], рахує M точок у колі x^2+y^2<=1.
    Повертає оцінку pi = 4M/N та траєкторію збіжності (у точках-контролях)."""
    inside = 0
    checkpoints, estimates = [], []
    next_cp = 10
    for i in range(1, n + 1):
        x, y = rng.uniform(-1, 1), rng.uniform(-1, 1)
        if x * x + y * y <= 1:
            inside += 1
        if i == next_cp or i == n:
            checkpoints.append(i)
            estimates.append(4 * inside / i)
            next_cp = int(next_cp * 1.25) + 1
    return 4 * inside / n, checkpoints, estimates


def block3(rng: random.Random) -> tuple[list[tuple[int, float, float]], list[int], list[float]]:
    rows = []
    for n in N_VALUES:
        pi_hat, _, _ = estimate_pi(n, rng)
        rows.append((n, pi_hat, abs(pi_hat - math.pi)))
    _, cps, ests = estimate_pi(N_VALUES[-1], rng)
    return rows, cps, ests


def plot_results(b1, cps, ests) -> Path:
    GRAPHICS.mkdir(exist_ok=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    ns = [r[0] for r in b1]
    ax1.semilogx(ns, [r[2] for r in b1], "o-", color="#2a6fdb", label="Відносна частота W(A)")
    ax1.axhline(P_A, color="#d64545", ls="--", label=f"P(A) = 5/36 ≈ {P_A:.4f}")
    ax1.set_title("Блок 1. Закон великих чисел")
    ax1.set_xlabel("Кількість випробувань N (лог. шкала)")
    ax1.set_ylabel("W(A) = M / N")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend()

    ax2.semilogx(cps, ests, color="#2a6fdb", lw=1.3, label="Оцінка π ≈ 4M/N")
    ax2.axhline(math.pi, color="#d64545", ls="--", label=f"math.pi = {math.pi:.5f}")
    ax2.set_title("Блок 3. Оцінка π методом Монте-Карло")
    ax2.set_xlabel("Кількість точок N (лог. шкала)")
    ax2.set_ylabel("Оцінка π")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend()

    fig.tight_layout()
    out = GRAPHICS / "simulation_results.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    return out


def main() -> None:
    rng = random.Random(SEED)

    print("=" * 64)
    print("БЛОК 1. Перевірка ЗВЧ: подія A, P(A) = 5/36 =", f"{P_A:.6f}")
    print("=" * 64)
    b1 = block1(rng)
    print(f"{'N':>10} | {'M':>8} | {'W(A)=M/N':>10} | {'Δ=|W-P|':>10}")
    print("-" * 64)
    for n, m, w, d in b1:
        print(f"{n:>10} | {m:>8} | {w:>10.6f} | {d:>10.6f}")

    print()
    print("=" * 64)
    print("БЛОК 3. Оцінка π методом Монте-Карло")
    print("=" * 64)
    b3, cps, ests = block3(rng)
    print(f"{'N':>10} | {'π ≈ 4M/N':>10} | {'Δ (похибка)':>10} | {'1/√N':>8}")
    print("-" * 64)
    for n, pi_hat, d in b3:
        print(f"{n:>10} | {pi_hat:>10.6f} | {d:>10.6f} | {1 / math.sqrt(n):>8.5f}")

    out = plot_results(b1, cps, ests)
    print()
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
