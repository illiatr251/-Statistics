"""
ПР 3-4. Блок 4, варіант 1 - тестове покриття (Pairwise).
4 параметри конфігурації по 3 значення: N = 3^4 = 81 конфігурація.
Pairwise-набір з 9 тестових сценаріїв (ортогональний масив L9(3^4)).
"""
import random
from itertools import combinations, product

SEED = 42
N_SIM = 10_000
PARAMS = 4
VALUES = 3


def pairwise_suite() -> list[tuple[int, ...]]:
    """Ортогональний масив L9: (a, b, a+b, a+2b) mod 3 - 9 рядків."""
    return [(a, b, (a + b) % 3, (a + 2 * b) % 3) for a in range(3) for b in range(3)]


def covers_all_pairs(suite) -> bool:
    """Перевіряє, що для кожної пари параметрів зустрічаються всі 3·3 = 9 комбінацій значень."""
    for i, j in combinations(range(PARAMS), 2):
        if {(t[i], t[j]) for t in suite} != set(product(range(VALUES), repeat=2)):
            return False
    return True


def main() -> None:
    rng = random.Random(SEED)
    suite = pairwise_suite()
    suite_set = set(suite)
    all_configs = list(product(range(VALUES), repeat=PARAMS))
    p_theory = len(suite_set) / len(all_configs)

    hits = 0
    for _ in range(N_SIM):
        config = tuple(rng.randrange(VALUES) for _ in range(PARAMS))   # випадкова конфігурація
        if config in suite_set:
            hits += 1
    w = hits / N_SIM

    print("=" * 58)
    print("БЛОК 4. Варіант 1 - тестове покриття (Pairwise)")
    print("=" * 58)
    print(f"Простір конфігурацій: N = {VALUES}^{PARAMS} = {len(all_configs)}")
    print(f"Тестовий набір ({len(suite)} сценаріїв, значення 0..2):")
    for i, t in enumerate(suite, 1):
        print(f"  T{i}: {t}")
    print(f"Набір покриває всі пари значень параметрів: "
          f"{'так' if covers_all_pairs(suite) else 'ні'} "
          f"({len(list(combinations(range(PARAMS), 2)))} пар параметрів × 9 комбінацій)")
    print()
    print(f"P(конфігурація у наборі) = 9/81 = {p_theory:.6f}")
    print(f"Симуляція {N_SIM} виборів: влучань {hits}, W = {w:.6f}")
    print(f"Похибка Δ = |W − P| = {abs(w - p_theory):.6f}")


if __name__ == "__main__":
    main()
