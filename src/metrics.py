
import csv
from statistics import median
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


# Metric 1
def speedup(ts, tp):
    return ts / tp


# Metric 2
def efficiency(s, p):
    return s / p


# Metric 3
def cost(p, tp):
    return p * tp


# Metric 4
def overhead(p, tp, ts):
    return p * tp - ts


# Metric 5
def serial_fraction(s, p):

    if p == 1:
        return None

    return (1 / s - 1 / p) / (1 - 1 / p)

import math


def estimate_problem_size(results):

    print("\nBONUS: ISOEFFICIENCY ESTIMATION")

    largest_n = max(r["n"] for r in results)

    for p in [2, 4, 8]:

        row = next(
            r for r in results
            if r["n"] == largest_n and r["p"] == p
        )

        ts = row["ts"]
        to = row["overhead"]

        if to <= 0:
            print(f"p={p}: No positive overhead to model")
            continue

        estimated_n = math.ceil(
            1.5 * to * largest_n / ts
        )

        print(
            f"p={p}: Estimated n for E >= 0.6: "
            f"{estimated_n:,}"
        )
        
def calculate_metrics():

    timings = defaultdict(list)

    input_file = ROOT / "results" / "raw_timings.csv"
    output_file = ROOT / "results" / "metrics.csv"

    # Read raw measurements
    with open(input_file, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            n = int(row["n"])
            p = int(row["p"])
            t = float(row["time_sec"])

            timings[(n, p)].append(t)

    # Calculate median execution times
    medians = {
        key: median(values)
        for key, values in timings.items()
    }

    results = []

    for (n, p), tp in sorted(medians.items()):

        ts = medians[(n, 1)]

        s = speedup(ts, tp)
        e = efficiency(s, p)
        c = cost(p, tp)
        to = overhead(p, tp, ts)
        f = serial_fraction(s, p)

        results.append({
            "workload": "sum",
            "n": n,
            "p": p,
            "ts": ts,
            "tp": tp,
            "speedup": s,
            "efficiency": e,
            "cost": c,
            "overhead": to,
            "serial_fraction": f
        })

    # Write metrics to CSV
    with open(output_file, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys())
        )

        writer.writeheader()
        writer.writerows(results)

    # Print formatted table
    print("\nPERFORMANCE METRICS\n")

    print(
        f"{'n':>10} {'p':>3} "
        f"{'Ts':>10} {'Tp':>10} "
        f"{'Speedup':>9} {'Eff':>8} "
        f"{'Cost':>10} {'Overhead':>10} "
        f"{'Fraction':>9}"
    )

    print("-" * 96)

    for r in results:

        f = r["serial_fraction"]

        fraction_text = (
            "N/A" if f is None else f"{f:.4f}"
        )

        print(
            f"{r['n']:>10} "
            f"{r['p']:>3} "
            f"{r['ts']:>10.6f} "
            f"{r['tp']:>10.6f} "
            f"{r['speedup']:>9.4f} "
            f"{r['efficiency']:>8.4f} "
            f"{r['cost']:>10.6f} "
            f"{r['overhead']:>10.6f} "
            f"{fraction_text:>9}"
        )

    print("\nMetrics saved successfully.")

    estimate_problem_size(results)
    
    return results


if __name__ == "__main__":
    calculate_metrics()
