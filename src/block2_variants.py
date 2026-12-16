"""
ПР 1-2. Блок 2, варіант 1: дві гральні кістки.
A = «сума = 8», B = «максимум >= 5».
Оцінюємо P(A), P(B), P(A∩B), P(A∪B), P(Ā) та перевіряємо P(Ā) = 1 - P(A).
"""
import random
from fractions import Fraction
from itertools import product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 42
N_VALUES = [10, 100, 1_000, 10_000, 100_000, 1_000_000]
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def event_a(d1: int, d2: int) -> bool:
    return d1 + d2 == 8


def event_b(d1: int, d2: int) -> bool:
    return max(d1, d2) >= 5


# Події як функції від елементарного результату (d1, d2)
EVENTS = {
    "A":   lambda d1, d2: event_a(d1, d2),
    "B":   lambda d1, d2: event_b(d1, d2),
    "A∩B": lambda d1, d2: event_a(d1, d2) and event_b(d1, d2),
    "A∪B": lambda d1, d2: event_a(d1, d2) or event_b(d1, d2),
    "Ā":   lambda d1, d2: not event_a(d1, d2),
}


def exact_probabilities() -> dict[str, Fraction]:
    """Класичне означення: перебір усіх 36 рівноможливих пар, P = m / n."""
    omega = list(product(range(1, 7), repeat=2))
    return {name: Fraction(sum(f(*w) for w in omega), len(omega))
            for name, f in EVENTS.items()}


def simulate(n: int, rng: random.Random) -> dict[str, float]:
    """n разів кидаємо дві кістки, рахуємо частоту кожної події W = M / N."""
    counts = dict.fromkeys(EVENTS, 0)
    for _ in range(n):
        d1, d2 = rng.randint(1, 6), rng.randint(1, 6)
        for name, f in EVENTS.items():
            if f(d1, d2):
                counts[name] += 1
    return {name: c / n for name, c in counts.items()}


def main() -> None:
    rng = random.Random(SEED)
    exact = exact_probabilities()

    print("=" * 70)
    print("БЛОК 2. Варіант 1 - дві гральні кістки, |Ω| = 36")
    print("A = «сума = 8»,  B = «максимум ≥ 5»")
    print("=" * 70)
    print("Точні значення (класичне означення P = m/n):")
    for name, p in exact.items():
        m = p * 36  # кількість сприятливих пар
        print(f"  P({name:<3}) = {f'{m}/36':>6} = {str(p):>5} ≈ {float(p):.6f}")

    history = {name: [] for name in EVENTS}
    last = None
    print()
    print(f"{'N':>9} | " + " | ".join(f"W({n})".rjust(9) for n in EVENTS))
    print("-" * 70)
    for n in N_VALUES:
        w = simulate(n, rng)
        last = w
        for name in EVENTS:
            history[name].append(w[name])
        print(f"{n:>9} | " + " | ".join(f"{w[k]:>9.5f}" for k in EVENTS))

    print()
    print(f"Порівняння з теорією при N = {N_VALUES[-1]}:")
    print(f"{'Подія':>6} | {'Теорія':>9} | {'Частота':>9} | {'Похибка Δ':>10}")
    print("-" * 45)
    for name in EVENTS:
        p = float(exact[name])
        print(f"{name:>6} | {p:>9.6f} | {last[name]:>9.6f} | {abs(last[name] - p):>10.6f}")

    print()
    print("Перевірка властивості P(Ā) = 1 − P(A):")
    print(f"  теорія:    1 − 5/36 = {1 - exact['A']}  ->  P(Ā) = {exact['Ā']}  "
          f"{'✔ виконується' if exact['Ā'] == 1 - exact['A'] else '✘'}")
    print(f"  симуляція: W(Ā) = {last['Ā']:.6f},  1 − W(A) = {1 - last['A']:.6f},  "
          f"різниця = {abs(last['Ā'] - (1 - last['A'])):.2e}")
    print("Перевірка формули додавання P(A∪B) = P(A) + P(B) − P(A∩B):")
    print(f"  {exact['A']} + {exact['B']} − {exact['A∩B']} = "
          f"{exact['A'] + exact['B'] - exact['A∩B']} = P(A∪B) = {exact['A∪B']}  ✔")

    # графік збіжності частот до теоретичних значень
    GRAPHICS.mkdir(exist_ok=True)
    colors = ["#2a6fdb", "#e08a1e", "#2f9e44", "#9c36b5", "#d64545"]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for (name, ws), c in zip(history.items(), colors):
        ax.semilogx(N_VALUES, ws, "o-", color=c, label=f"W({name})")
        ax.axhline(float(exact[name]), color=c, ls="--", lw=0.9, alpha=0.8)
    ax.set_title("Блок 2 (варіант 1). Збіжність частот до точних ймовірностей\n"
                 "суцільні - частоти, пунктир - теоретичні значення")
    ax.set_xlabel("Кількість випробувань N (лог. шкала)")
    ax.set_ylabel("Відносна частота W")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5))
    fig.tight_layout()
    out = GRAPHICS / "block2_dice.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print()
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
