"""
ПР 11-12. Блок 3 - детекція та фільтрація аномальних вимірів за правилом IQR (Boxplot).
До вибірки Блоку 2 додаються 10 значень, що перевищують x̄ + 5S.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from block2_grouping import generate_sample
from stats_utils import describe, iqr_bounds

N_ANOMALY = 10
GRAPHICS = Path(__file__).resolve().parent.parent / "graphics"


def make_dirty(x: np.ndarray) -> tuple[np.ndarray, float]:
    d = describe(x)
    threshold = d["mean"] + 5 * d["S"]
    anomalies = np.random.uniform(threshold, threshold + 2 * d["S"], N_ANOMALY)  # паузи GC / збої мережі
    return np.concatenate([x, anomalies]), threshold


def main() -> None:
    x = generate_sample()                 # seed 42, та сама вибірка, що в Блоці 2
    dirty, thr = make_dirty(x)
    lo, hi = iqr_bounds(dirty)
    mask = (dirty >= lo) & (dirty <= hi)
    clean = dirty[mask]
    out = dirty[~mask]
    b, dd, c = describe(x), describe(dirty), describe(clean)

    print("=" * 66)
    print("БЛОК 3. Детекція аномалій за IQR (Boxplot)")
    print("=" * 66)
    print(f"Поріг аномалій x̄ + 5S = {b['mean']:.2f} + 5·{b['S']:.2f} = {thr:.2f} мс; "
          f"додано {N_ANOMALY} значень")
    print(f"Спотворена вибірка n = {dd['n']}: Q1 = {dd['Q1']:.2f}, Q3 = {dd['Q3']:.2f}, "
          f"IQR = {dd['IQR']:.2f}")
    print(f"Межі: [Q1 - 1,5·IQR; Q3 + 1,5·IQR] = [{lo:.2f}; {hi:.2f}] мс")
    print(f"Виявлено викидів: {out.size} (з них штучних аномалій: {int((out > thr).sum())}, "
          f"сплесків U(200,300): {int((out <= thr).sum())})")
    print()
    print(f"{'Вибірка':<14} | {'n':>4} | {'x̄':>7} | {'S':>7} | {'медіана':>7} | {'IQR':>6}")
    print("-" * 66)
    for name, s in (("вихідна", b), ("dirty", dd), ("clean", c)):
        print(f"{name:<14} | {s['n']:>4} | {s['mean']:>7.2f} | {s['S']:>7.2f} | "
              f"{s['median']:>7.2f} | {s['IQR']:>6.2f}")
    print()
    print(f"Зсув після додавання 5 % аномалій: x̄ {dd['mean'] - b['mean']:+.2f} мс "
          f"({(dd['mean'] - b['mean']) / b['mean'] * 100:+.1f} %), "
          f"медіана {dd['median'] - b['median']:+.2f} мс "
          f"({(dd['median'] - b['median']) / b['median'] * 100:+.1f} %), "
          f"S у {dd['S'] / b['S']:.1f} раза")

    GRAPHICS.mkdir(exist_ok=True)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1, 1.4]})
    a1.boxplot([dirty, clean], whis=1.5, widths=0.5, tick_labels=["dirty", "clean"],
               flierprops={"marker": "o", "mfc": "#d64545", "mec": "#d64545", "ms": 5})
    a1.set_ylabel("Затримка, мс")
    a1.set_title("Boxplot до і після фільтрації")
    a1.grid(True, axis="y", alpha=0.3)
    a2.hist(clean, bins=25, color="#2a6fdb", alpha=0.6, label="У межах IQR")
    a2.hist(out, bins=25, color="#d64545", alpha=0.8, label="Викиди")
    a2.axvline(hi, color="black", ls="--", lw=1.3, label=f"Q3 + 1,5·IQR = {hi:.1f}")
    a2.axvline(dd["mean"], color="#e07a1f", lw=1.6, label=f"x̄_dirty = {dd['mean']:.1f}")
    a2.axvline(dd["median"], color="#2b9348", lw=1.6, ls=":", label=f"медіана_dirty = {dd['median']:.1f}")
    a2.set_xlabel("Затримка, мс")
    a2.set_ylabel("Частота")
    a2.set_title("Розподіл спотвореної вибірки")
    a2.grid(True, alpha=0.3)
    a2.legend(fontsize=8)
    fig.tight_layout()
    path = GRAPHICS / "block3_boxplot.png"
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Графік збережено: {path.relative_to(GRAPHICS.parent)}")


if __name__ == "__main__":
    main()
