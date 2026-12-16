"""
ПР 5-6. Блок 1 - умовна ймовірність і перевірка незалежності.
Обробка запитів до БД: B = «складний JOIN-запит», P(B) = 0,30;
A = «час > 200 мс», P(A|B) = 0,70, P(A|B̄) = 0,10.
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

P_B = 0.30
P_A_GIVEN_B = 0.70
P_A_GIVEN_NOT_B = 0.10

# Теоретичні значення
P_AB = P_B * P_A_GIVEN_B                      # теорема множення: 0,21
P_A_NOT_B = (1 - P_B) * P_A_GIVEN_NOT_B       # 0,07
P_A = P_AB + P_A_NOT_B                        # повна ймовірність: 0,28
P_B_GIVEN_A = P_AB / P_A                      # 0,75


def simulate(n: int, rng: random.Random) -> dict[str, int]:
    """Генерує n запитів; спочатку тип запиту (B), потім затримка (A) з умовною ймовірністю."""
    m_a = m_b = m_ab = 0
    for _ in range(n):
        b = rng.random() < P_B
        a = rng.random() < (P_A_GIVEN_B if b else P_A_GIVEN_NOT_B)
        m_a += a
        m_b += b
        m_ab += a and b
    return {"A": m_a, "B": m_b, "AB": m_ab}


def main() -> None:
    rng = random.Random(SEED)
    print("=" * 74)
    print("БЛОК 1. Умовна ймовірність: B - складний JOIN, A - час > 200 мс")
    print("=" * 74)
    print(f"Теорія: P(A∩B) = {P_AB:.2f}, P(A∩B̄) = {P_A_NOT_B:.2f}, P(A) = {P_A:.2f}, "
          f"P(B|A) = {P_B_GIVEN_A:.2f}")
    print(f"P(A)·P(B) = {P_A * P_B:.3f} ≠ P(A∩B) = {P_AB:.2f}  ->  події A і B залежні")
    print()
    print(f"{'N':>8} | {'W(A)':>7} | {'W(B)':>7} | {'W(A∩B)':>7} | {'W(A|B)':>7} | "
          f"{'W(B|A)':>7} | {'Δ P(B|A)':>8}")
    print("-" * 74)
    ws, errs = [], []
    for n in N_VALUES:
        c = simulate(n, rng)
        w_b_given_a = c["AB"] / c["A"]
        w_a_given_b = c["AB"] / c["B"]
        ws.append(w_b_given_a)
        errs.append(abs(w_b_given_a - P_B_GIVEN_A))
        print(f"{n:>8} | {c['A'] / n:>7.4f} | {c['B'] / n:>7.4f} | {c['AB'] / n:>7.4f} | "
              f"{w_a_given_b:>7.4f} | {w_b_given_a:>7.4f} | {errs[-1]:>8.5f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
    ax1.semilogx(N_VALUES, ws, "o-", color="#2a6fdb", label="W(B|A) = M(A∩B)/M(A)")
    ax1.axhline(P_B_GIVEN_A, color="#d64545", ls="--", label="P(B|A) = 0,75")
    ax1.set_title("Збіжність оцінки умовної ймовірності P(B|A)")
    ax1.set_xlabel("Кількість запитів N (лог. шкала)")
    ax1.set_ylabel("W(B|A)")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend()
    ax2.semilogx(N_VALUES, errs, "o-", color="#2a6fdb", label="|W(B|A) − 0,75|")
    ax2.semilogx(N_VALUES, [1 / math.sqrt(n) for n in N_VALUES], color="#8a8f98", ls=":",
               label="1/√N (орієнтир)")
    ax2.set_title("Абсолютна похибка оцінки P(B|A)")
    ax2.set_xlabel("Кількість запитів N (лог. шкала)")
    ax2.set_ylabel("Абсолютна похибка")
    ax2.grid(True, which="both", alpha=0.3)
    ax2.legend()
    fig.tight_layout()
    out = GRAPHICS / "block1_conditional.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print()
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
