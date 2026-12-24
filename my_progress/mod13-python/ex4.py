import random
import time
from collections.abc import Callable, Sequence

import numpy as np


def matvec_python(
    matrix: Sequence[Sequence[float]], vector: Sequence[float]
) -> list[float]:
    return [sum(x * y for x, y in zip(row, vector, strict=True)) for row in matrix]


def matvec_numpy(matrix: np.ndarray, vector: np.ndarray) -> np.ndarray:
    return matrix @ vector


def best_time(fn: Callable, *args, repeat: int = 20) -> float:
    times = []
    for _ in range(repeat):
        start = time.perf_counter()
        fn(*args)
        times.append(time.perf_counter() - start)
    return min(times)


def make_inputs(
    n: int, seed: int = 0
) -> tuple[list[list[float]], list[float], np.ndarray, np.ndarray]:
    rng = random.Random(seed)
    matrix = [[rng.random() for _ in range(n)] for _ in range(n)]
    vector = [rng.random() for _ in range(n)]
    return matrix, vector, np.array(matrix), np.array(vector)


def main() -> None:
    print(f"{'size':>6} | {'pure Python':>12} | {'NumPy':>12} | {'faster':>14}")
    print("-" * 54)
    for n in (4, 64, 1024):
        m_py, v_py, m_np, v_np = make_inputs(n)
        py_res = matvec_python(m_py, v_py)
        np_res = matvec_numpy(m_np, v_np)
        assert np.allclose(py_res, np_res)

        t_py = best_time(matvec_python, m_py, v_py)
        t_np = best_time(matvec_numpy, m_np, v_np)
        winner = (
            f"NumPy ({t_py / t_np:.1f}x)"
            if t_np < t_py
            else f"Python ({t_np / t_py:.1f}x)"
        )
        print(f"{n:>6} | {t_py * 1e6:>9.2f} us | {t_np * 1e6:>9.2f} us | {winner}")

    print("\nSearching crossover size...")
    crossover = None
    for n in range(1, 129):
        m_py, v_py, m_np, v_np = make_inputs(n)
        t_py = best_time(matvec_python, m_py, v_py, repeat=50)
        t_np = best_time(matvec_numpy, m_np, v_np, repeat=50)
        if t_np < t_py:
            crossover = (n, t_py, t_np)
            break

    if crossover is not None:
        n, t_py, t_np = crossover
        print(
            f"NumPy first became faster at size {n} "
            f"(Python: {t_py * 1e6:.2f} us, NumPy: {t_np * 1e6:.2f} us)"
        )
    else:
        print("NumPy was not faster for sizes up to 128.")


if __name__ == "__main__":
    main()