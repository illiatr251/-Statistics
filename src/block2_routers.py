"""
ПР 5-6. Блок 2, варіант 1 - каскадна відмова маршрутизаторів.
Два незалежні маршрутизатори: P(F1) = 0,15, P(F2) = 0,10.
A = «відмовив R1», B = «відмовив R2». N = 100 000 днів.
"""
import random

SEED = 42
N_DAYS = 100_000
P_F1 = 0.15
P_F2 = 0.10

THEORY = {
    "P(A)": P_F1,
    "P(B)": P_F2,
    "P(A∩B)": P_F1 * P_F2,                              # незалежність: 0,015
    "P(A∪B)": P_F1 + P_F2 - P_F1 * P_F2,                # теорема додавання: 0,235
    "P(A|B)": P_F1,                                     # = P(A) через незалежність
    "P(B|A)": P_F2,                                     # = P(B)
    "P(A|A∪B)": P_F1 / (P_F1 + P_F2 - P_F1 * P_F2),     # ≈ 0,6383
}


def simulate_day(rng: random.Random) -> tuple[bool, bool]:
    """Один день роботи вузла: кожен маршрутизатор відмовляє незалежно."""
    return rng.random() < P_F1, rng.random() < P_F2


def main() -> None:
    rng = random.Random(SEED)
    m_a = m_b = m_ab = m_union = 0
    for _ in range(N_DAYS):
        a, b = simulate_day(rng)
        m_a += a
        m_b += b
        m_ab += a and b
        m_union += a or b
    n = N_DAYS
    stat = {
        "P(A)": m_a / n,
        "P(B)": m_b / n,
        "P(A∩B)": m_ab / n,
        "P(A∪B)": m_union / n,
        "P(A|B)": m_ab / m_b,
        "P(B|A)": m_ab / m_a,
        "P(A|A∪B)": m_a / m_union,
    }

    print("=" * 60)
    print("БЛОК 2. Варіант 1 - каскадна відмова маршрутизаторів")
    print("=" * 60)
    print(f"P(F1) = {P_F1}, P(F2) = {P_F2}, N = {N_DAYS} днів")
    print(f"Днів з відмовою R1: {m_a}, R2: {m_b}, обох: {m_ab}, хоча б одного: {m_union}")
    print()
    print(f"{'Величина':>9} | {'Теоретична':>10} | {'Статистична':>11} | {'Похибка':>8}")
    print("-" * 60)
    for k, p in THEORY.items():
        print(f"{k:>9} | {p:>10.4f} | {stat[k]:>11.4f} | {abs(stat[k] - p):>8.4f}")
    print()
    print("Перевірка теорем:")
    print(f"  множення (незалежні): W(A)·W(B) = {stat['P(A)'] * stat['P(B)']:.4f}, "
          f"W(A∩B) = {stat['P(A∩B)']:.4f}")
    print(f"  додавання (сумісні):  W(A)+W(B)−W(A∩B) = "
          f"{stat['P(A)'] + stat['P(B)'] - stat['P(A∩B)']:.4f}, W(A∪B) = {stat['P(A∪B)']:.4f}")
    print(f"  незалежність: W(A|B) = {stat['P(A|B)']:.4f} ≈ W(A) = {stat['P(A)']:.4f}")
    print(f"Ймовірність, що вузол залишиться без маршрутизації: P(A∩B) = {THEORY['P(A∩B)']:.3f}")


if __name__ == "__main__":
    main()
