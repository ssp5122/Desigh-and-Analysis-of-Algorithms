import time


def measure_execution_time(function, *args, repeats=100):
    """Return average elapsed seconds over repeated executions."""
    if repeats < 1:
        raise ValueError("repeats must be at least 1")
    start = time.perf_counter()
    for _ in range(repeats):
        function(*args)
    return (time.perf_counter() - start) / repeats
