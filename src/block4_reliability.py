"""
ПР 1-2. Блок 4, варіант 1: надійність сервісу.
Протягом 5000 запусків сервісу 75 завершилися помилкою.
"""
import math
import random

N_RUNS = 5000
N_ERRORS = 75
SEED = 42


def main() -> None:
    p_err = N_ERRORS / N_RUNS          # статистична ймовірність помилки W = M / N
    p_ok = 1 - p_err                   # протилежна подія: P(успіх) = 1 - P(помилка)

    # 95% довірчий інтервал для частки (нормальне наближення)
    se = math.sqrt(p_err * (1 - p_err) / N_RUNS)
    lo, hi = p_err - 1.96 * se, p_err + 1.96 * se

    print("=" * 62)
    print("БЛОК 4. Варіант 1 - надійність сервісу")
    print("=" * 62)
    print(f"Усього запусків N = {N_RUNS}, з помилкою M = {N_ERRORS}")
    print(f"P(помилка) = M/N = {N_ERRORS}/{N_RUNS} = {p_err:.4f}  ({p_err:.2%})")
    print(f"P(успіх)   = 1 − P(помилка) = {p_ok:.4f}  ({p_ok:.2%})")
    print(f"95% довірчий інтервал P(помилка): [{lo:.4f}; {hi:.4f}]")
    print(f"Очікувано помилок на 1000 запусків: {1000 * p_err:.0f}")
    print(f"Середній інтервал між збоями: кожен ~{1 / p_err:.0f}-й запуск")

    # P(хоча б одна помилка серед k запусків) = 1 - (1 - p)^k
    print()
    print("Ймовірність хоча б однієї помилки серед k запусків:")
    for k in (10, 50, 100):
        print(f"  k = {k:>3}:  1 − {p_ok:.3f}^{k} = {1 - p_ok ** k:.4f}")

    # Ефект одного повтору (retry), якщо збої незалежні
    p_retry = p_err ** 2
    print()
    print(f"З одним автоматичним повтором: P(збій) = {p_err:.3f}² = {p_retry:.6f}"
          f"  ->  надійність {1 - p_retry:.4%}")

    # Перевірка моделлю: 5000 запусків з p = 0.015
    rng = random.Random(SEED)
    sim_err = sum(rng.random() < p_err for _ in range(N_RUNS))
    print()
    print(f"Симуляція 5000 запусків з p = {p_err}: помилок {sim_err}, "
          f"частота {sim_err / N_RUNS:.4f}")
    print(f"SLA 99.9% (P(помилка) ≤ 0.001) виконується? "
          f"{'так' if p_err <= 0.001 else 'ні'}")


if __name__ == "__main__":
    main()
