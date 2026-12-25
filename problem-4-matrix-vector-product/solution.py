import numpy as np
from numpy.typing import ArrayLike


def solve(A: ArrayLike, x: ArrayLike) -> np.ndarray:
    return np.dot(A,x)
