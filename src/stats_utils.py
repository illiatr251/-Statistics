"""Спільні функції первинної обробки вибірки (ПР 11-12)."""
from math import floor, log10

import numpy as np


def describe(x: np.ndarray) -> dict:
    """Емпіричні числові характеристики незгрупованої вибірки."""
    x = np.asarray(x, dtype=float)
    n = x.size
    mean = x.mean()
    s2 = ((x - mean) ** 2).mean()            # вибіркова (зміщена) дисперсія
    S2 = n / (n - 1) * s2                    # виправлена дисперсія
    S = S2 ** 0.5
    q1, med, q3 = np.percentile(x, (25, 50, 75))
    return {"n": n, "mean": mean, "s2": s2, "S2": S2, "S": S, "median": med,
            "min": x.min(), "max": x.max(), "R": x.max() - x.min(), "V": S / mean * 100,
            "Q1": q1, "Q3": q3, "IQR": q3 - q1}


def sturges(n: int) -> int:
    return 1 + floor(3.322 * log10(n))


def interval_series(x: np.ndarray, k: int):
    """Інтервальний ряд: межі, середини, частоти n_i, відносні w_i, щільності p_i = w_i / h."""
    x = np.asarray(x, dtype=float)
    h = (x.max() - x.min()) / k
    edges = x.min() + h * np.arange(k + 1)
    idx = np.minimum(((x - x.min()) / h).astype(int), k - 1)   # останній інтервал замкнений
    freq = np.bincount(idx, minlength=k)
    mids = (edges[:-1] + edges[1:]) / 2
    w = freq / x.size
    return h, edges, mids, freq, w, w / h


def iqr_bounds(x: np.ndarray) -> tuple[float, float]:
    q1, q3 = np.percentile(x, (25, 75))
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr
