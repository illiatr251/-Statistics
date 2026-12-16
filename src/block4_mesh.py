"""
ПР 5-6. Блок 4, варіант 1 - надійність Microservice Mesh.
Ланцюжок з 3 послідовних мікросервісів: p1 = 0,99, p2 = 0,98, p3 = 0,95.
"""
import math
import random

SEED = 42
N_REQUESTS = 100_000
SERVICES = [("Service 1", 0.99), ("Service 2", 0.98), ("Service 3", 0.95)]


def process_request(rng: random.Random) -> int | None:
    """Запит проходить сервіси по черзі; повертає індекс сервісу, на якому стався збій, або None."""
    for i, (_, p) in enumerate(SERVICES):
        if rng.random() >= p:
            return i
    return None


def main() -> None:
    rng = random.Random(SEED)
    p_chain = math.prod(p for _, p in SERVICES)
    fails = [0] * len(SERVICES)
    ok = 0
    for _ in range(N_REQUESTS):
        where = process_request(rng)
        if where is None:
            ok += 1
        else:
            fails[where] += 1
    total_fail = sum(fails)

    print("=" * 70)
    print("БЛОК 4. Варіант 1 - надійність Microservice Mesh")
    print("=" * 70)
    print(f"P(доступність ланцюжка) = 0,99 · 0,98 · 0,95 = {p_chain:.5f}")
    print(f"Симуляція {N_REQUESTS} запитів: успішних {ok}, W = {ok / N_REQUESTS:.5f}, "
          f"Δ = {abs(ok / N_REQUESTS - p_chain):.5f}")
    print(f"Відмов усього: {total_fail} (теоретично {1 - p_chain:.5f}, "
          f"статистично {total_fail / N_REQUESTS:.5f})")
    print()
    print(f"{'Сервіс':>9} | {'p':>4} | {'P(відмова тут)':>14} | {'W':>7} | {'Частка відмов':>13}")
    print("-" * 70)
    reach = 1.0
    for (name, p), f in zip(SERVICES, fails):
        p_here = reach * (1 - p)          # дійшов до сервісу і відмовив саме тут
        print(f"{name:>9} | {p:>4} | {p_here:>14.5f} | {f / N_REQUESTS:>7.5f} | "
              f"{f / total_fail:>12.1%}")
        reach *= p
    print()
    worst = max(range(len(SERVICES)), key=lambda i: fails[i])
    print(f"Найбільше відмов спричиняє {SERVICES[worst][0]} (p = {SERVICES[worst][1]})")


if __name__ == "__main__":
    main()
