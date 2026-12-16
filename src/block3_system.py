"""
ПР 5-6. Блок 3 - надійність серійно-паралельної системи.
LB (p1 = 0,98) -> [Web1 || Web2] (0,90; 0,90) -> [DB1 || DB2] (0,95; 0,95).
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

P = {"LB": 0.98, "Web1": 0.90, "Web2": 0.90, "DB1": 0.95, "DB2": 0.95}


def series(*ps: float) -> float:
    return math.prod(ps)


def parallel(*ps: float) -> float:
    return 1 - math.prod(1 - p for p in ps)


P_SYS = series(P["LB"], parallel(P["Web1"], P["Web2"]), parallel(P["DB1"], P["DB2"]))


def system_works(rng: random.Random) -> bool:
    """Стан кожного з 5 компонентів генерується незалежно."""
    up = {name: rng.random() < p for name, p in P.items()}
    web = up["Web1"] or up["Web2"]
    db = up["DB1"] or up["DB2"]
    return up["LB"] and web and db


def main() -> None:
    rng = random.Random(SEED)
    print("=" * 62)
    print("БЛОК 3. Надійність серійно-паралельної системи")
    print("=" * 62)
    print("LB(0,98) → [Web1 || Web2](0,90) → [DB1 || DB2](0,95)")
    print(f"P_web = 1 − 0,10·0,10 = {parallel(0.9, 0.9):.4f}")
    print(f"P_db  = 1 − 0,05·0,05 = {parallel(0.95, 0.95):.4f}")
    print(f"P_sys = 0,98 · {parallel(0.9, 0.9):.4f} · {parallel(0.95, 0.95):.4f} = {P_SYS:.7f}")
    print()
    print(f"{'N':>8} | {'M (працює)':>10} | {'W_sys':>8} | {'P_sys':>8} | {'Δ':>8}")
    print("-" * 62)
    ws = []
    for n in N_VALUES:
        m = sum(system_works(rng) for _ in range(n))
        ws.append(m / n)
        print(f"{n:>8} | {m:>10} | {m / n:>8.5f} | {P_SYS:>8.5f} | {abs(m / n - P_SYS):>8.5f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.semilogx(N_VALUES, ws, "o-", color="#2a6fdb", label="W_sys = M/N")
    ax.axhline(P_SYS, color="#d64545", ls="--", label=f"P_sys = {P_SYS:.4f}")
    ax.set_title("Збіжність оцінки надійності системи W_sys до P_sys")
    ax.set_xlabel("Кількість випробувань N (лог. шкала)")
    ax.set_ylabel("Надійність системи")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    out = GRAPHICS / "block3_reliability.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print()
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
