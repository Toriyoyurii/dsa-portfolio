# benchmark.py
# 3 alqoritm (Quick Sort iki pivotla) x 3 giriş növü x müxtəlif N üçün icra müddətini (ms) ölçür.
# Nəticələr: results/results.csv, results/results_table.md, results/benchmark.png

import csv
import os
import random
import time

from sorting_algorithms import insertion_sort, merge_sort, quick_sort

SIZES = [1000, 2000, 5000, 10000]
KINDS = ["random", "ascending", "descending"]
REPEATS = 3                         # hər ölçmə 3 dəfə təkrarlanır, ən kiçik vaxt götürülür
KEY = lambda p: p[1]

ALGORITHMS = {
    "Insertion":     lambda d: insertion_sort(d, KEY),
    "Merge":         lambda d: merge_sort(d, KEY),
    "Quick_first":   lambda d: quick_sort(d, KEY, "first"),
    "Quick_median3": lambda d: quick_sort(d, KEY, "median3"),
}

BASE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(BASE, "results")


def make_data(kind, n):
    """(ad, qiymət, reytinq_sirasi) siyahısı. Reytinq = ilkin sıra (1..n)."""
    if kind == "random":
        rnd = random.Random(42)                      # hər dəfə eyni verilən
        return [(f"P{i}", rnd.randint(1, 1000), i + 1) for i in range(n)]
    if kind == "ascending":
        return [(f"P{i}", i // 2, i + 1) for i in range(n)]          # artan (təkrarlarla)
    if kind == "descending":
        return [(f"P{i}", (n - i) // 2, i + 1) for i in range(n)]    # azalan (təkrarlarla)
    raise ValueError(kind)


def is_stable(res):
    """Eyni qiymətli qonşu məhsullarda reytinq sırası artırmı?"""
    for a, b in zip(res, res[1:]):
        if a[1] == b[1] and a[2] > b[2]:
            return False
    return True


def measure(fn, data):
    best = None
    result = None
    for _ in range(REPEATS):
        t0 = time.perf_counter()
        result = fn(data)
        ms = (time.perf_counter() - t0) * 1000
        best = ms if best is None or ms < best else best
    return best, is_stable(result)


def main():
    os.makedirs(RESULTS, exist_ok=True)
    results = {}                                     # (kind, n, alg) -> (ms, stable)

    for kind in KINDS:
        for n in SIZES:
            data = make_data(kind, n)
            for name, fn in ALGORITHMS.items():
                ms, stable = measure(fn, data)
                results[(kind, n, name)] = (ms, stable)
                print(f"{kind:10s} N={n:6d} {name:14s} {ms:10.2f} ms  stabil={stable}")

    # CSV
    with open(os.path.join(RESULTS, "results.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["input_type", "n", "algorithm", "time_ms", "stable"])
        for (kind, n, name), (ms, st) in results.items():
            w.writerow([kind, n, name, round(ms, 3), st])

    # Markdown cədvəli (REPORT.md-yə kopyalamaq üçün)
    with open(os.path.join(RESULTS, "results_table.md"), "w", encoding="utf-8") as f:
        for kind in KINDS:
            f.write(f"\n### {kind} giriş (vaxt, ms)\n\n")
            f.write("| Alqoritm | " + " | ".join(f"N={n}" for n in SIZES) + " | Stabil? |\n")
            f.write("|---|" + "---|" * (len(SIZES) + 1) + "\n")
            for name in ALGORITHMS:
                times = " | ".join(f"{results[(kind, n, name)][0]:.2f}" for n in SIZES)
                st = "Bəli" if all(results[(kind, n, name)][1] for n in SIZES) else "Xeyr"
                f.write(f"| {name} | {times} | {st} |\n")

    # Qrafik
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib yoxdur. 'pip install matplotlib' yazıb yenidən işlət.")
        return

    fig, axes = plt.subplots(1, 3, figsize=(17, 5))
    for ax, kind in zip(axes, KINDS):
        for name in ALGORITHMS:
            ys = [results[(kind, n, name)][0] for n in SIZES]
            ax.plot(SIZES, ys, marker="o", label=name)
        ax.set_title(f"{kind} giriş")
        ax.set_xlabel("N (məhsul sayı)")
        ax.set_ylabel("Vaxt (ms)")
        ax.grid(True)
        ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS, "benchmark.png"), dpi=150)
    print("Hazırdır. Nəticələr results/ qovluğundadır.")


if __name__ == "__main__":
    main()
    