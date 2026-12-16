"""
ПР 7-8. Блок 2, варіант 1 - локалізація джерела збоїв у балансованій системі.
Сервери: S1 (0,50), S2 (0,30), S3 (0,20); P(F|S1)=0,01, P(F|S2)=0,03, P(F|S3)=0,10.
"""
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SEED = 42
N = 100_000
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"

PRIORS = {"S1": 0.50, "S2": 0.30, "S3": 0.20}
P_FAIL = {"S1": 0.01, "S2": 0.03, "S3": 0.10}

P_F = sum(PRIORS[s] * P_FAIL[s] for s in PRIORS)                 # повна ймовірність: 0,034
POSTERIOR = {s: PRIORS[s] * P_FAIL[s] / P_F for s in PRIORS}    # формула Байєса


def run_request(rng: random.Random) -> tuple[str, bool]:
    """Балансувальник обирає сервер, сервер обробляє запит з помилкою або без."""
    server = rng.choices(list(PRIORS), weights=list(PRIORS.values()))[0]
    return server, rng.random() < P_FAIL[server]


def main() -> None:
    rng = random.Random(SEED)
    served = dict.fromkeys(PRIORS, 0)
    failed = dict.fromkeys(PRIORS, 0)
    for _ in range(N):
        s, f = run_request(rng)
        served[s] += 1
        failed[s] += f
    m_f = sum(failed.values())
    w_post = {s: failed[s] / m_f for s in PRIORS}

    print("=" * 66)
    print("БЛОК 2. Варіант 1 - локалізація джерела збоїв")
    print("=" * 66)
    print(f"P(F) = 0,50·0,01 + 0,30·0,03 + 0,20·0,10 = {P_F:.3f}")
    print(f"Симуляція N = {N}: помилок M(F) = {m_f}, W(F) = {m_f / N:.4f}, "
          f"Δ = {abs(m_f / N - P_F):.4f}")
    print()
    print(f"{'Сервер':>6} | {'P(H)':>5} | {'W(H)':>6} | {'P(F|H)':>6} | {'W(F|H)':>6} | "
          f"{'P(H|F)':>6} | {'W(H|F)':>6} | {'Δ':>6}")
    print("-" * 66)
    for s in PRIORS:
        print(f"{s:>6} | {PRIORS[s]:>5.2f} | {served[s] / N:>6.4f} | {P_FAIL[s]:>6.2f} | "
              f"{failed[s] / served[s]:>6.4f} | {POSTERIOR[s]:>6.4f} | {w_post[s]:>6.4f} | "
              f"{abs(w_post[s] - POSTERIOR[s]):>6.4f}")
    print()
    print(f"Якщо запит завершився помилкою, найімовірніше його обробляв S3: "
          f"P(H3|F) = 0,020/0,034 = {POSTERIOR['S3']:.4f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    xs = range(len(PRIORS))
    width = 0.26
    ax.bar([x - width for x in xs], list(PRIORS.values()), width, color="#b0b7c3", label="Апріорна P(H)")
    ax.bar(list(xs), list(POSTERIOR.values()), width, color="#d64545", label="Апостеріорна P(H|F)")
    ax.bar([x + width for x in xs], list(w_post.values()), width, color="#2a6fdb", label="Симуляція W(H|F)")
    ax.set_xticks(list(xs), list(PRIORS))
    ax.set_ylabel("Ймовірність")
    ax.set_title("Переоцінка гіпотез після спостереження помилки F")
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = GRAPHICS / "block2_servers.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
