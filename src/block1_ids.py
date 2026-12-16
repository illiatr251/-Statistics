"""
ПР 7-8. Блок 1 - байєсівське оновлення ймовірностей у системі виявлення атак (WAF/IDS).
Гіпотези: H1 - легітимний користувач (0,90), H2 - бот/скрапер (0,08), H3 - атака (0,02).
Ознака A - спецсимволи та аномальний User-Agent: P(A|H1)=0,01, P(A|H2)=0,25, P(A|H3)=0,90.
"""
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 42
N_VALUES = [100, 1_000, 10_000, 100_000, 1_000_000]
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"

PRIORS = {"H1": 0.90, "H2": 0.08, "H3": 0.02}
LIKELIHOOD = {"H1": 0.01, "H2": 0.25, "H3": 0.90}

P_A = sum(PRIORS[h] * LIKELIHOOD[h] for h in PRIORS)            # формула повної ймовірності
POSTERIOR = {h: PRIORS[h] * LIKELIHOOD[h] / P_A for h in PRIORS}  # формула Байєса


def pick_hypothesis(rng: random.Random) -> str:
    """Вибір гіпотези відповідно до апріорних ймовірностей."""
    r, acc = rng.random(), 0.0
    for h, p in PRIORS.items():
        acc += p
        if r < acc:
            return h
    return h


def simulate(n: int, rng: random.Random) -> tuple[int, dict[str, int]]:
    """Повертає M(A) та кількість кожної гіпотези серед запитів з ознакою A."""
    m_a, by_h = 0, dict.fromkeys(PRIORS, 0)
    for _ in range(n):
        h = pick_hypothesis(rng)
        if rng.random() < LIKELIHOOD[h]:
            m_a += 1
            by_h[h] += 1
    return m_a, by_h


def main() -> None:
    rng = random.Random(SEED)
    print("=" * 70)
    print("БЛОК 1. Байєсівське оновлення ймовірностей у WAF/IDS")
    print("=" * 70)
    print(f"P(A) = 0,90·0,01 + 0,08·0,25 + 0,02·0,90 = {P_A:.3f}")
    print("Апостеріорні: " + ", ".join(f"P({h}|A) = {p:.4f}" for h, p in POSTERIOR.items()))
    print()
    print(f"{'N':>8} | {'M(A)':>6} | {'W(A)':>6} | {'W(H1|A)':>7} | {'W(H2|A)':>7} | "
          f"{'W(H3|A)':>7} | {'Δ H3':>7}")
    print("-" * 70)
    ws = []
    for n in N_VALUES:
        m_a, by_h = simulate(n, rng)
        w = {h: by_h[h] / m_a for h in PRIORS}
        ws.append(w["H3"])
        print(f"{n:>8} | {m_a:>6} | {m_a / n:>6.4f} | {w['H1']:>7.4f} | {w['H2']:>7.4f} | "
              f"{w['H3']:>7.4f} | {abs(w['H3'] - POSTERIOR['H3']):>7.4f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.semilogx(N_VALUES, ws, "o-", color="#2a6fdb", label="W(H₃|A) – частка атак серед запитів з A")
    ax.axhline(POSTERIOR["H3"], color="#d64545", ls="--", label=f"P(H₃|A) = {POSTERIOR['H3']:.4f}")
    ax.set_title("Збіжність апостеріорної оцінки W(H₃|A) до значення за формулою Байєса")
    ax.set_xlabel("Кількість запитів N (лог. шкала)")
    ax.set_ylabel("W(H₃|A)")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = GRAPHICS / "block1_bayes_ids.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print()
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
