"""
ПР 3-4. Блок 2, варіант 1 - парольна безпека (розміщення без повторень).
Пароль довжиною 6 символів з 10 цифр і 26 малих латинських літер без повторень,
|Ω| = A(36, 6) = 1 402 410 240.
A = «пароль складається тільки з літер»,
B = «перші два символи - цифри, решта чотири - літери».
"""
import math
import random
import string
from fractions import Fraction

SEED = 42
N_SIM = 100_000
DIGITS = string.digits             # 10 цифр
LETTERS = string.ascii_lowercase   # 26 літер
ALPHABET = DIGITS + LETTERS        # 36 символів
LENGTH = 6


def event_a(pw: str) -> bool:
    return all(ch in LETTERS for ch in pw)


def event_b(pw: str) -> bool:
    return all(ch in DIGITS for ch in pw[:2]) and all(ch in LETTERS for ch in pw[2:])


EVENTS = {
    "A":   lambda pw: event_a(pw),
    "B":   lambda pw: event_b(pw),
    "A∩B": lambda pw: event_a(pw) and event_b(pw),
    "A∪B": lambda pw: event_a(pw) or event_b(pw),
    "Ā":   lambda pw: not event_a(pw),
}


def exact_probabilities() -> dict[str, Fraction]:
    """Точні ймовірності через розміщення A(n, k) = n! / (n-k)!."""
    omega = math.perm(36, LENGTH)
    m_a = math.perm(26, 6)                       # усі 6 символів - літери
    m_b = math.perm(10, 2) * math.perm(26, 4)    # 2 цифри на початку, 4 літери далі
    m_ab = 0                                     # A і B несумісні
    return {
        "A": Fraction(m_a, omega),
        "B": Fraction(m_b, omega),
        "A∩B": Fraction(m_ab, omega),
        "A∪B": Fraction(m_a + m_b - m_ab, omega),
        "Ā": 1 - Fraction(m_a, omega),
    }


def generate_password(rng: random.Random) -> str:
    """Випадковий пароль без повторень символів (вибір без повернення)."""
    return "".join(rng.sample(ALPHABET, LENGTH))


def main() -> None:
    rng = random.Random(SEED)
    exact = exact_probabilities()
    counts = dict.fromkeys(EVENTS, 0)
    examples = []
    for i in range(N_SIM):
        pw = generate_password(rng)
        if i < 5:
            examples.append(pw)
        for name, f in EVENTS.items():
            if f(pw):
                counts[name] += 1

    print("=" * 62)
    print("БЛОК 2. Варіант 1 - парольна безпека")
    print("=" * 62)
    num = lambda x: f"{x:,}".replace(",", " ")
    print(f"|Ω| = A(36,6) = {num(math.perm(36, 6))}")
    print(f"A(26,6) = {num(math.perm(26, 6))},  "
          f"A(10,2)·A(26,4) = {num(math.perm(10, 2) * math.perm(26, 4))}")
    print(f"Приклади згенерованих паролів: {', '.join(examples)}")
    print(f"Кількість симуляцій N = {N_SIM}")
    print()
    print(f"{'Подія':>6} | {'Теоретична':>10} | {'Статистична':>11} | {'Похибка':>8}")
    print("-" * 62)
    w = {k: c / N_SIM for k, c in counts.items()}
    for name in EVENTS:
        p = float(exact[name])
        print(f"{name:>6} | {p:>10.6f} | {w[name]:>11.6f} | {abs(w[name] - p):>8.6f}")
    print()
    print("Перевірка P(Ā) = 1 − P(A):")
    print(f"  теорія:    1 − {float(exact['A']):.6f} = {float(1 - exact['A']):.6f} = P(Ā)  ✔")
    print(f"  симуляція: W(Ā) = {w['Ā']:.6f},  1 − W(A) = {1 - w['A']:.6f}")
    print(f"Несумісність A і B: W(A∩B) = {w['A∩B']:.6f}, тому P(A∪B) = P(A) + P(B)")


if __name__ == "__main__":
    main()
