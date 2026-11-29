
from metrics import calculate_metrics
from plot import generate_plots
import multiprocessing as mp
import csv
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SIZES = [10**6, 10**7, 10**8]
PROCESSES = [1, 2, 4, 8]
RUNS = 5


# Serial implementation
def serial_sum(n):
    return sum(range(1, n + 1))


# Function executed by each worker
def worker_sum(bounds):
    start, end = bounds
    return sum(range(start, end))


# Parallel implementation
def parallel_sum(n, p):

    chunk = n // p
    tasks = []

    for i in range(p):

        start = i * chunk + 1

        if i == p - 1:
            end = n + 1
        else:
            end = (i + 1) * chunk + 1

        tasks.append((start, end))

    with mp.Pool(processes=p) as pool:
        local_sums = pool.map(worker_sum, tasks)

    return sum(local_sums)


# Execute all experiments
def run_benchmark():

    results_dir = ROOT / "results"
    results_dir.mkdir(exist_ok=True)

    file_path = results_dir / "raw_timings.csv"

    with open(file_path, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "workload", "n", "p",
            "run", "time_sec"
        ])

        for n in SIZES:

            expected = n * (n + 1) // 2

            for p in PROCESSES:

                for run in range(1, RUNS + 1):

                    start = time.perf_counter()

                    if p == 1:
                        result = serial_sum(n)
                    else:
                        result = parallel_sum(n, p)

                    elapsed = time.perf_counter() - start

                    # Verify the calculated sum
                    if result != expected:
                        raise ValueError("Incorrect result")

                    writer.writerow([
                        "sum", n, p, run, elapsed
                    ])

                    file.flush()

                    print(
                        f"n={n}, p={p}, "
                        f"run={run}, "
                        f"time={elapsed:.6f}s, PASS"
                    )

    print("\nRaw timings saved successfully.")


if __name__ == "__main__":

    mp.freeze_support()

    print("Starting Parallel Performance Analyzer")

    # Part A
    run_benchmark()

    # Part B
    calculate_metrics()

    # Part C
    generate_plots()

    print("\nAll tasks completed successfully.")