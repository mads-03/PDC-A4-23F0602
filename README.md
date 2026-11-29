# Parallel Performance Analyzer

**PDC Assignment 4 — Question 3**  
**Roll Number:** 23F-0602

## Project Description

This project compares serial and parallel execution of a summation workload using Python multiprocessing. It measures execution time, calculates performance metrics, and automatically generates graphs to study the effect of problem size and number of processes on parallel performance.

## Selected Workload

**Option 1: Sum of n Numbers**

The program calculates the sum of integers from 1 to n. The serial implementation uses Python's built-in `sum()` with `range()`. The parallel implementation divides the range into chunks, assigns them to worker processes using `multiprocessing.Pool`, and combines their partial sums. The formula `n * (n + 1) // 2` is used only to verify correctness, not to perform the benchmark workload.

## Machine Specifications

| Component | Specification |
|---|---|
| CPU | Intel Core i5-8350U @ 1.70 GHz |
| Physical cores | 4 |
| Logical processors (threads) | 8 |
| RAM | 15.86 GB |
| Operating system | Microsoft Windows 11 Pro |
| OS version | 10.0.22631 |

## Repository Structure

```text
PDC-A4-23F0602/
├── src/
│   ├── main.py
│   ├── metrics.py
│   └── plot.py
├── results/
│   ├── raw_timings.csv
│   └── metrics.csv
├── figures/
│   ├── execution_time.png
│   ├── speedup.png
│   ├── efficiency.png
│   ├── overhead.png
│   └── dashboard.png
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Execution

Make sure Python 3 is installed. From the root directory of the repository, install the required dependency:

```bash
python -m pip install -r requirements.txt
```

Run the complete project with one command:

```bash
python src/main.py
```

The program runs the benchmark, saves raw timings, calculates metrics, prints the results table, and generates all five figures automatically.

## Experimental Configuration

- Problem sizes (n): 1,000,000; 10,000,000; 100,000,000
- Process counts (p): 1, 2, 4, 8
- Repetitions: 5 per combination
- Total measurements: 60
- Representative execution time: median of five runs
- Serial baseline: p = 1, without a multiprocessing pool
- Parallel runs: p = 2, 4, 8, including pool creation and result collection in the measured time

## Performance Metrics

| Metric | Formula |
|---|---|
| Speedup (S) | T_s / T_p |
| Efficiency (E) | S / p |
| Cost (C) | p × T_p |
| Total overhead (T_o) | p × T_p − T_s |
| Estimated serial fraction (f) | (1/S − 1/p) / (1 − 1/p) |

T_s is the median serial time and T_p is the median execution time for p processes. Serial and parallel times are in seconds; cost and overhead are in processor-seconds. Efficiency is expressed as a ratio. Serial fraction is undefined for p = 1.

## Performance Results

The following table uses the actual values from `results/metrics.csv`, rounded to the same precision as the terminal table. All 12 median times were checked against the five corresponding measurements in `results/raw_timings.csv`.

| n | p | Ts (s) | Tp (s) | Speedup | Efficiency | Cost | Overhead | Serial fraction |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1,000,000 | 1 | 0.037565 | 0.037565 | 1.0000 | 1.0000 | 0.037565 | 0.000000 | N/A |
| 1,000,000 | 2 | 0.037565 | 1.290533 | 0.0291 | 0.0146 | 2.581066 | 2.543501 | 67.7084 |
| 1,000,000 | 4 | 0.037565 | 1.818326 | 0.0207 | 0.0052 | 7.273305 | 7.235739 | 64.2055 |
| 1,000,000 | 8 | 0.037565 | 2.513205 | 0.0149 | 0.0019 | 20.105642 | 20.068077 | 76.3165 |
| 10,000,000 | 1 | 0.184552 | 0.184552 | 1.0000 | 1.0000 | 0.184552 | 0.000000 | N/A |
| 10,000,000 | 2 | 0.184552 | 1.455981 | 0.1268 | 0.0634 | 2.911963 | 2.727411 | 14.7786 |
| 10,000,000 | 4 | 0.184552 | 1.676274 | 0.1101 | 0.0275 | 6.705096 | 6.520544 | 11.7773 |
| 10,000,000 | 8 | 0.184552 | 2.600411 | 0.0710 | 0.0089 | 20.803290 | 20.618739 | 15.9605 |
| 100,000,000 | 1 | 1.752177 | 1.752177 | 1.0000 | 1.0000 | 1.752177 | 0.000000 | N/A |
| 100,000,000 | 2 | 1.752177 | 1.913886 | 0.9155 | 0.4578 | 3.827772 | 2.075595 | 1.1846 |
| 100,000,000 | 4 | 1.752177 | 2.335523 | 0.7502 | 0.1876 | 9.342094 | 7.589917 | 1.4439 |
| 100,000,000 | 8 | 1.752177 | 3.347099 | 0.5235 | 0.0654 | 26.776792 | 25.024615 | 2.0403 |

## Visualizations

### Execution Time vs Processes

![Execution Time](figures/execution_time.png)

### Speedup vs Processes

![Speedup](figures/speedup.png)

### Efficiency vs Processes

![Efficiency](figures/efficiency.png)

### Total Overhead vs Processes

![Total Overhead](figures/overhead.png)

### Combined Performance Dashboard

![Performance Dashboard](figures/dashboard.png)

## Performance Analysis

The experiment shows that increasing the number of processes does not always improve performance. For all three tested problem sizes, the serial implementation was faster than the parallel implementation. For n = 1,000,000, the serial execution time was 0.037565 seconds, while using two processes increased the time to 1.290533 seconds. With eight processes, the time increased further to 2.513205 seconds. This suggests that the workload was too small to compensate for the overhead of multiprocessing.

One likely source of overhead is process creation. On Windows, Python multiprocessing starts separate interpreter processes. Creating the pool, distributing tasks, collecting partial sums, synchronizing workers, and shutting down the pool all require additional time. The serial implementation uses Python's optimized built-in sum function and avoids these costs. Since the benchmark includes pool creation in each run, it measures the end-to-end cost of parallel execution rather than only the time spent on summation.

The speedup graph shows that all parallel speedup values are below one. For the largest problem size, n = 100,000,000, the serial time was 1.752177 seconds and the two-process time was 1.913886 seconds, giving a speedup of 0.9155. Although parallel execution was still slower, this result was much closer to the serial performance than the results for smaller problem sizes. Larger workloads provide more useful computation per worker and can better absorb startup overhead.

Efficiency also decreased as the number of processes increased. For the largest workload, efficiency fell from approximately 45.78% with two processes to 18.76% with four processes and 6.54% with eight processes. Total overhead increased to 25.024615 processor-seconds with eight processes. These findings indicate poor strong scalability for this implementation. The machine has four physical cores and eight logical processors, so eight workers may also compete for shared execution resources. However, the experiment does not separately measure hardware contention or individual overhead sources.

According to Amdahl's Law, serial work limits the maximum achievable speedup. In this experiment, the estimated serial fractions for parallel runs exceed one because the observed speedups are below one. These values should not be interpreted as actual percentages of serial code. Instead, they show that the simple Amdahl model cannot describe the measured performance without accounting for parallel overhead. The summation itself is easily divisible, but the measured speedup curve indicates that the benefits of this parallel fraction are outweighed by the cost of managing workers.

Overall, the results demonstrate that parallelization is beneficial only when the useful computation saved is greater than the additional overhead. Reusing an existing process pool or choosing a more computationally intensive workload could improve performance, but these alternatives were not measured in this experiment.

## Bonus: Isoefficiency Estimation

To estimate the problem size required to maintain efficiency of at least 0.6, assume that serial execution time grows linearly with n and that total overhead remains constant for a fixed process count. Since E = T_s / (T_s + T_o), reaching E >= 0.6 requires T_s >= 1.5 × T_o.

Using the measured results for n = 100,000,000 as the reference, the estimated minimum sizes are:

| Processes | Estimated required n |
|---:|---:|
| 2 | 177,687,027 |
| 4 | 649,755,881 |
| 8 | 2,142,301,584 |

The estimates increase substantially as the process count doubles. These are model-based extrapolations, not experimentally verified thresholds. Actual overhead can vary with problem size and hardware utilization.

## Conclusion

The serial implementation (p = 1) was the fastest for all tested problem sizes. Among the multiprocessing configurations, p = 2 was the fastest for each size. The largest workload achieved the best parallel speedup of 0.9155 with two processes, but none of the parallel runs outperformed the serial baseline. The experiment highlights the importance of selecting an appropriate workload size and balancing parallel computation against process management overhead.
