
import csv
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FIGURES = ROOT / "figures"

SIZES = [10**6, 10**7, 10**8]
PROCESSES = [1, 2, 4, 8]


# Read metrics CSV
def read_metrics():

    path = ROOT / "results" / "metrics.csv"

    with open(path, "r") as file:
        return list(csv.DictReader(file))


# Draw one graph on the given axes
def draw_plot(ax, rows, metric, title, ylabel):

    for n in SIZES:

        selected = [
            row for row in rows
            if int(row["n"]) == n
        ]

        selected.sort(key=lambda r: int(r["p"]))

        x = [int(row["p"]) for row in selected]

        y = [
            float(row[metric])
            for row in selected
        ]

        ax.plot(
            x,
            y,
            marker="o",
            label=f"n = {n:,}"
        )

    # Ideal linear speedup
    if metric == "speedup":

        ax.plot(
            PROCESSES,
            PROCESSES,
            linestyle="--",
            color="black",
            label="Ideal Speedup"
        )

    ax.set_title(title)
    ax.set_xlabel("Number of Processes (p)")
    ax.set_ylabel(ylabel)
    ax.set_xticks(PROCESSES)
    ax.legend()
    ax.grid(True, alpha=0.3)


def generate_plots():

    FIGURES.mkdir(exist_ok=True)

    rows = read_metrics()

    plots = [
        (
            "tp",
            "Execution Time vs Processes",
            "Execution Time (seconds)",
            "execution_time.png"
        ),
        (
            "speedup",
            "Speedup vs Processes",
            "Speedup (ratio)",
            "speedup.png"
        ),
        (
            "efficiency",
            "Efficiency vs Processes",
            "Efficiency (ratio)",
            "efficiency.png"
        ),
        (
            "overhead",
            "Total Overhead vs Processes",
            "Total Overhead (processor-seconds)",
            "overhead.png"
        )
    ]

    # Generate four individual plots
    for metric, title, ylabel, filename in plots:

        fig, ax = plt.subplots(figsize=(8, 5))

        draw_plot(
            ax, rows, metric, title, ylabel
        )

        fig.tight_layout()

        fig.savefig(
            FIGURES / filename,
            dpi=150
        )

        plt.close(fig)

    # Create dashboard containing all four plots
    fig, axes = plt.subplots(
        2, 2, figsize=(14, 10)
    )

    for ax, plot_info in zip(axes.flat, plots):

        metric, title, ylabel, filename = plot_info

        draw_plot(
            ax, rows, metric, title, ylabel
        )

    fig.suptitle(
        "Parallel Performance Analyzer",
        fontsize=18
    )

    fig.tight_layout(rect=[0, 0, 1, 0.95])

    fig.savefig(
        FIGURES / "dashboard.png",
        dpi=150
    )

    plt.close(fig)

    print("\nAll five figures generated successfully.")


if __name__ == "__main__":
    generate_plots()
