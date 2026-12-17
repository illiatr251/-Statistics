"""
ПР 11-12. Блок 4, варіант 1 - логи завантаження CPU, n = 300 замірів.
Параметри моделі (обрано самостійно): робочий режим N(55, 12²) %, обмежений межами [0; 100] %.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from stats_utils import describe, interval_series, sturges

N = 300
MU, SIGMA = 55.0, 12.0
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def generate_logs() -> np.ndarray:
    rng = np.random.default_rng(42)
    return np.clip(rng.normal(MU, SIGMA, N), 0, 100).round(1)   # монітор пише з точністю 0,1 %


def verdict(v: float) -> str:
    if v < 10:
        return "розсіювання незначне, навантаження стабільне"
    if v <= 33:
        return "помірне розсіювання, вибірка однорідна"
    return "вибірка неоднорідна"


def main() -> None:
    x = generate_logs()
    d = describe(x)
    k = sturges(N)
    h, edges, mids, freq, w, p = interval_series(x, k)

    print("=" * 62)
    print("БЛОК 4. Варіант 1 - логи завантаження CPU, n = 300")
    print("=" * 62)
    print(f"min = {d['min']:.1f} %, max = {d['max']:.1f} %, R = {d['R']:.1f} %")
    print(f"x̄ = {d['mean']:.2f} %, S = {d['S']:.2f} %, медіана = {d['median']:.2f} %")
    print(f"V = S/x̄·100% = {d['V']:.2f} % -> {verdict(d['V'])}")
    print(f"x̄/медіана = {d['mean'] / d['median']:.4f} (≈ 1 - розподіл симетричний)")
    print()
    print(f"Інтервальний ряд: k = {k}, h = {h:.3f} %")
    for i in range(k):
        print(f"  [{edges[i]:6.2f}; {edges[i + 1]:6.2f})  n = {freq[i]:>3}  w = {w[i]:.3f}")
    print()
    high = np.mean(x > 80)
    print(f"Частка замірів з навантаженням > 80 %: {high:.4f} ({int((x > 80).sum())} із {N})")
    print(f"Частка в межах x̄ ± 2S: {np.mean(np.abs(x - d['mean']) <= 2 * d['S']):.4f}")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.4), gridspec_kw={"width_ratios": [1.5, 1]})
    a1.plot(np.arange(1, N + 1), x, color="#2a6fdb", lw=0.9)
    a1.axhline(d["mean"], color="#d64545", lw=1.5, label=f"x̄ = {d['mean']:.1f} %")
    a1.axhspan(d["mean"] - d["S"], d["mean"] + d["S"], color="#d64545", alpha=0.12, label="x̄ ± S")
    a1.axhline(80, color="black", ls="--", lw=1.1, label="80 %")
    a1.set_xlabel("Номер заміру")
    a1.set_ylabel("CPU, %")
    a1.set_title("Лог завантаження CPU")
    a1.set_ylim(0, 100)
    a1.legend(fontsize=8, loc="lower right")
    a1.grid(True, alpha=0.3)
    a2.bar(edges[:-1], p, width=h, align="edge", color="#2a6fdb", alpha=0.6, edgecolor="white")
    a2.axvline(d["mean"], color="#d64545", lw=1.5, label="x̄")
    a2.axvline(d["median"], color="#2b9348", lw=1.5, ls=":", label="медіана")
    a2.set_xlabel("CPU, %")
    a2.set_ylabel("Щільність відносних частот")
    a2.set_title(f"Гістограма (k = {k}), V = {d['V']:.1f} %")
    a2.legend(fontsize=8)
    a2.grid(True, alpha=0.3)
    fig.tight_layout()
    out = GRAPHICS / "block4_cpu.png"
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {out.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
