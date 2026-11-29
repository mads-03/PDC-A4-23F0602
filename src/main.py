def serial_sum(n):
    return sum(range(1, n + 1))
import multiprocessing as mp


def worker_sum(bounds):
    start, end = bounds
    return sum(range(start, end))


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